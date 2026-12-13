from get import *
from lxml import html
from urllib.parse import urljoin
pairs=[('a77','https://www.bike-parts-kawasaki.co.uk/kawasaki-motorcycle/650-MOTOS/2024/VERSYS-650'),('b342','https://www.bike-parts-kawasaki.co.uk/kawasaki-motorcycle/1400-MOTOS/2008/1400GTR'),('c62','https://www.bike-parts-kawasaki.co.uk/kawasaki-motorcycle/1000-MOTOS/2004/Z1000'),('d77','https://www.kawasaki.com/en-us/owner-center/service-manuals/2024/KLE650JRFAN'),('e77','https://www.kawasaki.com/en-us/owner-center/service-manuals/2024/KLE650JRFNN'),('f342','https://www.kawasaki.com/en-us/owner-center/service-manuals/2008/ZG1400B8F'),('g342','https://www.kawasaki.com/en-us/owner-center/service-manuals/2010/ZG1400CAF'),('h77','https://www.kawasaki.com/en-us/owner-center/service-manuals/2023/KLE650HPFAL'),('i77','https://www.kawasaki.com/en-us/owner-center/service-manuals/2025/KLE650HSFAL'),('j342','https://www.kawasaki.com/en-us/owner-center/service-manuals/2011/ZG1400CBF')]
def task(pair):
 i,url=pair;p=f'us/find{i}'
 download(url,p)
 if Path(p).exists():
  d=html.parse(p)
  print(i,d.xpath('//title/text()')[0][:72],[e.text_content().strip()for e in d.xpath('//h4[contains(.,"Manual")]')],d.xpath('//a[@id="manualLink"]/@href'),flush=True)
  for a in d.xpath('//a[contains(@href,"/MANUAL/") or contains(@href,"/BRAND/")]')[:3]: print(i,a.get('href'))
 else:print(i,Path(p+'.info').read_text()[:110])
 time.sleep(.35)
if __name__=='__main__':
 with f.ThreadPoolExecutor(3) as ex:list(ex.map(task,pairs))
