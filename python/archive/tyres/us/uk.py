from get import *
from lxml import html
from urllib.parse import urljoin
root='https://www.bike-parts-kawasaki.co.uk'
def bike(id,link):
 p='us/uk'+str(id)
 download(urljoin(root,link),p)
 if not Path(p).exists():return print(id,'not found')
 d=html.parse(p)
 a=d.xpath('//a[contains(@href,"/MANUAL/")]/@href')
 print(id,'MANUAL',a[:1],flush=True)
 if not a:return
 p+='m'
 download(urljoin(root,a[0]),p)
 if not Path(p).exists():return
 d=html.parse(p)
 for el in d.xpath('//script|//style'):el.getparent().remove(el)
 text=' '.join(d.getroot().text_content().split())
 print(id, re.findall(r'.{0,8}OWNER.{0,85}',text)[:12],flush=True)
if __name__=='__main__':
 with f.ThreadPoolExecutor(2) as ex:list(ex.map(lambda a:bike(*a),[(342,'/kawasaki-motorcycle/1400-MOTOS/2008/1400GTR/ZG1400A8F/12730'),(62,'/kawasaki-motorcycle/1000-MOTOS/2004/Z1000/ZR1000-A2/12940')]))
