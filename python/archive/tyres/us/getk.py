from get import *
from urllib.parse import urljoin
urls=json.loads(Path('us/urls.json').read_text())
for i in urls:urls[i]=Path(f'us/k{i}h.info').read_text().split()[1]
def getk(a):
 i,part,ext=a;p=f'us/k{i}{ext}'
 url=urljoin(urls[i],part)
 download(url,p)
 if Path(p).exists(): print(i,ext,Path(p).stat().st_size,flush=True)
 time.sleep(.22)
def batch(tasks):
 with f.ThreadPoolExecutor(4) as ex:list(ex.map(getk,tasks))
old=[i for i in urls if Path(f'us/k{i}h').stat().st_size<3000]
new=[i for i in urls if i not in old]
if __name__=='__main__':
 batch([(i,'menu.xml','menu') for i in new]+[(i,'files/search/book_config.js','book') for i in old]+[('32','lwConfig.json','config'),('32','lwlibra.json','libra'),('46','javascript/config.js','config')])
