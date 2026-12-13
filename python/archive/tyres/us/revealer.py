import json,sys
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',chromium_sandbox=True)
 for i in sys.argv[1:]:
  url=Path('us/k'+i+'h.info').read_text().split()[1]
  ctx=b.new_context(ignore_https_errors=False)
  p=ctx.new_page()
  p.on('response',lambda r:print(i,r.status,r.url,flush=True))
  p.on('pageerror',lambda err:print('ERR',err))
  try:p.goto(url,wait_until='domcontentloaded',timeout=16000)
  except:pass
  p.wait_for_timeout(4400)
  p.screenshot(path='us/scr'+i+'.png')
  ctx.close()
 b.close()
