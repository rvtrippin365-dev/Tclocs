import sys
sys.path.insert(0,'.')
from mlpages import *
import time,concurrent.futures as f
from others.read import bikes
other={71:'869243/Kymco-Agility-City-125.html',128:'458351/Peugeot-V-Clic.html',-314:'638999/Baotian-Bt49qt-9.html',-285:'1366393/Husqvarna-Tx-125.html',-356:'1570926/Sur-Ron-Light-Bee.html',-33:'940197/Vespa-Px-125-T5.html'}
other.update({-123:"3046278/Zontes-Zt125-G1.html",-313:"1930558/Vespa-S-125.html",-3140:"1856780/Vespa-S-125ie-3valvole.html",-3150:"2914619/Vespa-946-E4-Emea-2021.html",-145:"3834633/Qingqi-Qm125gy-2.html",-71:"393386/Kymco-Agility-125.html",-78:"1356876/Vespa-Et2-50.html",-230:"825253/Vespa-Gt-125.html",-224:"1319716/Vespa-Gts-Super-300-Ie-2008.html"})
other.update({-711:"4001296/Kymco-Agility-16Plus-50-4t.html",-712:"627957/Kymco-Aglity-50.html",-713:"766732/Kymco-Agility-125.html",-714:"977591/Kymco-Agility-125.html",-715:"2559129/Kymco-Agility-125.html",-1451:"1060670/Qingqi-Qmgy.html",-1452:"1054933/Qingqi-Qm110gy.html",-1453:"969929/Qingqi-Qm200gy-B.html"})
for i,url in other.items():mlbikes[i]={'url':'https://www.manualslib.com/manual/'+url}
def load(i,n):
 if n:
  s=page(i,n)
  print(i,n,len(s),flush=True)
 else:
  p=Path(f'others/{i}')
  download(mlbikes[i]['url'].split('?')[0],p)
  if not p.exists():print('failed',i); return
  d=html.fromstring(p.read_text())
  out={}
  for a in d.xpath('//a[contains(@href,"?page=")]'):
   if a.get('href').split('?')[0] not in mlbikes[i]['url']:continue
   num=int(re.search('page=(\\d+)',a.get('href'))[1]);v=txt(a.text_content())
   if v.startswith('Page '):v=txt(a.xpath('ancestor::li[1]')[0].text_content())
   if not v.isnumeric() and len(v)>len(out.get(num,'')):out[num]=v
  Path(f'others/{i}-alt.txt').write_text('\n'.join(f'{n} {v}' for n,v in sorted(out.items())))
  print(i,'index',len(out),flush=True)
 time.sleep(.2)
if __name__=='__main__':
 p={int(x.split(':')[0]):[int(k) for k in x.split(':')[1].split(',')] for x in sys.argv[1:]}
 with f.ThreadPoolExecutor(1) as ex:list(ex.map(lambda t:load(*t),[(i,n) for i in p for n in p[i]]))
