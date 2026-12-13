from h import *
import os,subprocess,time,concurrent.futures as cf
from lxml import html
from urllib.parse import urljoin
pages=Path('pages');pages.mkdir(exist_ok=True)
def fetch(url,p):
 if p.exists():return True
 ret=subprocess.run(['curl','-fsSL','--max-time','36','--connect-timeout','12','--retry','1','--retry-delay','1','-o',str(p)+'.part','-w','%{http_code} %{url_effective}',url],capture_output=True)
 Path(str(p)+'.info').write_bytes(ret.stdout+b'\n'+ret.stderr)
 if ret.returncode==0:
  os.rename(str(p)+'.part',p)
  return True
 print('err',url,ret.stderr,flush=True)
 return False
def run(k):
 try:
  i,n=map(int,k.split('-'))
  pref=pages/k
  arr=[p/k for p in (ty/'pages',Path('../pages'),pages) if (p/k).exists()]
  src=arr[0] if arr else pref
  base=bikes[i]['url'].split('?')[0]
  if not fetch(base+'?page='+str(n),src):return
  d=html.parse(str(src))
  u=d.xpath('//link[@as="image"]/@href')
  if not u: print('No image',k,flush=True);return
  f=Path(str(pref)+'.png')
  target=Path(str(pref)+'.jpg')
  if fetch(urljoin(base,u[0]),f):
   subprocess.run(['convert',str(f),'-background','white','-alpha','remove','-resize','1250x1250>',str(target)])
   print('Ready',k,flush=True)
  time.sleep(.35)
 except Exception as e:print(k,e,flush=True)
if __name__=='__main__':
 with cf.ThreadPoolExecutor(max_workers=3)as ex:list(ex.map(run,sys.argv[1:]))
