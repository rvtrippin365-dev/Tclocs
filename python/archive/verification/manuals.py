"""Read-only Playwright checks for TCLOCS. Run with python3 work/verification/manuals.py."""
import csv
import io
import json
import re
import zipfile
from collections import Counter
from pathlib import Path

from playwright.sync_api import expect, sync_playwright

BASE = "http://localhost:3000/"
original = json.loads((Path(__file__).resolve().parents[1] / "data.json").read_text())["bikes"]
pcx = next(b for b in original if b["model"] == "PCX 125 (WW125)")
forbidden = re.compile(r"\b(?:registrations?|rank(?:s|ed|ing|ings)?|trends?|annual\s+(?:data|figures)|regs\b)\b|1,981,126|41,168|\.xlsx\b|spreadsheetml\.sheet", re.I)


corrections={2,71,79,88,94,140,176,187,206,231,268,305,310,313,318}
directory=json.loads((Path(__file__).resolve().parents[1]/'app/assets/data.json').read_text())['bikes']
by_name={(b['make'],b['model']):b for b in directory}
def clean(text, label):
    bad = forbidden.search(text.replace("LUDIX TREND","LUDIX"))  # DfT code for a Peugeot scooter
    assert not bad, (label, text[max(0,bad.start()-32):bad.end()+32])


def check_ui(page):
    """Include hidden labels, selector options and closed disclosure text."""
    clean(page.locator("#root").text_content(), page.url)
    clean(page.title(), "title")
    tags = page.locator("[aria-label], [title], [download]").evaluate_all(
        """els => els.map(e=>['aria-label','title','download'].map(k=>e.getAttribute(k)).join(' ')).join(' ')"""
    )
    clean(tags, "control names")
    assert not page.locator(".models .rank,.models .trend,.models .total,.model-chart,.annual-chart,.spark").count()
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), page.url
    if page.locator("dialog[open]").count():
        assert page.locator("dialog[open]").evaluate("e => e.scrollWidth <= e.clientWidth + 1"), page.url


def read_csv(raw):
    text = raw.decode("utf-8-sig")
    clean(text, "CSV")
    head, *rows = list(csv.reader(io.StringIO(text)))
    assert not any(re.fullmatch(r"(?:20\d\d(?: H1)?|Total|Count|Year|Period total)", h, re.I) for h in head), head
    assert all(len(r) == len(head) for r in rows)
    return head, rows


def source_check(raw):
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        assert z.testzip() is None
        paths = z.namelist()
        assert not any(re.search(r"\.(?:xls\w*|ods|csv|tsv|zip)$|(?:AnnualChart|Trends)\.jsx$|/annual\.css$", x, re.I) for x in paths), paths
        filename = next(x for x in paths if x.endswith("assets/data.json"))
        data = json.loads(z.read(filename))
        clean(json.dumps(data), "source data")
        assert not set(data) & {"years", "stats", "registrations", "ranks"}
        assert len(data["bikes"]) == len(original) == 400
        project = {(b["make"], b["model"]): b for b in data["bikes"]}
        for ob in original:
            b = project[ob["make"],ob["model"]]
            assert not (set(b) & {"rank","total","years","count","registrations","annual"})
            expected=by_name[ob['make'],ob['model']] if b['id'] in corrections else ob
            assert all(b.get(k) == expected[k] for k in ("type","edition","url","source","library"))
            assert sorted(b["codes"]) == sorted(c[:2] for c in ob["codes"])
        for x in paths:
            if x.endswith(".html"):
                clean(z.read(x).decode(), x)


