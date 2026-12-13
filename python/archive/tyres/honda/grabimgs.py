import sys,time
from pathlib import Path
from basics import bikes as hondas
sys.path.insert(0,'..')
from mlpages import *
def imgs(i,n):
 p=Path('pages/'+str(i)+'-'+str(n))
 f=Path('honda/'+str(i)+'-'+str(n)+'.png')
 if not p.exists() or f.exists() or Path(str(f)+'.info').exists():return
 if Path(str(p)+'.txt').exists() and not sys.argv[1:]:return
 d=html.parse(str(p))
 u=d.xpath('//link[@as="image"]/@href')
 if not u:return
 print(u[0],flush=True)
 download(u[0],f)
 time.sleep(.6)
if sys.argv[1:]:
 for i in sys.argv[1:]:imgs(*i.split('-'))
else:
 end=time.time()+340
 while time.time()<end:
  for f in sorted(Path('pages').glob('*.info')):
   if f.stem.count("-")!=1: continue
   i,n=f.stem.split('-')
   if i in hondas and time.time()-f.stat().st_mtime>1:imgs(i,n)
  time.sleep(5)
