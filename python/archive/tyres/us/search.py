from playwright.sync_api import sync_playwright
from pathlib import Path
pw=sync_playwright().start();b=pw.chromium.launch(executable_path='/usr/bin/chromium',chromium_sandbox=True)
ctx=b.new_context(ignore_https_errors=False)
p=ctx.new_page()
p.set_default_timeout(8800)
p.on("response",lambda r:print(r.status,r.url[:260],flush=True) if 'manuals' in r.url else None)
p.goto("https://www.kawasaki-onlinetechinfo.net/manuals",wait_until='domcontentloaded',timeout=21000)
p.wait_for_timeout(2000)
def info():
 print(p.locator('body').inner_text()[:1200],flush=True);print(p.locator('input,select').evaluate_all('els=>els.map(e=>[e.tagName,e.type,e.name,e.placeholder,e.getAttribute("aria-label")])')[:20],flush=True)
 p.screenshot(path="us/ss.png")
info()
b.close()
pw.stop()
