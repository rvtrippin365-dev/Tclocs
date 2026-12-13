"""Rebuild the TCLOCS web data from the read-only source workbook.

Run with Python 3 and openpyxl: python work/extract.py [path/to/source.xlsx]
"""

from collections import Counter
from contextlib import closing
import json
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit

from openpyxl import load_workbook


HERE = Path(__file__).resolve().parent


def verify(ok, detail):
    if not ok:
        raise ValueError(detail)


def hyperlink(formula):
    """Parse the workbook's literal links without evaluating formulas."""
    match = re.fullmatch(r'=HYPERLINK\("([^"]+)","([^"]+)"\)', formula)
    verify(match, f"Unexpected link formula: {formula}")
    url, label = match.groups()
    parsed = urlsplit(url)
    verify(parsed.scheme == "https" and parsed.hostname, f"Expected HTTPS: {url}")
    return [label, url]


def extract(path):
    with closing(load_workbook(path, read_only=True, data_only=False)) as raw:
        ranking, annual, codes, scope = [
            list(raw[name].values)
            for name in ("Top 400", "Annual Registrations", "DfT Model Codes", "Sources and Scope")
        ]
    with closing(load_workbook(path, read_only=True, data_only=True)) as cached:
        totals = list(cached["Top 400"].values)
        annual_totals = list(cached["Annual Registrations"].values)

    stats, notes, sources = [], [], []
    for label, value, *_ in scope[5:]:
        if isinstance(value, int):
            stats.append([label, value])
        elif isinstance(value, str):
            notes.append([label, value])
        elif label and label.startswith("="):
            sources.append(hyperlink(label))
        else:
            verify(label in (None, "Data sources"), f"Unexpected scope entry: {label}")
    verify((len(stats), len(notes), len(sources)) == (6, 7, 5), "Check sources and scope")

    check = dict(stats)
    verify(len(ranking) == len(annual) == check["Ranked model families"] + 5, "Unexpected row count")
    year_labels = ["2000 N/A", *map(str, range(2001, 2026)), "2026 H1", "Period total"]
    verify(list(annual[4][3:]) == year_labels, "Unexpected range of years")
    bikes = []
    for n, row in enumerate(ranking[5:], 6):
        rank, make, model, total_ref, link, kind, edition, source, url, library = row
        yearly = annual[n - 1]
        cached_row = totals[n - 1]
        verify(rank == n - 5 and row[:3] == yearly[:3], f"Rank/model mismatch at row {n}")
        verify(total_ref == f"='Annual Registrations'!$AE${n}", f"Unexpected reference at row {n}")
        verify(yearly[3] is None and yearly[-1] == f"=SUM(E{n}:AD{n})", f"Check years at row {n}")
        years = list(yearly[4:-1])
        verify(all(isinstance(y, int) and y >= 0 for y in years), f"Bad count at row {n}")
        total = sum(years)
        verify(total == annual_totals[n - 1][-1] == cached_row[3], f"Total mismatch at row {n}")
        verify(hyperlink(link) == [cached_row[4], url], f"Manual link mismatch at row {n}")
        verify((edition is None) == (kind == "Model search"), f"Check edition at row {n}")
        bikes.append(dict(
            rank=rank, make=make, model=model, total=total,
            type=kind, edition=edition or "", source=source, url=url,
            library=hyperlink(library)[1] if library else None, years=years, codes=[],
        ))
    for rank, make, model, generic, code, count in codes[5:]:
        bike = bikes[rank - 1]
        verify((rank, make, model) == (bike["rank"], bike["make"], bike["model"]),
               f"Model mismatch for code {code}")
        verify(generic and code and isinstance(count, int) and count >= 0, f"Check code {code}")
        bike["codes"].append([generic, code, count])
    for bike in bikes:
        verify(sum(c[2] for c in bike["codes"]) == bike["total"],
               f"Model code totals disagree for rank {bike['rank']}")
    verify(len({b["make"] for b in bikes}) == check["Distinct makes in the 400"], "Check makes")
    verify(sum(b["total"] for b in bikes) == check["GB first registrations in top 400"],
           "Check total first registrations")
    verify(bikes == sorted(bikes, key=lambda b: (-b["total"], b["make"], b["model"])),
           "Check rank order")
    return dict(bikes=bikes, stats=stats, notes=notes, sources=sources)


if __name__ == "__main__":
    if len(sys.argv) == 1:
        path, = (HERE.parent / "attachments").glob("*/TCLOCS*.xlsx")
    else:
        path = Path(sys.argv[1])
    data = extract(path)
    output = HERE / "data.json"
    output.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    verify(json.loads(output.read_text(encoding="utf-8")) == data, "JSON round trip failed")
    bikes = data["bikes"]
    print(f"Verified {len(bikes)} ranked models, {sum(len(b['codes']) for b in bikes):,} codes, "
          f"{sum(b['total'] for b in bikes):,} first registrations.")
    print(Counter(b["type"] for b in bikes))
    print(f"Manual library links: {sum(b['library'] is not None for b in bikes)}")
