from additions import *
from PIL import ImageOps, ImageDraw
names=['Honda','BMW','Yamaha','Triumph','Suzuki','Piaggio','Kawasaki','Peugeot','Harley-Davidson','Ducati','KTM','Aprilia','Royal Enfield','Gilera','SYM','Baotian','Beta','Benelli','Kymco','Derbi','Indian','Lifan','Husqvarna','Sur-Ron','AJS','Keeway','Lexmoto','Royal Alloy','Mutt','Vmoto','Zontes','Taiwan Golden Bee','ZNEN','LML','Longjia','Hyosung']
use={'Hyosung':'Hyosung2','Royal Enfield':'RE','Taiwan Golden Bee':'TGB2','Triumph':'tri','Piaggio':'piaggio-1','Kawasaki':'Kawasaki2','KTM':'KTM2','Sur-Ron':'Sur-Ron2'}
crops={'Honda':(0,0,600,405),'Yamaha':(0,0,126,123),'Triumph':(810,0,1000,209),'Suzuki':(0,0,600,280),'Piaggio':(37,212,188,393),'Kawasaki':(0,0,107,107),'Baotian':(6,3,60,39),'Kymco':(0,0,182,100),'Lifan':(0,0,122,39),'Husqvarna':(0,0,834,440),'Beta':(0,0,600,353)}
src={}
for k in names:
 t=use.get(k,k)
 if not Path(t+'.clean.png').exists():continue
 im=Image.open(t+'.clean.png').convert('RGBA')
 if k in crops: im=im.crop(crops[k])
 if k=='Piaggio':
  for p in [(0,0),(im.width-1,0),(0,im.height-1),(im.width-1,im.height-1)]:ImageDraw.floodfill(im,p,(255,255,255,0),thresh=90)
 if k=='Benelli':
  mask=Image.new('L',im.size,0);ImageDraw.Draw(mask).ellipse([163,7,433,278],fill=255);im.putalpha(mask)
 im=im.crop(im.getbbox())
 im.thumbnail((114,114),Image.Resampling.LANCZOS)
 dest='../logos/'+k+'.png'
 im.save(dest,optimize=True)
 src[k]=sources[t if k!='Triumph' else 'Triumph3']
Path('../logos-sources.json').write_text(json.dumps(src,indent=2))
def contact(mag):
 C=6
 width=110
 height=38*mag+38
 img=Image.new('RGB',(C*width,((len(src)+C-1)//C)*height),'#ffffff')
 draw=ImageDraw.Draw(img)
 for i,k in enumerate(src):
  y=i//C*height;x=i%C*width
  ic=Image.open('../logos/'+k+'.png').convert('RGBA');ic.thumbnail((38*mag,38*mag),Image.Resampling.LANCZOS)
  img.paste(ic,(x+(width-ic.width)//2,y+(38*mag-ic.height)//2+10),ic)
  draw.text((x+width//2,y+38*mag+16),k,fill='black',anchor='mt')
 return img
contact(1).save('../logos-preview.png')
contact(2).save('double.png')
