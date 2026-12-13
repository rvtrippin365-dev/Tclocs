from lib import *
from lxml import html
from concurrent.futures import ThreadPoolExecutor
import time,subprocess
def fetch(t):
 i,p=map(int,t.split('-'))
 target=Path(f'{t}.txt')
 if not target.exists():
  old=src/f'tyres/pages/{t}.txt'
  if old.exists():target.write_text(old.read_text())
  else:
   if not Path(t).exists():
    u=bikes[i]['url']+f'?page={p}'
    r=subprocess.run(['curl','-fsSL','--max-time','25','--retry','1',u,'-o',t])
    if r.returncode:print(t,'failed');return
    time.sleep(.6)
   doc=html.fromstring(Path(t).read_text())
   s='\n'.join(par(e) for e in doc.xpath('//div[@class="pdf"]//div[@style]//text()'))
   target.write_text(s)
 txt=par(target.read_text())
 print(t,len(txt),re.findall(r'.{0,16}(?:\b20[012][0-9]\b|385[0-9]{4,5}|10W/|1050\s?cc|[0-9]\s?W/).{0,62}',txt,re.I)[:4],flush=True)
if __name__=='__main__':
 with ThreadPoolExecutor(2)as ex:list(ex.map(fetch,sys.argv[1:]))
