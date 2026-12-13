from get import *
from lxml import html
urls={'roy':'https://www.royalalloy.com/','roy2':'https://royalalloy.co.uk/','roy3':'https://www.royalalloy.com.au/','mutt':'https://muttmotorcycles.com/','mutt2':'https://muttmotorcycles.com/pages/owners-manual','hnu':'https://www.hn125-8.com/','ajs':'https://www.ajsmotorcycles.co.uk/','ajs2':'https://www.ajs-shop.co.uk/','tgb':'https://www.tgb.com.tw/','sukida':'https://www.manualslib.com/brand/sukida/','jlin':'https://www.manualslib.com/brand/jinlun/','tgbm':'https://www.manualslib.com/brand/tgb/scooter.html','royal':'https://www.manualslib.com/brand/royal-alloy/','mnt':'https://www.manualslib.com/brand/mutt/','rta':'https://www.royalalloy.com/owners-manuals','rta2':'https://www.royalalloy.co.uk/owners-manuals','pulse':'https://www.manualslib.com/brand/pulse/motorcycle.html','sky':'https://www.manualslib.com/brand/skyjet/','sener':'https://www.manualslib.com/brand/ajs/motorcycle.html','lonc':'https://www.manualslib.com/brand/huoniao/','znen':'https://www.manualslib.com/brand/znen/'}
def task(k):
 p=Path('alt/'+k)
 download(urls[k],p)
 if not p.exists():return
 d=html.fromstring(p.read_bytes())
 print(k, d.xpath('string(//title)')[:65], flush=True)
 for a in d.xpath('//a[@href]'):
  s=a.get('href'); n=' '.join(a.text_content().split())
  if 'manualslib' in urls[k]:
   if not re.search('202|Mongrel|Gt-125|Adrenaline|125-11|125-8|125-23|bt49|sk-?125|sk-?50|modena|DD-?125',s,re.I):continue
  elif not re.search('manual|owner|download|handbook|resources|technical|support|faq',n+' '+s,re.I):continue
  print(k,s[:135],n[:45])
if __name__=='__main__':
 with f.ThreadPoolExecutor(4) as ex:list(ex.map(task,urls))
