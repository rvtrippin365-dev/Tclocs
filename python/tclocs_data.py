"""Join the current TCLOCS directory and its two handbook references by bike ID."""
import json
from pathlib import Path
import sys


def load_bikes():
    """Return one record per directory entry, with nested oil and tyre records."""
    root = Path(__file__).resolve().parent.parent

    def read(relative):
        return json.loads((root / relative).read_text(encoding="utf-8"))

    bikes = read("assets/data.json")["bikes"]
    oil = read("src/oil.json")
    tyres = read("src/tyres.json")
    ids = {str(bike["id"]) for bike in bikes}
    if len(ids) != len(bikes) or ids != oil.keys() or ids != tyres.keys():
        raise ValueError("The directory, oil and tyre records need matching, unique bike IDs.")
    return [
        {**bike, "oil": oil[str(bike["id"])], "tyres": tyres[str(bike["id"])]}
        for bike in bikes
    ]


if __name__ == "__main__":
    json.dump(load_bikes(), sys.stdout, indent=2)
    print()
