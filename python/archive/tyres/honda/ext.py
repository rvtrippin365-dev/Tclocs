import sys,time,subprocess
from pathlib import Path
from lxml import html
for arg in sys.argv[1:]:
 p,url=arg.split(',',1)
 if not Path(p).exists():
  subprocess.run(['curl','-sSL','--max-time','25','--connect-timeout','10','-o',p,'-w','%{http_code} %{url_effective}\n',url])
 if Path(p).exists():
  if b'%PDF' in Path(p).read_bytes()[:150]:subprocess.run(['pdftotext','-layout',p,p+'.txt'])
  else:
   doc=html.parse(p)
   print(doc.xpath('//title/text()')[:1])
   for l in doc.xpath('//a'):
    text=' '.join(l.text_content().split())+' '+str(l.get('href'))
    import re
    if re.search('SES.?125|Dylan|Deauville|NT.?650|NSR.?125|kasikir|käsikir|ohjekir|käyttöohje|manuales',text,re.I):print(text[:250])
 time.sleep(.7)
