import os,json,re,subprocess,time,concurrent.futures as f,threading,sys
from pathlib import Path
from urllib.parse import urlparse
os.chdir(Path(__file__).parent)
bikes=json.load(open('../app/assets/data.json'))['bikes']
def download(url,target):
 p=Path(target)
 if p.exists():return
 try:
  u=subprocess.run(['curl','-fsSL','--max-time','65','--connect-timeout','12','--retry','1','--retry-delay','1','--max-filesize','95000000','-o',str(p)+'.part','-w','%{http_code} %{url_effective}',url],capture_output=True,timeout=145)
  Path(str(p)+'.info').write_bytes(u.stdout+b'\n'+u.stderr)
  if u.returncode==0:os.rename(str(p)+'.part',p)
 except Exception as e:print(e)
def fetch(group):
 url,ids=group;i=ids[0]
 p=Path('cache/'+str(i))
 download(url,p)
 if p.exists():
  with p.open('rb') as file:pdf=b'%PDF' in file.read(1000)
  if pdf:subprocess.run(['pdftotext','-layout',str(p),str(p)+'.txt'],capture_output=True,timeout=140)
  for j in ids[1:]:
   for suf in ['', '.info','.txt']:
    if Path(str(p)+suf).exists() and not Path('cache/'+str(j)+suf).exists():os.link(str(p)+suf,'cache/'+str(j)+suf)
  print('OK',ids,p.stat().st_size,'PDF' if pdf else '',flush=True)
 else:print('ERR',ids,flush=True)
 time.sleep(.26)
if __name__=='__main__':
 part=sys.argv[1]
 pool={}
 for b in bikes:
  if ('manualslib.' in b['url'])!=(part=='ml'):continue
  pool.setdefault(b['url'],[]).append(b['id'])
 with f.ThreadPoolExecutor(4 if part=='ml' else 7) as ex: list(ex.map(fetch,pool.items()))