def run(browser, mobile):
    name = "Mobile" if mobile else "Desktop"
    ctx = browser.new_context(viewport={"width":390,"height":844} if mobile else {"width":1440,"height":950},
                              is_mobile=mobile, has_touch=mobile, accept_downloads=True)
    # Ignore non-local network requests; verify links with their href attributes only.
    ctx.route("**/*", lambda route: route.continue_() if route.request.url.startswith(BASE) else route.abort())
    p = ctx.new_page()
    p.set_default_timeout(5500)
    errors = []
    p.on("pageerror",lambda e:errors.append(str(e)))

    def activate(control):
        control.tap() if mobile else control.click()

    def download(control, suffix):
        with p.expect_download() as event:
            activate(control)
        d = event.value
        assert d.suggested_filename.lower().endswith(suffix), d.suggested_filename
        clean(d.suggested_filename,"download filename")
        # Browser-managed temporary downloads are removed when the context closes.
        raw = d.path().read_bytes()
        assert raw
        return raw

    def close():
        activate(p.locator(".drawer .close"))
        expect(p.locator(".drawer")).to_have_count(0)

    p.goto(BASE)
    models = p.locator(".model-button")
    links = p.locator(".models .manual a")
    search = p.locator('input[type="search"]').first
    total = p.locator(".results-title .counter")
    expect(models.first).to_be_visible()
    expect(total).to_contain_text("400")
    check_ui(p)
    nav = p.locator(".navbar nav button")
    assert nav.count() == 3 and "Inspections" in nav.nth(1).inner_text() and "Directory" in nav.first.inner_text() and "Saved" in nav.last.inner_text()
    assert "AJS" in models.first.get_attribute("aria-label")
    export = p.locator(".controls .export")
    header, rows = read_csv(download(export, ".csv"))
    assert len(rows) == 400 and len(header) == 7, (len(rows), header)
    assert Counter(x for row in rows for x in row if x in urls) >= Counter(b["url"] for b in directory)
    assert rows[0].count("AJS") and rows[-1].count("Zontes"), (rows[0],rows[-1])
    print(name,"directory and full CSV OK",flush=True)

    p.get_by_label("Filter by manual type",exact=True).select_option("Model search")
    expect(total).to_contain_text("25")
    p.get_by_label("Filter by make",exact=True).select_option("Honda")
    expect(models).to_have_count(1)
    expect(models.first).to_contain_text("Dylan")
    check_ui(p)
    activate(p.locator(".reset"))
    expect(total).to_contain_text("400")
    search.fill("QZXQZX-not-a-model")
    expect(models).to_have_count(0)
    check_ui(p)
    for q in ("C 90","Honda PCX125","WW 125 A-P","WW125AP"):
        search.fill(q)
        expect(models).to_have_count(1)
        expect(models.first).to_contain_text("C90" if q == "C 90" else "PCX 125")
    assert links.first.get_attribute("href") == pcx["url"]
    _, filtered = read_csv(download(export, ".csv"))
    assert len(filtered) == 1 and pcx["url"] in filtered[0]
    print(name,"filters, search and filtered CSV OK",flush=True)

    activate(models.first)
    expect(p.locator(".identity")).to_contain_text(pcx["model"])
    assert {pcx["url"],pcx["library"]} <= set(p.locator(".drawer a").evaluate_all("els=>els.map(a=>a.href)"))
    expect(p.locator(".codes")).to_contain_text("WW 125 A-P")
    check_ui(p)
    _, codes = read_csv(download(p.locator(".codes button[aria-label*='ownload']").first, ".csv"))
    assert len(codes) == len(pcx["codes"]) == 9 and all(len(r)==4 for r in codes)
    for generic,code,count in pcx["codes"]:
        assert any(code in row and generic in row and str(count) not in row for row in codes), code
    close()
    activate(p.locator(".models .save").first)
    activate(nav.last)
    expect(p.locator(".models .save").first).to_have_attribute("aria-pressed","true")
    p.reload()
    expect(models).to_have_count(1)
    expect(models.first).to_contain_text("PCX 125")
    check_ui(p)
    activate(p.locator(".models .save").first)
    expect(models).to_have_count(0)
    check_ui(p)
    activate(nav.first)
    print(name,"details, code CSV and saved persistence OK",flush=True)

    activate(p.locator(".utilities .about"))
    expect(p.locator(".drawer")).to_be_visible()
    check_ui(p)
    source_check(download(p.locator('.drawer a[href$=".zip"]').first,".zip"))
    html = download(p.locator('.drawer a[href$=".html"]').first,".html")
    clean(html.decode(),"offline HTML")
    close()
    ctx.set_offline(True)
    # Test the downloaded bytes without file://, which managed Chromium restricts.
    p.route(BASE+"offline-test",lambda route:route.fulfill(body=html,content_type="text/html; charset=utf-8"))
    p.goto(BASE+"offline-test")
    expect(total).to_contain_text("400")
    search.fill("WW125AP")
    expect(models).to_have_count(1)
    activate(models.first)
    expect(p.locator(".identity")).to_contain_text(pcx["model"])
    check_ui(p)
    close()
    assert not errors, errors
    ctx.close()
    print(name,"source archive, offline download and offline lookup OK",flush=True)


if __name__ == "__main__":
    urls = {b["url"] for b in directory}
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path="/usr/bin/chromium", chromium_sandbox=True)
        try:
            for mobile in [False,True]:
                run(browser,mobile)
        finally:
            browser.close()
    print("All TCLOCS manual-only smoke tests passed.")
