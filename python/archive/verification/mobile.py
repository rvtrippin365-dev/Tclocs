from playwright.sync_api import sync_playwright
from pathlib import Path
import json
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',chromium_sandbox=True)
 c=b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True)
 page=c.new_page()
 page.set_default_timeout(4000)
 page.on("pageerror",lambda e:print("error",e))
 page.goto('http://127.0.0.1:3000')
 page.locator('.theme').tap()
 page.wait_for_timeout(200)
 page.screenshot(path='dark.png')
 page.locator('.theme').tap()
 page.get_by_label('Sort models').select_option('rank,-1')
 assert page.locator('.rank').first.text_content()=='400'
 page.locator('.models .save').first.tap()
 page.locator('nav button').nth(2).tap()
 assert page.locator('.rank').first.text_content()=='400'
 page.locator('.model-button').first.tap()
 assert page.locator('.identity h2').text_content()=='X9 125'
 page.get_by_label('Close',exact=True).tap()
 page.locator('.brand-button').tap()
 page.get_by_role('searchbox').fill('WW 125 A-P')
 page.locator('.model-button').first.tap()
 page.locator('.code-search input').fill('ww125ap')
 assert page.locator('.codes tbody tr').count()==1
 page.get_by_label('Close',exact=True).tap()
 page.locator('.utilities .about').tap()
 with page.expect_download() as d:
  page.get_by_text('App source',exact=True).tap()
 d.value.save_as('mobile.zip')
 assert Path('mobile.zip').read_bytes()==Path('../app/site/TCLOCS-source.zip').read_bytes()
 page.get_by_label('Close',exact=True).tap()
 page.locator('.brand-button').tap()
 for width in (320,360,375,390,420,500,600,714,716,770,820,845,980,997,1100,1250,1440,1600):
  page.set_viewport_size({'width':width,'height':825})
  assert page.evaluate("document.documentElement.scrollWidth")<=width, width
  assert page.locator('.hero h1').bounding_box()['height']<110
 print('Mobile taps, saved, lookup, code filter, source download and responsive sweep passed')
 b.close()
