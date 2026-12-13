from pathlib import Path
from collections import Counter
import re,sys,json,os
os.chdir(Path(__file__).resolve().parent)
app=Path('../app')
models={str(b['id']):b for b in json.load(open(app/'assets/data.json'))['bikes']}
out={}
groups={'brit':['Triumph','Royal Enfield'],'italy':['Aprilia','Ducati','Benelli'],'us':['Indian','Kawasaki','Harley-Davidson'],'german':['BMW','KTM'],'japan':['Yamaha','Suzuki'],'honda':['Honda']}
for group,makes in groups.items():
 data=json.load(open(group+'.json'))
 assert not (out.keys() & data.keys())
 for i,r in data.items():
  assert models[i]['make'] in makes
  assert set(r).issubset({'spec','grade','scope','url','ref','note','reason'}),(i,r)
  assert all(type(x)==str and len(x) for x in r.values()),r
  assert r['scope'] and r.get('url','').startswith('https://'),r
  assert r.get('grade') and r.get('ref') or r.get('reason'),r
  if r.get('grade'):
   r['grade']=r['grade'].replace(' or SAE ',' or ')
   assert re.search(r'SAE \d{1,2}W-\d\d',r['grade']),r
  out[i]=r
extra=json.load(open('italy/extra900.json'))
b=out['176']
assert all(b[k]==extra[k] for k in ['grade','spec','ref'])
b['scope']='Tornado Tre 1130 and Novecento 900'
b['ref']='1130 · '+b['ref']
b['note']=extra['note']+' Check the 900 RS separately.'
b['other']={'ref':'900 · '+extra['ref'],'url':extra['url']}
b=out['202']
b.update(scope='RSV Mille · 1999 and 2002, Mille R · 2002',ref='1999 · Part 3, p. 122',
         note='Aprilia lists Extra Raid in 1999 and Extra Raid 4 or TEC 4T in 2002. Alternatives must meet or exceed both standards.',
         other={'ref':'2002 · Handbook p. 114','url':'https://www.manualslib.com/manual/363610/Aprilia-Rsv-Mille-2002.html?page=114#manual'})
missing=set(models)-set(out)
if missing:
 print('Pending',missing)
 if '--stage' not in sys.argv:raise ValueError('Missing models')
 for i in missing:
  out[i]={'scope':models[i]['edition'],'url':models[i]['url'],'reason':'Confirm the correct grade in your handbook.'}
out={i:out[i] for i in models}
print('compiled',len(out),'grades',sum('grade'in r for r in out.values()),'quality',sum('spec'in r for r in out.values()),'with notes',sum('note'in r for r in out.values()),'source targets',len({r['url']for r in out.values()}))
print(Counter(grade for x in out.values() for grade in re.findall(r'\b\d{1,2}W-\d{2}\b',x.get('grade',''))))
(app/'src/oil.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')

