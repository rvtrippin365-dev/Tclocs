from pathlib import Path
from lxml import html
from urllib.parse import urlparse,parse_qs,quote_plus,urljoin
import urllib.request,re,time,sys,base64,subprocess
def get(file,u):
 print(file,u,flush=True)
 p=Path(file)
 if not p.exists():
  try:
   res=urllib.request.urlopen(u,timeout=12);p.write_bytes(res.read());Path(file+'.url').write_text(res.url)
   time.sleep(.6)
  except Exception as e: print(e,flush=True);return None
 if b'%PDF' in p.read_bytes()[:100]:
  subprocess.run(['pdftotext','-layout',file,file+'.txt'])
  print('pdf',flush=True); return
 doc=html.fromstring(p.read_bytes())
 print('title: ',str(doc.xpath('//title/text()'))[:130],flush=True)
 return doc
def search(name,q,hosts=['https://www.bing.com/search?q=','https://search.yahoo.com/search?p=','https://www.google.co.uk/search?q=','https://www.ecosia.org/search?q=']):
 for j,h in enumerate(hosts):
  term=quote_plus(q);doc=get(name+str(j)+'.html',h+term)
  if doc is None:continue
  links=doc.xpath('//h2/a|//h3/a|//a[h3]|//a[h2]') or doc.xpath('//a')
  for a in links[:15]:
   title=' '.join(a.text_content().split())[:100]
   url=a.get('href','')
   if 'bing.com/ck/a?' in url:
    t=parse_qs(urlparse(url).query).get('u',[''])[0]
    try:url=base64.urlsafe_b64decode(t[2:]+'===').decode()
    except:pass
   print(title,url[:170],flush=True)
if __name__=='__main__':
 search('vmoto','Vmoto type CPA CPx "CPA" scooter')
 search('baot','"BT49QT-9D" Baotian user manual')
 search('dylan','Honda SES125 Dylan libretto uso manutenzione pdf')
