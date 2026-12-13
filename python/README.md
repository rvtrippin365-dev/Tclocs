# Working with TCLOCS in Python

Run the following from the project root with Python 3.9 or newer. The reader uses only the standard library.

```sh
python3 python/tclocs_data.py > motorcycles.json
```

The result is a list of 187 motorcycles. Each record includes the original manual link and nested `oil`, `tyres` and `torque` records. The reader checks that the directory and all three reference files cover exactly the same bike IDs before combining them.

```python
from python.tclocs_data import load_bikes

for bike in load_bikes():
    if bike["make"] == "BMW":
        oil = bike["oil"]
        print(bike["model"], oil["grade"], oil["spec"], oil["scope"])
        print(oil.get("note", ""), oil["url"])
```

For a bike with multiple editions, select the appropriate year in each of its three references before reading any figures. Read the source edition, temperature and load conditions alongside the figures. The tyre fields `p` and `t` contain rows of condition, front value and rear value. Some manuals specify wear indicators instead of a numeric minimum. Keep the original units and check the linked handbook.

## Tightening torques

The reader preserves every edition in [torque.json](../src/torque.json), including year ranges shared with the tyre and engine oil references. A single torque reference has `scope`, `url` and `rows`. For a record with `editions`, use only the entry whose `years` list includes the motorcycle’s model year. Unlisted years have no default figures.

Each row gives the fastener in `part`, a value or range in N·m as text in `nm`, and a page or section reference in `ref`. Use the row’s `url` if present, otherwise use the reference’s `url`. Check `scope`, any `kind` restriction and both reference and row notes before using a figure. A variant restriction limits the figures to the version named in the manual.

## Historical scripts

The [archive](archive/) contains the 194 Python scripts from project development. These include the original spreadsheet import, brand research, manual extraction, earlier migrations and browser checks. Some scripts refer to retired entries and earlier workbook columns. The current data files are the authoritative inputs for the app.

The archive preserves the development folder layout within its own directory. Some scripts assume a particular local path, earlier data snapshots, downloaded documents or an existing browser. The private workbook, cached documents, screenshots and earlier datasets are excluded. The app build and the Python reader run independently of this archive.

Review archived scripts before running or importing them. Some fetch external resources, create local files or overwrite generated outputs. Use an isolated working copy when adapting them. Depending on the task they may need openpyxl, lxml, PyMuPDF, Pillow, Playwright, Chromium, curl, Poppler, Tesseract, ImageMagick or Inkscape.

For this release, the archived browser scripts use sandboxing and normal TLS verification. The interactive standard-input execution loop was removed, and dynamic execution of local source snippets was replaced with imports or ordinary functions.
