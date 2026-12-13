from alternates import *
from PIL import Image
def image(i,n):
 p=Path(f'pages/{i}-{n}')
 if not p.exists():return
 d=html.fromstring(p.read_text())
 links=d.xpath('//link[@as="image"]/@href')
 if not links:return
 dst='alt/'+p.name+'.jpg'
 download(links[0],dst)
 if Path(dst).exists():
  subprocess.run(['tesseract',dst,'alt/'+p.name],capture_output=True)
def ml():
 for i,u in [(246,'1377270/Lexmoto-Lj50qt-5l'),(2461,'3847360/Lexmoto-Echo-50-E4')]:
  aurls[i]='https://www.manualslib.com/manual/'+u+'.html'
  mlbikes[10000+i]={'url':aurls[i]}
  go(i)
for k in [12192]:
 for n in [36,37]:
  page(k,n);image(k,n)
ml()
