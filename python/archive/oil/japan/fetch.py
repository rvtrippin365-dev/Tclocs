from common import *
import subprocess,os,time,sys,concurrent.futures as f
from lxml import html
def txt(s):return re.sub(r'\s+',' ',s.strip())
def lay(d):
 cells=[]
 for el in d.xpath('//div[@class="pdf"]//div[@style]'):
  x=re.search(r'left:(\d+)',el.get('style'));y=re.search(r'top:(\d+)',el.get('style'))
  if x and y:cells.append((int(y[1]),int(x[1]),txt(el.text_content())))
 lines=[];top=-10
 for y,x,t in sorted(cells):
  if y-top>6:lines.append([]);top=y
  lines[-1].append((x,t))
 return '\n'.join(' | '.join(t for x,t in sorted(line)) for line in lines)
urls={i:b['url'].split('?')[0] for i,b in bikes.items()}
urls[80]=(tyres/'yamaha/alt80.info').read_text().strip().split(' ')[1]
urls[1195]=t[195]['url'].split('?')[0]
urls[1367]="https://www.manualslib.com/manual/612303/Yamaha-Midnight-Star-Xvs950a.html"
def download(p,u):
 for url in dict.fromkeys([u,u.replace('.com//','.com/')]):
  try:
   r=subprocess.run(["curl","--retry","2","--retry-delay","2","--max-time","20","-sSfL",url],capture_output=True)
   time.sleep(.4)
   if not r.returncode and len(r.stdout)>1500:
    p.write_bytes(r.stdout);return True
   print('failed',p,r.stderr,flush=True)
  except Exception as e: print(e,flush=True)
 return False
def get(k):
 i,n=map(int,k.split('-'))
 main=url=urls[i]+'?page='+str(n)
 p=Path(k)
 if not p.exists():
  for loc in [Path('../pages')/k,tyres/'pages'/k]:
   if loc.exists() and i!=80:
    p=loc
    break
 if not p.exists() and not download(p,main):return
 d=html.fromstring(p.read_bytes().decode('utf-8','replace'))
 s=lay(d)
 if len(s)>140:Path(k+'.txt').write_text(s)
 if len(s)<140 or 'image' in sys.argv:
  jp=Path(k+'.jpg')
  urls2=d.xpath('//link[@rel="preload"][@as="image"]/@href')
  if jp.exists() or (urls2 and download(jp,urls2[0])):
   if len(s)<140 and not Path(k+'.txt').exists():subprocess.run(['tesseract',str(jp),k],capture_output=True,env={**os.environ,'OMP_THREAD_LIMIT':'1'})
 print(k,len(s),d.find('.//title').text[:60],flush=True)
if __name__=='__main__':
 with f.ThreadPoolExecutor(2) as ex:list(ex.map(get,[k for k in sys.argv[1:] if '-' in k]))
