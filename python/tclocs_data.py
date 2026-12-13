"""Join the TCLOCS directory and its maintenance references by bike ID."""
import json
from pathlib import Path
import sys


def load_bikes():
    """Return bikes with nested oil, tyres and torque records, preserving all editions."""
    root = Path(__file__).resolve().parent.parent

    def read(relative):
        return json.loads((root / relative).read_text(encoding="utf-8"))

    bikes = read("assets/data.json")["bikes"]
    references = {
        name: read(f"src/{name}.json") for name in ("oil", "tyres", "torque")
    }
    ids = {str(bike["id"]) for bike in bikes}
    if len(ids) != len(bikes) or any(ids != data.keys() for data in references.values()):
        raise ValueError("The directory, oil, tyre and torque records need matching, unique bike IDs.")
    return [
        {**bike, **{name: data[str(bike["id"])] for name, data in references.items()}}
        for bike in bikes
    ]


if __name__ == "__main__":
    json.dump(load_bikes(), sys.stdout, indent=2)
    print()
