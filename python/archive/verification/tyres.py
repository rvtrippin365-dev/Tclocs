import csv,io,re,json
from pathlib import Path
from playwright.sync_api import expect,sync_playwright
from zipfile import ZipFile
here=Path(__file__).absolute().parent
specs=json.load(open(here.parent/'app/src/tyres.json'))
base="http://localhost:3000/"
def run(b,width):
 mobile=width<=500
 ctx=b.new_context(viewport={'width':width,'height':870},is_mobile=mobile,has_touch=mobile,accept_downloads=True)
 p=ctx.new_page()
 p.set_default_timeout(4500)
 errors=[]
 p.on('pageerror',lambda err:errors.append(str(err)))
 e=p.locator
 def click(s):
  if type(s) is str:s=e(s)
  s.tap() if mobile else s.click()
 def check(name):
  p.wait_for_timeout(300)
  p.screenshot(path=here/f'{name}{width}.png')
  assert p.evaluate('document.documentElement.scrollWidth <= innerWidth + 1'),name
  over=p.evaluate("""() => [...document.querySelectorAll('.tyre-table,.tyre-panel,.tyre-id,.tyre-unavailable,dialog[open],.toolbar,.tyre-entry')].filter(el=>el.scrollWidth>el.clientWidth+2).map(el=>el.className)""")
  assert not over,(name,over)
 def export():
  with p.expect_download() as d:click('.controls .export')
  assert d.value.suggested_filename.startswith('TCLOCS-tyres')
  with d.value.path().open(encoding='utf-8-sig',newline='') as f:rows=list(csv.DictReader(f))
  return rows
 p.goto(base)
 click('.directory-mode button:last-child')
 check('tyres')
 rows=export()
 assert len(rows)==sum(max(1,len(v.get('p',[])))+max(1,len(v.get('t',[]))) for v in specs.values())
 assert len(set((r['Make'],r['Model / family'])for r in rows))==400
 for r in rows:
  if r['Front'] or r['Rear']:
   assert r['Source pages'] and r['Source or lookup'].startswith('https://') and r['Applies to']
  else:assert r['Notes'] or r['Unverified information'] or r['Wear guidance'],r
 e('.manual-select select').select_option('both')
 expect(e('.results-title .counter')).to_contain_text(str(sum(bool(v.get('p') and v.get('t') and '—' not in str(v['p']+v['t'])) for v in specs.values())))
 click('.reset')
 expect(e('.results-title .counter')).to_contain_text('400')
 p.get_by_role('searchbox').fill('PCX125')
 check('search')
 expect(e('.tyre-entry')).to_have_count(1)
 expect(e('.tyre-entry')).to_contain_text('200 kPa (29 psi)')
 expect(e('.tyre-entry')).to_contain_text('250 kPa (36 psi)')
 expect(e('.tyre-entry')).to_contain_text('wear indicator')
 rows=export()
 assert len(rows)==3 and rows[-1]['Front']=='' and rows[0]['Front']=='200 kPa (29 psi)'
 click('.tyre-name')
 check('detail')
 expect(e('.drawer .tyre-table')).to_have_count(1)
 click('.inspect-model')
 expect(e('.inspect-tyres')).to_contain_text('200 kPa (29 psi)')
 check('inspect')
 click('.tyre-panel summary')
 click(e('.choose-pass').first)
 expect(e('.progress-block progress')).to_have_attribute('value','1')
 assert not e('.inspect-tyres .tyre-table').is_visible()
 click(e('.navbar nav button').first)
 click('.directory-mode button:last-child')
 p.get_by_role('searchbox').fill('GPD125-A')
 expect(e('.tyre-entry').first).to_contain_text('1.6 mm')
 click('.theme')
 check('dark')
 p.get_by_role('searchbox').fill('Skyjet')
 expect(e('.tyre-entry').first).to_contain_text('unverified')
 expect(e('.tyre-table')).to_have_count(0)
 check('missing')
 click('.directory-mode button:first-child')
 expect(e('.models')).to_have_count(1)
 assert not errors,errors
 ctx.close()
 print('Passed CSV, tyre view, inspection lookup, filters, model, dark mode and unavailable data',width,flush=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',chromium_sandbox=True)
 for width in [390,1360,320,775]:run(b,width)
 b.close()
