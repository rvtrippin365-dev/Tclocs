from lex import *
from urllib.parse import quote_plus
import base64
for group in sys.argv[1:]:
 k,q=group.split(':',1)
 p=Path(k)
 url=dict(b='https://www.bing.com/search?mkt=en-GB&setlang=en-GB&q=',y='https://search.yahoo.com/search?p=',v='https://search.brave.com/search?q=',d='https://www.ecosia.org/search?q=',r='https://www.bing.com/search?format=rss&q=',m='https://www.google.co.uk/search?q=')[k[0]]+quote_plus(q)
 if not p.exists():
  r=subprocess.run(['curl','-sSL','--max-time','15','-w','%{http_code} %{url_effective}','-o',k,url],capture_output=True,text=True)
  Path(k+'.url').write_text(r.stdout)
  print(k,r.stdout,flush=True)
  time.sleep(1.15)
 if not p.exists() or p.stat().st_size<100:continue
 d=html.fromstring(p.read_bytes())
 print(d.xpath('string(//title)'),flush=True)
 for a in (d.xpath('//h2/a|//h3/a|//a[contains(@class,"result-title")]|//a[h3]|//a[contains(@class,"title")]') or d.xpath('//a'))[:30]:
  u=a.get('href','')
  if 'bing.com/ck/' in u:
   try:u=base64.urlsafe_b64decode(u.split('&u=a1')[1].split('&')[0]+'==').decode()
   except: continue
  if 'bing.com' in u:continue
  t=' '.join(a.text_content().split())
  if re.search(r'lexmoto|manual|motorcycles|adrenaline|lxr|XTR|ZSB|Sinnis|Xian|pdf|125|scooter|arrow|diablo',t+' '+u,re.I): print(t[:76],u[:170],flush=True)
