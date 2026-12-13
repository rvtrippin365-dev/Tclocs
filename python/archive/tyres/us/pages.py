from getk import *
from lxml import etree
from PIL import Image,ImageDraw
starts={}
def schedule(i,n):
 i=str(i)
 if i in old: suffix=f'files/page/{n}.jpg'
 else:
  key=etree.parse(f'us/k{i}book').find('.//data').text.split(',')[n-1]
  suffix=f'page{key}/x1.jpg'
 return (i,suffix,f'-p{n}.jpg')
for i in new:
 m=re.search('name="Wheels *" pagenum="(\\d+)"',Path(f'us/k{i}menu').read_text())
 if m:starts[i]=int(m[1])
def rows(items,out,w=340,h=245,cols=3):
 result=Image.new('RGB',(w*cols, (h+20)*((len(items)+cols-1)//cols)),'#e7ead2')
 for k,(i,n) in enumerate(items):
  x=k%cols*w;y=k//cols*(h+20)
  try:img=Image.open(f'us/k{i}-p{n}.jpg')
  except:continue
  img.thumbnail((w,h));result.paste(img,(x,y+20))
  ImageDraw.Draw(result).text((x,y),f'{i} page {n}',fill='red')
 result.save('us/'+out+'.jpg',quality=91)
if __name__=='__main__':
 print(starts)
 batch([schedule(i,n) for i in old+list(set(new)-set(starts)) for n in (10,11,12)])
 rows([(i,n) for i in old+list(set(new)-set(starts)) for n in (10,11,12)],'toc',250,175)
 batch([schedule(i,n) for i in starts for n in range(starts[i],starts[i]+3)])
 rows([(i,n) for i in starts for n in range(starts[i],starts[i]+3)],'new1',230,160)
