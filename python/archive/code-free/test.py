from playwright.sync_api import sync_playwright, expect
import csv,json,zipfile,re,time
from pathlib import Path
from urllib.request import urlopen
from io import BytesIO
here=Path(__file__).resolve().parent
app=here.parent/'app'
base='http://localhost:3000/'
for n in range(181):
 if b'DfT model codes' not in (app/'site/index.html').read_bytes():break
 time.sleep(1)
else:raise TimeoutError('No refreshed build yet')
data=json.loads((app/'assets/data.json').read_text())['bikes']
models={(b['make'],b['model']) for b in data}
expected={str(b['id']) for b in data}
assert len(models)==202
assert len(expected)==202 and not expected&{'1','264','72'}
assert len({b['make']for b in data})==13
old={b['id']:b for b in json.loads((here/'before.json').read_text())}
assert {b['id'] for b in data}==set(old)
for b in data:
 prev=old[b['id']]
 assert 'codes' not in b and b.keys()==prev.keys(), b
 assert {k:v for k,v in b.items() if k!='model'}=={k:v for k,v in prev.items() if k!='model'},b
 if b['id'] in (32,53):
  year={32:'2024',53:'2002'}[b['id']]
  assert 'Ninja ZX-6R' in b['model'] and year in b['model'] and 'ZX6' not in b['model'],b
 else:
  assert b['model']==re.sub(r' \([^)]*\)$','',prev['model']), b
ban=re.compile(r'(?i)\bDfT\b|department for transport|model[ -]codes\b|generic model|\.codes\b|["\']codes["\']\s*:|R 1200 GS ADVENTURE RALLYE TE|GSX R1000K1')
def clean(txt,name):
 found=ban.search(txt)
 assert not found,(name,txt[max(0,found.start()-54):found.end()+54])
bundle=urlopen(base+'TCLOCS.html').read()
assert bundle==urlopen(base).read()==(app/'site/index.html').read_bytes()
with zipfile.ZipFile(BytesIO(urlopen(base+'TCLOCS-source.zip').read())) as z:
 for name in z.namelist():
  clean(name,'zip entry name')
  if Path(name).suffix in ('.html','.md','.txt','.json','.js','.mjs','.jsx','.css','.svg'):
   clean(z.read(name).decode('utf-8'),name)
 assert z.read('TCLOCS/site/index.html')==bundle
 assert json.loads(z.read('TCLOCS/assets/data.json'))['bikes']==data
 assert set(json.loads(z.read('TCLOCS/src/tyres.json')))==expected
 assert len([n for n in z.namelist() if '/logos/' in n])==13
for removed in ('400 models','43 makes','PCX 125','MTN320-A','CB500X','GS500','Tornado 125','Lexmoto','VIXEN'):
 assert removed.encode() not in bundle,removed
