from collect import *
from urllib.parse import urljoin
urls={'Taiwan Golden Bee':'https://www.tgb.com.tw/','Hyosung':'https://hyosungmotors.co.uk/','LML':'https://www.lmlemotion.com/','Qingqi':'https://www.qingqi.com.cn/','ZNEN':'https://www.znen.com/','Skyjet':'https://www.skyjet.co.uk/','Royal Enfield':'https://www.royalenfield.com/uk/en/home/','Longjia':'https://www.longjia.com.cn/','Lifan':'https://www.lifanmotos.net/','Hyosung2':'https://www.hyosungmotors.com/','Vmoto2':'https://www.vmotosoco.com/','Huoniao':'https://www.huoniao-owners.co.uk/'}
def page(m):
 u=urls[m]
 d=get(u,m+'.site.html')
 if not d:return 
 l=list(dict.fromkeys([urljoin(u,x) for x in re.findall(r'(?:src|href)="([^"]+)"',d.decode(errors='replace')) if re.search('logo|[iI]con|masthead',x,re.I)]))
 print(m,*l[:10],sep='\n  ',flush=True)
with ThreadPoolExecutor(max_workers=4) as pool:
 list(pool.map(page,urls))
