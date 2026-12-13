from playwright.sync_api import sync_playwright
from pathlib import Path
import sys
pw=sync_playwright().start();b=pw.chromium.launch(executable_path='/usr/bin/chromium',chromium_sandbox=True)
ctx=b.new_context(ignore_https_errors=False)
p=ctx.new_page();p.set_default_timeout(3600)
for s,y in [(282,2008),(284,2004),(320,2002),(755,2002),(320,2001)]:
 try:
  url=f'https://www.kawasaki-onlinetechinfo.net/manuals?country=24&countryRegion=9&page=1&per_page=10&searchMode=vin&seriesName={s}&userType=CUSTOMER&viewMode=list&yearFrom={y}&yearTo={y}'
  p.goto(url,wait_until='domcontentloaded',timeout=20000)
  p.locator('h3').first.wait_for(timeout=3600)
  p.locator('h3').first.click()
  p.wait_for_timeout(1700);print(s,y,p.locator('body').inner_text()[-245:],flush=True)
 except Exception as e:print(s,y,e,p.locator('body').inner_text()[-160:],flush=True)
b.close()
