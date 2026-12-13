from get import *
from lxml import html
from urllib.parse import urljoin
seen=set()
def task(b):
 i=b['id']
 data=html.parse('cache/'+str(i))
 urls=data.xpath('//iframe[@id="documentViewContent"]/@src|//a[contains(@href,".pdf")]/@href')
 if not urls: print(i,'no source');return
 url=urljoin(b['url'],urls[0]);p=f'us/{i}'
 if url in seen:return
 seen.add(url)
 print(i,url,flush=True)
 download(url,p)
 if Path(p).exists():
  with open(p,'rb') as f:isp=b'%PDF' in f.read(300)
  if isp: subprocess.run(['pdftotext','-layout',p,p+'.txt'])
  else: Path(p+'.txt').write_text(html.parse(p).getroot().text_content())
with f.ThreadPoolExecutor(4) as ex:list(ex.map(task,[b for b in bikes if b['make']=='Harley-Davidson' or b['id'] in (53,371)]))
