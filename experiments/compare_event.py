"""Compare a Mueller exercise with a single MISP JSON view or events/restSearch export."""
import argparse
import json
from pathlib import Path


def event(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, dict) and "response" in data:
        data = data["response"]
    if isinstance(data, list):
        if len(data) != 1:
            raise ValueError(f"{path} must contain exactly one Event")
        data = data[0]
    return data["Event"]


def flag(value):
    if str(value).lower() in ("0", "false"):
        return False
    if str(value).lower() in ("1", "true"):
        return True
    raise ValueError(f"Unexpected Boolean value {value!r}")


def records(data):
    """Compare the exercise fields by UUID, independent of order and local IDs."""
    result = {}

    def add(record, *fields):
        key = record["uuid"]
        if key in result:
            raise ValueError(f"Duplicate UUID {key}")
        result[key] = fields

    def attributes(parent):
        for a in parent.get("Attribute", []):
            tags = sorted(t["name"] for t in a.get("Tag", []))
            add(a, "Attribute", parent["uuid"], a.get("object_relation") or "",
                a["type"], a["value"], flag(a["to_ids"]), flag(a["disable_correlation"]), tags)

    add(data, "Event", data["info"], data["date"], str(data["distribution"]), flag(data["published"]))
    attributes(data)
    for obj in data.get("Object", []):
        add(obj, "Object", obj["name"], obj["template_uuid"], str(obj["template_version"]))
        attributes(obj)
        for ref in obj.get("ObjectReference", []):
            # PyMISP writes object_uuid. The tested MISP server returns source_uuid.
            sources = {ref[k] for k in ("object_uuid", "source_uuid") if k in ref}
            if sources != {obj["uuid"]}:
                raise ValueError(f"Missing or inconsistent source on {ref['uuid']}")
            add(ref, "ObjectReference", obj["uuid"],
                ref["relationship_type"], ref["referenced_uuid"])
    return result


def compare(expected, received):
    before, after = records(expected), records(received)
    differences = [key for key in sorted(before.keys() | after.keys())
                   if before.get(key) != after.get(key)]
    if differences:
        raise ValueError("Missing, additional or changed UUIDs: " + ", ".join(differences))
    for label in ("Object", "Attribute", "ObjectReference"):
        print(f"{label} records matched: {sum(row[0] == label for row in before.values())}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("example", type=Path)
    parser.add_argument("export", type=Path)
    args = parser.parse_args()
    compare(event(args.example), event(args.export))
