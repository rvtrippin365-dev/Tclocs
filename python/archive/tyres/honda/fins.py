from basics import *
import subprocess,urllib.parse as url, time
for n,file,pt in [(203,'650','/6963/'),(311,'125','/6599/')]:
 path=next(v for v in html.fromstring(Path(file+'.html').read_text()).xpath('//a/@href') if pt in v)
 dest='https://www.hondabikes.fi'+url.quote(path)
 Path(f'{n}.url').write_text(dest)
 p=f'{n}.pdf'
 if not Path(p).exists():
  subprocess.run(['curl','-fsSL','--max-time','40','--retry','1','-o',p,'-w','%{http_code} %{url_effective}\n',dest])
  time.sleep(.75)
 if Path(p).exists():
  subprocess.run(['pdftotext','-layout',p,p+'.txt'])
  print(n,len(Path(p+'.txt').read_text()))
