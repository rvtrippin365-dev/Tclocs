import sys,time,re,subprocess,json
from pathlib import Path
from lxml import html
from urllib.parse import urljoin
def fetch(k,url):
 p=Path(k)
 if not p.exists():
  r=subprocess.run(['curl','-sSL','--max-time','23','-w','%{http_code} %{url_effective}','-o',str(p),url],capture_output=True,text=True)
  Path(k+'.url').write_text(r.stdout)
  print(k,r.stdout,flush=True)
  time.sleep(.95)
 else: print(k,Path(k+'.url').read_text())
 if not p.exists() or p.stat().st_size<100:return
 if p.read_bytes()[:4]==b'%PDF': return
 d=html.fromstring(p.read_bytes())
 print(d.xpath('string(//title)'),flush=True)
 found=[]
 for a in d.xpath('//a[@href]'):
  t=' '.join(a.text_content().strip().split())[:80]; u=a.get('href')
  if re.search(r'handbook|manual|owner|pdf|technical|faq[ s]|document|download|titan|lxr|arrow|xtr|diablo|michigan|gladiator|assault|zsb|adrenaline|aura|lxs|milano|vixen',t+' '+u,re.I):
   if u not in found:
    found.append(u);print(t,u[:160],flush=True)
if __name__=='__main__':
 for a in sys.argv[1:]:fetch(*a.split(':',1))
