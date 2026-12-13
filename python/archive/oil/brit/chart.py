from lib import *
import fitz
from PIL import Image,ImageDraw
ls=[(4,143),(26,143),(45,104),(50,128),(98,102),(114,140),(119,178),(127,82),(212,118),(236,158),(252,95),(289,123)]
montage=Image.new('RGB',(1100,210*6),'#eee')
d=ImageDraw.Draw(montage)
for j,(i,p) in enumerate(ls):
 with fitz.open(cache/str(i),filetype='pdf') as doc:
  pg=doc[p-1]
  res=pg.search_for('Oil Viscosity Temperature Range')
  if not res:res=pg.search_for('Ambient Temperature')
  if not res: print('none',i,p); continue
  print(i,p,res[0])
  r=res[0]
  left=max(0,(r.x0+r.x1)/2-105)
  area=fitz.Rect(left,r.y0-85,left+210,r.y0+12)
  pm=pg.get_pixmap(matrix=fitz.Matrix(2,2),clip=area)
  img=Image.frombytes('RGB',(pm.width,pm.height),pm.samples)
  montage.paste(img,(j%2*550+35,j//2*210))
  d.text((j%2*550,j//2*210+35),str(i),fill='black')
montage.save('chart.png')
