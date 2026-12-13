from playwright.sync_api import sync_playwright
from pathlib import Path
import os
os.chdir(Path(__file__).parent)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',chromium_sandbox=True)
 p=b.new_page()
 p.on('pageerror',lambda err: print('Error',err))
 p.route('http://localhost:3000/',lambda r:r.fulfill(body=Path('stage.html').read_bytes(),content_type='text/html;charset=utf-8'))
 p.goto('http://localhost:3000/#oil')
 p.locator('.oil-entry').first.wait_for(timeout=2000)
 p.evaluate('document.fonts.ready')
 for width in [1440,1280,1024,926,796,716,620,430,416,390,356,350,320]:
  p.set_viewport_size({'width':width,'height':910})
  print(width,p.evaluate('''()=>{
    const rect=s=>document.querySelector(s).getBoundingClientRect(),result=rect(".results-title"),count=rect(".results-title .counter"),buttons=rect(".directory-mode"),ctl=rect(".controls"),sort=rect(".mobile-sort")
    return [document.documentElement.scrollWidth,Math.round(count.top-buttons.top),Math.round((sort.width?sort:ctl).left-count.right)].join(" ")
  }'''))
  if width in [1280,796,390,320]:p.screenshot(path=f'view{width}.png')
 p.set_viewport_size({'width':390,'height':844})
 p.get_by_role('searchbox').fill('MT07')
 p.screenshot(path='viewfilter.png')
 p.locator('.oil-name').first.click()
 p.wait_for_timeout(400)
 p.screenshot(path='viewdetail.png')
 p.locator('.inspect-model').click()
 p.locator('.step-link').nth(3).click()
 p.wait_for_timeout(300)
 p.screenshot(path='viewinspect.png')
 b.close()
