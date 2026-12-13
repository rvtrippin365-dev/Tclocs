from get import *
from lxml import html
from urllib.parse import urljoin
urls={}
for line in open('us/k.log'):
 if 'https' not in line or line.startswith('200 '):continue
 i,url=line.split()
 try:data=json.loads(html.parse(f'us/{i}').xpath('//*[@data-page]/@data-page')[0])['props']
 except:print(i,'no ebook',line);continue
 if data.get('url'):urls[i]=urljoin(url,data['url'])
 else:print(i,'no index',data.keys())
def getk(i,page='index.html',o='h'):
 p=f'us/k{i}{o}'
 url=urljoin(urls[i],page)
 download(url,p)
 if Path(p).exists():print(i,Path(p).stat().st_size,flush=True)
 time.sleep(.35)
if __name__=='__main__':
 Path('us/urls.json').write_text(json.dumps(urls))
 with f.ThreadPoolExecutor(3) as ex:list(ex.map(getk,urls))
