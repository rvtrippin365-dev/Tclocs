import json,re,sys,os
from pathlib import Path
import subprocess
from time import sleep
from concurrent.futures import ThreadPoolExecutor
from lxml import html
a=Path.cwd()
sys.path.insert(0,str(a.parent.parent/'tyres'))
from mlpages import lay
os.chdir(a)
bikes={b['id']:b for b in json.load(open('../../app/assets/data.json'))['bikes'] if b['make'] in ['Ducati','Aprilia','Benelli']}
urls={k:b['url'] for k,b in bikes.items()}
urls.update({'202b':'https://www.manualslib.com/manual/363604/Aprilia-Rsv-Mille-Part-3-1999.html','202c':'https://www.manualslib.com/manual/363610/Aprilia-Rsv-Mille-2002.html'})
def load(item):
 k,n=item
 name=str(k)+'-'+str(n)
 u=urls[k]+'?page='+str(n)
 p=Path(name)
 if Path('../pages/'+name+'.txt').exists():
  Path(name+'.txt').write_text(Path('../pages/'+name+'.txt').read_text())
  return
 if not p.exists():
  r=subprocess.run(['curl','-fsSL','--max-time','35',u,'-o',name])
  if r.returncode:print('Err',k,n);return
  sleep(.7)
 d=html.fromstring(p.read_text())
 t=lay(d)
 Path(name+'.txt').write_text(t)
 print(k,n,len(t),[line for line in t.splitlines() if re.search(r'engine oil|10W|15W|5W|SAE|JASO|API|Advance',line,re.I)][:4],flush=True)
if __name__=='__main__':
 items={187:[302,303,317],'202b':[56],'202c':[114],214:[34,35],389:[39,61],396:[177,182],398:[169,174]}
 with ThreadPoolExecutor(2) as pool:list(pool.map(load,[(k,n) for k,ar in items.items() for n in ar]))
