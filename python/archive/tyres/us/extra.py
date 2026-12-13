from get import *
from lxml import html
from urllib.parse import urljoin
tasks=[(63,'99986-1199'),(327,'99976-0199'),(358,'99976-0201')]
for i,part in tasks:
 url='https://pws.ktivs.net/dispeBook?file='+part+'&lang_code=EN'
 p=f'us/{i}';download(url,p)
 if Path(p).exists():
  m=html.parse(p).xpath('//*[@data-page]/@data-page')
  if m:
   data=json.loads(m[0])
   sub=data['props'].get('url')
   print(i,sub,flush=True)
   if sub:download(urljoin(url,sub),f'us/k{i}h')
  else:print(i,Path(p).read_text()[:120])
for i,url in [(77,'https://www.kawasaki.com/en-us/owner-center/service-manuals/2024/KLE650HRFNL'),(53,'https://www.2ri.de/Files/1/Kawasaki_Ninja_ZX-6R_2002.pdf')]:
 download(url,f'us/e{i}')
