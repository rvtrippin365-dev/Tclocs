from basics import *
import urllib.parse,urllib.request,time
for j,(host,q) in enumerate([
('https://www.bing.com/search?q=','"SES125" honda dylan owners manual pdf'),
('https://html.duckduckgo.com/html/?q=','"Dylan" "SES125" pdf manual'),
('https://search.brave.com/search?q=','"honda" "SES125" manual PDF'),
('https://www.hondamotopub.com/om/HMEE/SES125/',''),
('https://www.honda.it/motorcycles/owners/owners-manuals.html',''),
('https://www.honda.co.uk/motorcycles/owners/owners-manuals.html',''),
('https://www.honda.es/motorcycles/owners/owners-manual.html','')
]):
 try:
  r=urllib.request.urlopen(host+urllib.parse.quote_plus(q),timeout=15)
  print(j,r.status,r.url,flush=True)
  data=r.read()
  Path(f'search{j}.html').write_bytes(data)
  h=html.fromstring(data)
  print(h.xpath('//title/text()')[:1],len(data),flush=True)
  for a in h.xpath('//a[@href]'):
   text=' '.join(a.text_content().split())+' '+a.get('href')
   if re.search(r'dylan|ses.?125|\.pdf|manual[es]*\b',text,re.I):print(text[:350],flush=True)
 except Exception as e: print(e,flush=True)
 time.sleep(.8)
