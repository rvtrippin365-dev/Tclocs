from playwright.sync_api import sync_playwright
import json,csv,traceback
from pathlib import Path
data=json.loads(Path('../data.json').read_text())
bikes=data['bikes']
errors=[]
def test(title,f):
 try:
  f()
  print(title,': OK')
 except Exception as e:
  print(title,': FAIL',type(e),str(e))
  traceback.print_exc()
  errors.append(title)
def fill(q):
 page.locator('input[type=search]').fill(q)
def display():
 return page.locator('.models tbody tr').evaluate_all("rs=>rs.map(r=>[parseInt(r.querySelector('.rank').textContent),parseInt(r.querySelector('.total').firstChild.textContent.replaceAll(',','')),r.querySelector('.manual a').getAttribute('href')])")
def setup():
 page.goto('http://localhost:3000')
 page.wait_for_selector('.models')
def reset():
 page.locator('.brand-button').click()
def search():
 for q,expected in [('C 90',288),('R 1200 R',321),('PCX125',1),('WW 125 A-P',1),('WW125AP',1),('PCX 125',1),('Honda PCX125',1),('HONDA WW125',1),('Honda',1),('BMW R1200GS',2),('Honda CBR1100',181),('MT07',25),('Street Triple',4),('Piaggio X9 125',400),('#326',326),('GPD125',3),('Harley-Davidson Breakout',177),('Vespa GTS 300',29)]:
  fill(q)
  results=display()
  print('query',q,'ranks',[row[0] for row in results][:6],page.locator('.results-title .counter').text_content())
  if not any(rank==expected for rank,_,_ in results): errors.append(q)
 fill('QQQQXXX')
 assert page.locator('.empty').count()
 page.get_by_role('button',name='Clear all filters').click()
 assert len(display())==20
def checking():
 reset()
 import openpyxl
 with open(next(Path('../../attachments').glob('*/*.xlsx')),'rb') as fp:
  w=openpyxl.load_workbook(fp,data_only=True,read_only=True)
  ranking=list(w['Top 400'].values)[5:]
  annual=list(w['Annual Registrations'].values)[5:]
  codes=list(w['DfT Model Codes'].values)[5:]
  w.close()
 for i in range(20):
  rows=display()
  assert rows==[[row[0],row[3],row[8]] for row in ranking[20*i:20*i+20]],(i,rows[0])
  if i<19: page.get_by_label('Next page').click()
 assert not page.get_by_label('Next page').is_enabled()
 reset()
 for year in range(2001,2027):
  page.get_by_label("Filter by year").select_option(str(year))
  rows=display()
  expected=[[r[0],a[year-2001+4],r[8]] for r,a in zip(ranking,annual)]
  expected.sort(key=lambda r:-r[1])
  assert rows==expected[:20],(year,rows[:2],expected[:2])
 page.get_by_role('button',name='2026 H1 regs.').click()
 assert display()[0][1]==0
 reset()
 page.get_by_role('button',name='Rank',exact=True).click()
 assert display()[0][0]==400
 page.get_by_role('button',name='Motorcycle',exact=True).click()
 print('Sorted names top',display()[:3])
 reset()
 with page.expect_download() as download:
  page.get_by_label('Export results as CSV').click()
 download.value.save_as('export.csv')
 rows=list(csv.reader(open('export.csv',encoding='utf-8-sig')))
 assert len(rows)==401
 for i,(r,a) in enumerate(zip(ranking,annual)):
  rec=rows[i+1]
  assert rec[:4]==[str(v) for v in r[:4]]
  assert rec[4:30]==list(map(str,a[4:30]))
  assert rec[30:-1]==[str(v or '') for v in r[5:9]]
  assert rec[-1]==(bikes[i]['library'] or '')
def manual():
 reset()
 for label,n in [('direct',331),('Model manual page',25),('Model search',25),('Manual download listing',19),('Owner’s manual',281),('Service manual',36),('Rider’s manual',3),('Manual',11)]:
  page.get_by_label('Filter by manual type').select_option(label)
  assert page.locator('.results-title .counter').text_content().startswith(str(n)+' ')
 page.get_by_label('Filter by manual type').select_option('Model search')
 page.get_by_label('Filter by make').select_option('Honda')
 assert len(display())==1 and display()[0][0]==67
 page.locator('.model-button').first.click()
 assert page.locator('.manual-card .primary').get_attribute('href')==bikes[66]['url']
 page.keyboard.press('Escape')
 page.wait_for_selector('.drawer',state='detached')
 reset()
