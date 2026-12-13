from lib import *
import subprocess,time,os
from urllib.parse import urljoin
urls=dict(rv='https://www.manualslib.com/manual/1789801/Suzuki-Rv125k3.html',gzm='https://www.manualslib.com/products/Suzuki-Gz125-3814942.html',gzb='https://www.manualslib.com/brand/suzuki/motorcycle.html',rve='https://www.manualslib.com/manual/4078845/Suzuki-Rv125.html')
def fetch(url,out):
 if not Path(out).exists():
  subprocess.run(['curl','-fsSL','--max-time','30',url,'-o',out])
  time.sleep(1.05)
 if not Path(out).exists():return
 d=html.fromstring(Path(out).read_bytes())
 print(out,d.xpath('string(//title)'),flush=True)
 for a in d.xpath('//a[@href]'):
  val=' '.join(a.text_content().split())
  if re.search(r'(t[yi]res?\b|tread|GZ[ -]?125|Marauder)',val,re.I) and len(val)<100:print(val,a.get('href'),flush=True)
if __name__=='__main__':
 for name in sys.argv[1:]:
  fetch(urls[name],name+'.html')
