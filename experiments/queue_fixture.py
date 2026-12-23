"""Write the unpublished Lydora pagination exercise to stdout as MISP JSON.

Import once in an isolated training instance. Add the Note separately as
described in screenshots/README.md so that the queue change is observable.
"""
import json
import uuid


def identifier(label):
    return str(uuid.uuid5(uuid.NAMESPACE_URL, "https://lydora.example/review/" + label))


def fixture():
    return {
        "Event": {
            "uuid": identifier("large"),
            "info": "Lydora | Record picker",
            "date": "2026-11-11",
            "distribution": 0,
            "analysis": 1,
            "threat_level_id": 4,
            "published": False,
            "Attribute": [
                {
                    "uuid": identifier(f"large{i}"),
                    "type": "text",
                    "category": "Other",
                    "value": f"Exercise field {i}",
                    "distribution": 5,
                    "to_ids": False,
                    "disable_correlation": True,
                }
                for i in range(1100)
            ],
        }
    }


if __name__ == "__main__":
    print(json.dumps(fixture()))
