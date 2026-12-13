from urllib.request import urlopen
import concurrent.futures,re
import sys
urls=sys.argv[1:]
def get(p):
 i,url=p
 try:
  r=urlopen(url,timeout=9)
  data=r.read()
  if data.startswith(b'%PDF'):
   open('source'+str(i)+'.pdf','wb').write(data)
   print('FOUND',i,url,r.url);return
  open('page'+str(i)+'.html','wb').write(data)
  print(i,r.status,r.url,len(data),[a for a in re.findall(r'<a [^>]+>[^<]{0,100}',data.decode(errors='replace')) if any(t in str(a).lower() for t in ('cloc','resource','checklist','inspection','library','rider-tips'))][:12])
 except Exception as e: print(i,str(e))
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as e:list(e.map(get,enumerate(urls)))
