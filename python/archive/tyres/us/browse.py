from get import *
from lxml import html
from urllib.parse import urljoin
def book(i,part):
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
 else:print(i,'not available',Path(p+'.info').read_text())
if __name__=='__main__':
 for i,part in zip(['gtr1','gtr2','gtr3'],['99976-1475','99986-1354','99986-1488']):book(i,part)
