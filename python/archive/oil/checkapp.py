from playwright.sync_api import sync_playwright,expect
from pathlib import Path
import zipfile,os,csv,io,json,re
from urllib.request import urlopen
os.chdir(Path(__file__).resolve().parent)
root=Path('../app')
models=json.loads((root/'assets/data.json').read_text())['bikes']
oils=json.loads((root/'src/oil.json').read_text())
byname={(b['make'],b['model']):oils[str(b['id'])]for b in models}
url='http://localhost:3000/'
content=urlopen(url).read()
assert content==urlopen(url+'TCLOCS.html').read()==(root/'site/index.html').read_bytes()
with zipfile.ZipFile(io.BytesIO(urlopen(url+'TCLOCS-source.zip').read())) as z:
 assert z.read('TCLOCS/site/index.html')==content
 assert z.read('TCLOCS/src/oil.json')==(root/'src/oil.json').read_bytes()
 assert all('codes' not in r for r in json.loads(z.read('TCLOCS/assets/data.json'))['bikes'])
 assert not re.search(r'\bDfT\b|model[ -]codes?\b|[.]codes\b|generic model|"codes":|department for transport', content.decode(),re.I)
print('Offline, ZIP and source verified.')
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path='/usr/bin/chromium',chromium_sandbox=True)
 for width in [1380,390,320,800]:
  ctx=browser.new_context(viewport={'width':width,'height':820},accept_downloads=True)
  errors=[]
  page=ctx.new_page()
  page.on('pageerror',lambda e:errors.append(e))
  page.set_default_timeout(3500)
  if width==320:
   ctx.set_offline(True)
   ctx.route(url,lambda route:route.fulfill(body=content,content_type='text/html;charset=utf-8'))
  page.goto(url)
  l=page.locator
  def count(n):expect(l('.results-title .counter')).to_have_text(f'{n} models')
  def checkwidth():
   assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
   assert not page.evaluate('''()=>[...document.querySelectorAll('.oil-info,.oil-entry,.oil-panel,.toolbar,.drawer-body')].some(e=>e.scrollWidth>e.clientWidth+3)''')
  def tab(name):page.get_by_role('button',name=name,exact=True).click()
  def export(button):
   with page.expect_download() as dl:button.click()
   return list(csv.reader(dl.value.path().open(encoding='utf-8-sig')))
  def checkrows(rows,n):
   assert len(rows)==n+1
   for r in rows[1:]:
    s=byname[tuple(r[:2])]
    assert r[2:6]==[s['scope'],s['grade'],s['spec'],s.get('note','')]
    assert r[7:9]==[s['ref'],s['url']]
    assert r[10]==s.get('other',{}).get('url','')
  count(202)
  tab('Oil')
  assert page.url.endswith('#oil')
  count(202)
  checkwidth()
  if width==1380:
   matched=set()
   for k in range(11):
    for name,grade,scope,source in l('.oil-entry').evaluate_all("""es=>es.map(e=>[e.querySelector('.oil-name').getAttribute('aria-label'),e.querySelector('.oil-grade').innerText,e.querySelector('.oil-scope').innerText,e.querySelector('.oil-source').href])"""):
     b=next(b for b in models if name=='View '+b['make']+' '+b['model']+' details')
     info=oils[str(b['id'])]
     assert grade==info['grade'] and info['scope'] in scope and source==info['url'],(b['id'],grade,scope,source)
     matched.add(b['id'])
    if k<10:tab('Next page')
   assert len(matched)==202
   print('Checked 202 oil entries and source links across all 11 pages.')
  if width==390:l('.theme').click()
  checkrows(export(l('.controls .export')),202)
  grade=l('select[aria-label="Filter by oil grade"]')
  grade.select_option('5W-40')
  n=sum(bool(re.search(r'\b5W-40\b',s['grade'])) for s in oils.values())
  count(n)
  l('select[aria-label="Filter by make"]').select_option('BMW')
  n=sum(bool(re.search(r'\b5W-40\b',s['grade'])) for key,s in byname.items() if key[0]=='BMW')
  count(n)
  checkwidth()
  checkrows(export(l('.controls .export')),n)
  search=page.get_by_role('searchbox')
  search.fill('K1300S')
  count(1)
  expect(l('.oil-grade')).to_contain_text('10W-50')
  expect(l('.oil-note')).to_contain_text('BMW revised')
  l('.oil-id .save').click()
  l('.oil-name').click()
  expect(l('dialog .oil-panel .oil-scope')).to_contain_text('May 2009')
  assert l('dialog .oil-source').get_attribute('href').endswith('pdf#page=142')
  l('.inspect-model').click()
  expect(l('.chosen-bike')).to_contain_text('BMW K 1300 S')
  assert l('.inspect-tyres').count()==1 and l('.inspect-oil').count()==0
  l('.step-link').nth(3).click()
  expect(l('.inspect-oil')).to_contain_text('API SJ')
  l('.choose-pass').first.click()
  expect(l('.choose-pass').first).to_have_attribute('aria-pressed','true')
  checkwidth()
  page.reload()
  expect(l('.choose-pass').first).to_have_attribute('aria-pressed','true')
  expect(l('.inspect-oil')).to_contain_text('API SJ')
  l('.chosen-bike').click()
  l('.picker input').fill('My special bike')
  l('.custom-bike').click()
  l('.step-link').nth(3).click()
  assert not l('.inspect-oil').count()
  l('.navbar nav button').last.click()
  tab('Oil')
  count(1)
  expect(l('.oil-name')).to_contain_text('K 1300 S')
  tab('Tyres')
  count(1)
  expect(l('.tyre-content')).to_contain_text('36.3 psi')
  tab('Manuals')
  expect(l('.model-button')).to_contain_text('K 1300 S')
  l('.navbar nav button').first.click()
  tab('Oil')
  count(202)
  search.fill('Tornado Tre')
  count(1)
  assert l('.oil-source').count()==2
  checkwidth()
  search.fill('Tiger Explorer')
  count(1)
  expect(l('.oil-note')).to_contain_text('conflicting')
  l('.reset').click()
  count(202)
  l('button.about').click()
  checkrows(export(l('.downloads button').filter(has_text='Engine oil')),202)
  checkwidth()
  l('dialog .close').click()
  page.goto(url+'#oil/model/345')
  expect(l('dialog .oil-panel')).to_contain_text('10W-30')
  assert 'motos.honda.es' in l('dialog .oil-source').get_attribute('href')
  checkwidth()
  assert not errors,errors
  print(width,'passed filters, downloads, detail page, links, saved, inspection, custom bikes, layout, deep linking.')
  ctx.close()
 browser.close()
