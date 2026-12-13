from lib import *
from lxml import etree
from concurrent.futures import ThreadPoolExecutor
import time,shutil
def download(url,p):
 p=Path(p)
 if not p.exists():
  r=subprocess.run(['curl','-fsSL','--max-time','35','--connect-timeout','8','--retry','1','--retry-delay','1','-o',str(p)+'.part','-w','%{http_code} %{url_effective}',url],capture_output=True)
  Path(str(p)+'.info').write_bytes(r.stdout+b'\n'+r.stderr)
  if r.returncode==0:os.rename(str(p)+'.part',p)
  else: print('fail',p,r.stderr[:180],flush=True)
  time.sleep(.25)
 return p
def hd(i):
 a=html.parse(str(us/str(i))).xpath('//a[@href][contains(.,"Engine Lubrication")]')
 url=urljoin('https://serviceinfo.harley-davidson.com/',a[0].get('href'))
 p=download(url,f'h{i}.html')
 if not p.exists():return
 doc=html.parse(str(p))
 for el in doc.xpath('//script|//style'):el.getparent().remove(el)
 for el in doc.xpath('//td|//th'):el.tail=' || '
 for el in doc.xpath('//tr|//p|//h3|//li'):el.tail='\n'
 txt='\n'.join(' '.join(l.split()) for l in doc.getroot().text_content().splitlines() if l.strip())
 Path(f'h{i}.txt').write_text(txt)
 print('Harley',i,len(txt),flush=True)
def kfile(i,n):
 alias={77:"ver24",62:"z104",342:"zg8"}.get(i,i)
 p=Path(f'k{i}-{n}.jpg')
 oldp=us/f'k{alias}-p{n}.jpg'
 if oldp.exists() and not p.exists():shutil.copy(oldp,p)
 if not p.exists():
  base=(us/f'k{alias}h.info').read_text().split()[1]
  if (us/f'k{alias}h').stat().st_size<3000:part=f'files/page/{n}.jpg'
  else:
   key=etree.parse(str(us/f'k{alias}book')).find('.//data').text.split(',')[n-1]
   part=f'page{key}/x1.jpg'
  download(urljoin(base,part),p)
 return p
def ocr(p):
 t=p.with_suffix('.txt')
 if p.exists() and not t.exists():
  subprocess.run(['tesseract',str(p),str(p.with_suffix(''))],capture_output=True,env={**os.environ,'OMP_THREAD_LIMIT':'1'})
 if t.exists():return t.read_text()
 return ''
def ka(a):
 i,n=a
 p=kfile(i,n)
 txt=ocr(p)
 print(i,n,len(txt),';'.join(s for s in txt.splitlines() if re.search('SAE|JASO|viscosity',s,re.I))[:150],flush=True)
def batch(tasks):
 with ThreadPoolExecutor(3) as ex:list(ex.map(ka,tasks))
starts={32:139,56:125,120:117,126:162,132:162,159:132,160:172,170:132,259:84,368:109}
if __name__=='__main__':
 if sys.argv[1]=='start':batch([(i,starts[i]+j) for j in [3,2,4] for i in starts])
 elif sys.argv[1]=='hd':
  for i in [19,59,115,117,124,191]:hd(i)
 else:batch([tuple(map(int,k.split('-')))for k in sys.argv[1:]])
