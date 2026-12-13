from facts import *
from collections import Counter
from urllib.parse import urlsplit
def audit():
 data={int(k):v for k,v in json.load(open('../results/euro.json')).items()}
 assert data==R 
 assert sorted(data)==sorted(bikes)
 for i,v in data.items():
  ref=v['ref']
  link=v['url']
  pages=list(map(int,re.findall(r'\d+',ref)))
  out=[]
  for n in pages:
   if link.startswith(bikes[i]['url']):
    p=Path(f'../pages/{i}-{n}.txt')
    if 'PDF' in ref:raw=Path(f'../cache/{i}.txt').read_text().split('\f')[n-1]
    elif i==305 and n==253: assert Path('305-253.png').stat().st_size>1000;raw=''
    else:raw=p.read_text()
   else:
    k=next((k for k,u in urls.items() if link.startswith(u)),None)
    assert k,(i,link)
    if 'PDF' in ref:raw=Path(k+'.txt').read_text().split('\f')[n-1]
    else:
     if k=='140c' and n==86:raw=next(x for x in Path('140c.txt').read_text().splitlines() if x.startswith('Page 86'))
     else:raw=Path(k+'-'+str(n)+'.txt').read_text()
   out.append(raw)
  if i==55:
   assert Path('55b-64.jpg').stat().st_size>1000
   continue
  raw='\n'.join(out).replace(',','.').replace(' ','').replace('\n','').lower()
  if i==202:
   assert 'pressurekpa(bar)' in raw
   for val in ['230(2.3)', '250(2.5)', '280(2.8)']:assert val in raw
   raw+= ''.join(v+'kpa'+r+'bar' for v,r in re.findall(r'([0-9]{3})\(([0-9]\.[0-9])\)',raw))
  if i==305:
   assert 'lessthan2smm(0.08in)' in raw
   raw=raw.replace('2smm','2mm')
  for row in v.get('p',[])+v.get('t',[]):
   for val in row[1:]:
    for m in re.finditer(r'(?:\d+(?:\.\d+)?)(?:\s*)(?:psi|kPa|bar|mm|in)',val,re.I):
     s=m[0].lower().replace(' ','')
     if s not in raw:print(i,s,'verify in PDF manually')
  if 'wear' in v and not re.search('marks|wear',raw,re.I):print(i,'check wear')
 print(Counter(bikes[i]['make'] for i in data))
 print('never fetched',[(i,p) for i,v in data.items() for p in [v['url']] if not p.startswith(bikes[i]['url']) and not any(p.startswith(u) for u in urls.values())])
if __name__=='__main__':audit()