def detail():
 reset()
 page.locator('.model-button').first.click()
 page.wait_for_url('**/#directory/model/1')
 assert page.locator('.manual-card .primary').get_attribute('href')==bikes[0]['url']
 assert page.locator('.manual-card a.outline').get_attribute('href')==bikes[0]['library']
 page.get_by_role('button',name='Table',exact=True).click()
 assert page.locator('.annual-scroll tbody tr').count()==26
 v=page.locator('.annual-scroll tbody td').all_text_contents()
 assert [int(c.replace(',','')) for c in v]==bikes[0]['years']
 with page.expect_download() as download:
  page.get_by_label('Download all model codes').click()
 download.value.save_as('codes.csv')
 rows=list(csv.reader(open('codes.csv',encoding='utf-8-sig')))
 assert [[*r[3:-1],int(r[-1])] for r in rows[1:]]==bikes[0]['codes']
 page.get_by_label('Next model').click()
 page.wait_for_url('**/#directory/model/2')
 page.go_back()
 page.wait_for_selector('.drawer',state='detached')
 assert page.locator('.models').count()==1
 page.go_forward()
 page.wait_for_selector('.drawer')
 assert page.locator('.identity h2').text_content()==bikes[1]['model']
 page.get_by_label('Close',exact=True).click()
 page.wait_for_selector('.drawer',state='detached')
def bookmarks():
 reset()
 page.locator('.models .save').nth(0).click()
 page.locator('.models .save').nth(2).click()
 page.locator('.navbar nav button').last.click()
 page.reload()
 assert [r[0] for r in display()]==[1,3],display()
 page.locator('.models .save').first.click()
 assert [r[0] for r in display()]==[3]
 page.locator('.model-button').first.click()
 page.locator('.save-large').click()
 page.get_by_label('Close',exact=True).click()
 page.wait_for_selector('.drawer',state='detached')
 assert page.locator('.empty').count()
def offline():
 reset()
 page.get_by_label('About the data',exact=True).first.click()
 with page.expect_download() as d: page.locator('dialog').get_by_text("Original workbook").click()
 d.value.save_as('original.xlsx')
 assert Path('original.xlsx').read_bytes()==next(Path('../../attachments').glob('*/*.xlsx')).read_bytes()
 with page.expect_download() as d: page.locator('dialog').get_by_text("Download offline app").click()
 d.value.save_as('TCLOCS.html')
 context.set_offline(True)
 page.route('http://localhost:3000/offline-test',lambda route:route.fulfill(path='TCLOCS.html',content_type='text/html'))
 page.goto('http://localhost:3000/offline-test')
 assert len(display())==20
 fill('WW 125 A-P')
 assert display()[0][0]==1
 page.locator('.model-button').first.click()
 page.wait_for_selector('.manual-card')
 page.get_by_label('Close',exact=True).click()
 page.wait_for_selector('.drawer',state='detached')
 assert page.locator('.models').count()==1
 page.locator('.navbar nav button').nth(1).click()
 assert page.locator('.annual-bars').count()==1
 assert page.locator('.trend-head h2').text_content().startswith('1,981,126')
 page.get_by_label('Filter trends by make').select_option('Honda')
 assert page.locator('.trend-head h2').text_content().startswith(f"{sum(b['total'] for b in bikes if b['make']=='Honda'):,}")
 page.get_by_role('button',name='View models').click()
 assert page.locator('.results-title .counter').text_content().startswith('75 ')
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path='/usr/bin/chromium',chromium_sandbox=True)
 context=browser.new_context(accept_downloads=True,viewport={'width':1400,'height':1050})
 page=context.new_page()
 page.set_default_timeout(2500)
 page.on('pageerror',lambda e:print('PAGEERROR',e))
 page.on('console',lambda e:print('Console',e.text) if e.type=='error' else None)
 for name,f in [('Search',search),('All ranks, years, CSV',checking),('Manuals',manual),('Detail',detail),('Bookmarks',bookmarks),('Offline',offline)]:
  context.set_offline(False)
  setup()
  test(name,f)
 browser.close()
print(errors)
