import fitz
from PIL import Image, ImageDraw
from lib import *
file=fitz.open(us/'e53')
def render(n,width=1400,clip=False):
 p=file[n-1]; z=width/p.rect.width;rect=p.rect
 if clip:rect.y1=rect.y0+(rect.height*.097)
 pix=p.get_pixmap(matrix=fitz.Matrix(z,z),clip=rect)
 return Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
def contact():
 out=Image.new('RGB',(1380,((151-100)//3+1)*68),'white')
 for j,n in enumerate(range(100,152)):
  img=render(n,412,True);x=(j%3)*460;y=(j//3)*68
  out.paste(img,(x+34,y))
  ImageDraw.Draw(out).text((x,y+18),str(n),fill='red')
 out.save('service.jpg',quality=95)
if __name__=='__main__':contact()