clean(bundle.decode('utf-8'),'TCLOCS.html')
print('Offline app, source archive, model IDs and tyre records match.')
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path='/usr/bin/chromium',chromium_sandbox=True)
 for width in [1360,390]:
  ctx=browser.new_context(viewport=dict(width=width,height=820),accept_downloads=True)
  p=ctx.new_page()
  errors=[]
  p.on('pageerror',lambda err:errors.append(err))
  p.set_default_timeout(3500)
  l=p.locator
  p.goto(base)
  p.evaluate("""()=>{
    localStorage.setItem('tclocs.saved',JSON.stringify([1,2,25,72,264]));
    const record={id:'old',bikeId:264,label:'',started:Date.now(),updated:Date.now(),completed:null,step:0,answers:{tyres:'issue'},notes:{tyres:'Kept my original note'},summary:'',mileage:'111',unit:'mi'}
    localStorage.setItem('tclocs.inspectionLog.v1',JSON.stringify({current:'old',records:[record]}))
  }""")
  p.reload()
  count=l('.results-title .counter')
  expect(count).to_have_text('202 models')
  assert p.evaluate("JSON.parse(localStorage.getItem('tclocs.saved'))")==[2,25]
  assert l('select[aria-label="Filter by make"] option').count()==14
  search=p.get_by_role('searchbox')
  for attr in ('placeholder','aria-label'):
   assert 'code' not in search.get_attribute(attr).lower()
  for q in ('R 1200 GS ADVENTURE RALLYE TE','GSX R1000K1','CB500X' ,'Suzuki GS500','Yamaha MTN320-A','ER500','Bullet 500','WW125AP','PCX 125','125 Duke','Aprilia RS 125','XTRAINER','Bullet Classic','Sur-Ron','Vixen HT125'):
   search.fill(q)
   assert count.text_content()=='0 models',(q,count.text_content())
  for q in ('TMAX 530','Yamaha TMAX 530','Kawasaki Ninja ZX-6R','BMW R 1200 GS','tenere 700'):
   search.fill(q)
   names=l('.model-button').all_inner_texts()
   expected_n=2 if 'Ninja' in q else 1
   assert len(names)==expected_n,(q,names)
   if 'Ninja' in q:
    assert all(any(y in s for s in names) for y in ('2002','2024')),names
   if q=='TMAX 530':
    l('.model-button').click()
    expect(l('.identity h2')).to_have_text('TMAX 530')
    clean(l('dialog').inner_text(),'TMAX details')
    assert not l('dialog .codes, dialog [download], dialog [title*="Download"], dialog input[aria-label*="code"]').count()
    assert l('.manual-card a.primary').count()==1
    l('dialog .close').click()
    expect(l('dialog')).to_have_count(0)
  search.fill('')
  l('.navbar .about').click()
  expect(l('.about-content')).to_be_visible()
  clean(l('.about-content').inner_text(),'about dialog')
  l('dialog .close').click()
  expect(l('dialog')).to_have_count(0)
  for tyres in [False,True]:
   if tyres:l('.directory-mode button:last-child').click()
   with p.expect_download() as event:l('.controls .export').click()
   file=event.value
   rows=list(csv.reader(file.path().open(encoding='utf-8-sig')))
   clean(file.path().read_text(encoding='utf-8-sig'),'csv export')
   assert not any('registration'  in col.lower() for col in rows[0])
   assert {tuple(x[:2]) for x in rows[1:]}==models
   assert len(rows)>405 if tyres else len(rows)==203
   print(width,file.suggested_filename,len(rows)-1,'data rows')
  search.fill('MT-03')
  expect(l('.tyre-name')).to_contain_text('MT-03 660')
  expect(l('.tyre-content')).to_contain_text('210 kPa')
  expect(l('.tyre-content')).to_contain_text('1.6 mm')
  l('.navbar nav button').nth(2).click()
  expect(count).to_have_text('2 models')
  assert len(l('.model-button').all())==2
  assert 'R 1200 GS' in l('main').inner_text() and 'MT-07' in l('main').inner_text()
  l('.navbar nav button').nth(1).click()
  expect(l('.chosen-bike')).to_contain_text('Choose motorcycle')
  l('.chosen-bike').click()
  assert l('.picker-row').count()==202
  l('.picker input').fill('R 1200 GS ADVENTURE RALLYE TE')
  assert l('.picker-row:not(.custom-bike)').count()==0
  l('.picker input').fill('ZX-6R')
  expect(l('.picker-row:not(.custom-bike)')).to_have_count(2)
  l('.picker input').fill('CB500X')
  assert l('.picker-row:not(.custom-bike)').count()==0
  l('.picker input').fill('MT-03')
  expect(l('.picker-row:not(.custom-bike)')).to_contain_text('MT-03 660')
  l('.picker-row:not(.custom-bike)').click()
  expect(l('.chosen-bike')).to_contain_text('MT-03 660')
  expect(l('.inspect-tyres')).to_contain_text('1.6 mm')
  l('.inspection-tools .outline').click()
  expect(l('.journal-name')).to_have_count(2)
  expect(l('.journal-name').last).to_contain_text('Removed model #264')
  for pos in (0,1):
   with p.expect_download() as dl:l('.journal-card [title="Download CSV"]').nth(pos).click()
   inspection=dl.value
   assert inspection.suggested_filename.startswith('TCLOCS-inspection-')
   clean(inspection.path().read_text(encoding='utf-8-sig'),'inspection CSV')
   records=list(csv.DictReader(inspection.path().open(encoding='utf-8-sig')))
   assert len(records)>20
   if pos: assert any(r['Result']=='Issue' and r['Item notes']=='Kept my original note' and r['Motorcycle']=='Removed model #264' for r in records)
   else: assert all('MT-03 660' in r['Motorcycle'] for r in records)
  l('.journal-name').last.click()
  expect(l('.chosen-bike')).to_contain_text('Removed model #264')
  assert l('.inspect-tyres').count()==0
  assert p.evaluate("JSON.parse(localStorage.getItem('tclocs.inspectionLog.v1')).records.find(r=>r.id==='old').notes.tyres")=='Kept my original note'
  p.goto(base+'#directory/model/1')
  expect(count).to_have_text('202 models')
  assert not l('dialog, [role=dialog]').count()
  p.goto(base+'#directory/model/2')
  expect(l('dialog, [role=dialog]')).to_contain_text('R 1200 GS')
  clean(l('dialog').inner_text(),'BMW details')
  assert not l('dialog .codes, dialog [download], dialog [title*="Download"], dialog input[aria-label*="code"]').count()
  l('.inspect-model').click()
  expect(l('.chosen-bike')).to_contain_text('BMW R 1200 GS')
  p.reload()
  expect(l('.chosen-bike')).to_contain_text('BMW R 1200 GS')
  assert p.evaluate('document.documentElement.scrollWidth')<=width
  assert not errors,errors
  print(width,'Checks passed for directory, saved, inspections, tyres, history and deep links.')
  ctx.close()
 page=browser.new_page()
 page.context.set_offline(True)
 page.context.route(base,lambda route:route.fulfill(body=bundle,content_type='text/html; charset=utf-8'))
 page.goto(base)
 expect(page.locator('.results-title .counter')).to_have_text('202 models')
 page.get_by_role('searchbox').fill('TMAX 530')
 expect(page.locator('.model-button')).to_contain_text('530')
 print('Offline test passed.')
 browser.close()

