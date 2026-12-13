import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path='/usr/bin/chromium',chromium_sandbox=True)
 for size in sys.argv[1:]:
  dims,key,*rest=(size+'@').split('@')
  w,h=map(int,dims.split('x'))
  page=browser.new_page(viewport={'width':w,'height':h})
  page.on("pageerror",lambda err:print('ERROR',err))
  page.goto("http://localhost:3000/#"+key)
  page.wait_for_timeout(300)
  print(size,page.title(),page.evaluate('document.documentElement.scrollWidth'),page.locator("body").inner_text()[:100])
  page.screenshot(path='/workspace/work/'+str(w)+'-'+key.replace('/','-')+'.png')
  page.close()
 browser.close()
