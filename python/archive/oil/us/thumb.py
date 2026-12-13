from PIL import Image,ImageDraw
from lib import *
def sheet(files,name,w=350,h=150,cols=3):
 imgs=[]
 for k,path in files:
  im=Image.open(path); im.thumbnail((w,h));imgs.append((k,im))
 out=Image.new('RGB',(cols*w,(h+18)*((len(imgs)+cols-1)//cols)),'white')
 draw=ImageDraw.Draw(out)
 for j,(k,im) in enumerate(imgs):
  x=(j%cols)*w;y=j//cols*(h+18)
  draw.text((x,y),k,fill='#a30100');out.paste(im,(x,y+18))
 out.save(name+'.jpg',quality=93)
def oilrow(files,name,w=510,h=104):
 snaps=[]
 for path in files:
  im=Image.open(path);im.thumbnail((900,670))
  txt=Path(str(path).replace('.jpg','.txt')).read_text()
  k=Path(path).name
  tsv=subprocess.run(['tesseract',str(path),'stdout','tsv'],capture_output=True,env={**os.environ,'OMP_THREAD_LIMIT':'1'}).stdout.decode().splitlines()
  fields=[s.split('\t') for s in tsv[1:]]
  matches=[(int(f[6]),int(f[7])) for f in fields if re.match('JASO|^API|SAE$',f[11],re.I)]
  print(k,matches,flush=True)
  if not matches:continue
  x,y=matches[0];orig=Image.open(path)
  x=max(0,min(x-305,orig.width-w));y=max(0,y-22);crop=orig.crop((x,y,x+w,y+h))
  out='crop'+k;crop.save(out,quality=97);snaps.append((k,out))
 if snaps:sheet(snaps,name,w,h,2)
if __name__=='__main__':
 files=[Path(k) for k in sys.argv[2:]]
 oilrow(files,sys.argv[1],575,152)
