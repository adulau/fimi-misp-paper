"""Measure the synthetic Lydora correction. No server, credentials or network access."""
import argparse
import hashlib
import json
from copy import deepcopy
from pathlib import Path

import stix2
from misp_stix_converter import InternalSTIX2toMISPParser, MISPtoSTIX21Parser
from pymisp import MISPEvent

DIGEST = "dee9334d51c1b603ae55865d97bcb4b569d9e896337dd3fce4c8534f1aff1f20"


def fixture(path):
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != DIGEST:
        raise ValueError("Expected the pinned MISP Book exercise, see README.md")
    event = json.loads(data)["Event"]
    org = {"name": "Exercise", "uuid": "1c7d873b-240e-4c61-a1eb-90cf678e0720"}
    event.update(Org=org, Orgc=org.copy(), Object=[], Tag=[], Galaxy=[])
    for item in event["Attribute"]:
        item["timestamp"] = event["timestamp"]
    return event


def records(event, key):
    """Include both event-carried and Note-carried records in this fixture."""
    for parent in [event, *event.get("Note", [])]:
        yield from parent.get(key, [])


def signature(event, key, fields):
    def value(item, field):
        return str(item[field]) if field == "opinion" else item[field]

    return sorted(tuple(value(item, field) for field in fields) for item in records(event, key))


def compare(source, result):
    fields = ("uuid", "object_type", "object_uuid")
    edge = fields + ("relationship_type", "related_object_type", "related_object_uuid")
    expected = signature(source, "Relationship", edge)
    actual = signature(result, "Relationship", edge)
    subjects = signature(result, "Opinion", fields + ("opinion", "comment"))
    expected_subjects = signature(source, "Opinion", fields + ("opinion", "comment"))
    correct_notes = signature(source, "Note", fields + ("note",)) == signature(
        result, "Note", fields + ("note",))
    targets = ("uuid", "type", "value")
    attributes = signature(result, "Attribute", targets) == signature(source, "Attribute", targets)
    return {
        "notes_exact": correct_notes,
        "attributes_exact": attributes,
        "event_uuid": result["uuid"] == source["uuid"],
        "opinion_exact": subjects == expected_subjects,
        "opinion_subjects": [item[1] for item in subjects],
        "rows": len(actual),
        "relationship_sources": [item[1] for item in actual],
        "correct_links": len(set(actual) & set(expected)),
        "links_exact": actual == expected,
    }


def stix_roundtrip(event):
    writer = MISPtoSTIX21Parser()
    writer.parse_misp_event(deepcopy(event))
    bundle = stix2.parse(writer.bundle.serialize(), allow_custom=True)
    reader = InternalSTIX2toMISPParser()
    reader.load_stix_bundle(bundle)
    reader.parse_stix_bundle()
    if writer.errors or reader.errors:
        raise RuntimeError((writer.errors, reader.errors))
    return json.loads(reader.misp_event.to_json()), {
        "stix_relationships": sum(item.type == "relationship" for item in bundle.objects),
        "export_warnings": dict(writer.warnings),
        "import_warnings": dict(reader.warnings),
    }


def evaluate(source):
    loaded = MISPEvent()
    loaded.from_dict(**deepcopy(source))
    preloaded = json.loads(loaded.to_json())
    results = {"PyMISP": compare(source, preloaded)}
    for label, event in (("STIX", source), ("PyMISP then STIX", loaded)):
        result, diagnostics = stix_roundtrip(event)
        results[label] = {**compare(source, result), **diagnostics}
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fixture", type=Path)
    args = parser.parse_args()
    print(json.dumps(evaluate(fixture(args.fixture)), indent=2, sort_keys=True))
