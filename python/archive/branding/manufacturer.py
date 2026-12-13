from collect import *
from urllib.parse import urljoin
urls={'Triumph':'https://www.triumphmotorcycles.co.uk/','Lexmoto':'https://www.lexmoto.com/','Keeway':'https://www.keeway.com/gb-en','AJS':'https://www.ajsmotorcycles.co.uk/','Kawasaki':'https://www.kawasaki.co.uk/','Sur-Ron':'https://www.sur-ron.com/','Royal Alloy':'https://www.royalalloy.co.uk/','Mutt':'https://muttmotorcycles.com/','KTM':'https://www.ktm.com/en-gb.html','Zontes':'https://zontes.co.uk/','Vmoto':'https://vmoto.com/'}
def page(m):
 u=urls[m]
 d=get(u,m+'.site.html')
 if not d:return 
 l=list(dict.fromkeys([urljoin(u,x) for x in re.findall(r'(?:src|href)="([^"]+)"',d.decode(errors='replace')) if re.search('logo|[iI]con|masthead',x,re.I)]))
 print(m,*l[:10],sep='\n  ',flush=True)
with ThreadPoolExecutor(max_workers=4) as pool:
 list(pool.map(page,urls))
