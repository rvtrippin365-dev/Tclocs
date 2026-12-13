from lib import *
import subprocess,os,time
def fetch(k):
 pg=Path(k+'.html')
 if not pg.exists():return
 out=Path(k+'.jpg')
 if not out.exists():
  urls=html.fromstring(pg.read_bytes()).xpath('//link[@rel="preload"][@as="image"]/@href')
  if not urls: print(k,'no image');return
  url=urls[0]
  for link in dict.fromkeys([url,url.replace('.com//','.com/')]):
   r=subprocess.run(['curl','--max-time','22','-fsSL',link,'-o',str(out)])
   if r.returncode==0:break
   time.sleep(.8)
  time.sleep(.85)
 if out.exists() and not Path(k+'.txt').stat().st_size:subprocess.run(['tesseract',str(out),k],capture_output=True,env={**os.environ,'OMP_THREAD_LIMIT':'1'})
if __name__=="__main__":
 for k in sys.argv[1:]:fetch(k)
