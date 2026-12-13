from get import *
from lxml import html
def task(b):
 i=b['id']
 if i==116:download('https://www.kawasaki.com/en-us/owner-center/service-manuals/2009/ER650C9F','us/116h')
 data=html.parse('cache/'+str(i) if i!=116 else 'us/116h')
 urls=data.xpath('//a[@id="manualLink"]/@href')
 if not urls: print(i,'no source');return
 url=urls[0];p=f'us/{i}'
 print(i,url,flush=True)
 subprocess.run(['curl','-fsSL','--max-time','30','-o',p,'-w','%{http_code} %{url_effective}\n','-e','https://www.kawasaki.com/',url])
 time.sleep(.25)
with f.ThreadPoolExecutor(3) as ex:list(ex.map(task,[b for b in bikes if b['make']=='Kawasaki' and 'www.kawasaki.com' in b['url']]))
