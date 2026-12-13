from fetch import *
def year(y,m):
 p=download(f'https://www.kawasaki.com/en-us/owner-center/service-manuals/{y}/{m}',f'source{m}.html')
 if not p.exists():return
 doc=html.parse(str(p))
 print(m,doc.xpath('//h4/text()')[-9:])
 urls=doc.xpath('//a[@id="manualLink"]/@href')
 if not urls:return
 url=urls[0]
 print(url,flush=True)
 p=download(url,f'manual{m}.html')
 if not p.exists():return
 data=html.parse(str(p)).xpath('//*[@data-page]/@data-page')
 if not data:return
 sub=json.loads(data[0]).get('props',{}).get('url')
 print(sub)
 if sub:download(urljoin(url,sub),f'base{m}.html')
for y,m in [(2002,'ZX600J3'),(2000,'ZX600J1')]:
 year(y,m)
