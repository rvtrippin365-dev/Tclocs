from collect import *
from time import sleep
import io
from PIL import Image, ImageDraw
prefix='https://upload.wikimedia.org/wikipedia/'
world='https://cdn.worldvectorlogo.com/logos/'
sources={ k:prefix+v for k,v in {
'Honda':'commons/7/7b/Honda_Logo.svg',
'BMW':'commons/4/44/BMW.svg',
'Yamaha':'commons/1/1b/Yamaha_Motor_2025.svg',
'Triumph':'commons/6/60/Logo_Triumph.svg',
'Suzuki':'commons/e/ee/Suzuki_logo_2025_%28vertical%29.svg',
'Suzuki2':'commons/1/12/Suzuki_logo_2.svg',
'Piaggio':'commons/9/98/Piaggio_Group_logo.svg',
'Kawasaki':'commons/e/e1/Kawasaki_Motors_logo.svg',
'Kawasaki2':'commons/d/da/Kawasaki-logo.svg',
'Peugeot':'en/9/9d/Peugeot_2021_Logo.svg',
'Harley-Davidson':'commons/b/bb/Harley_Davidson_orange_logo.svg',
'Harley2':'commons/d/de/Harley-Davidson_logo.svg',
'Ducati':'commons/3/36/Ducati_red_logo.svg',
'KTM':'commons/a/a9/KTM-Logo.svg',
'Aprilia':'commons/9/99/Aprilia-logo.svg',
'Royal Enfield':'commons/f/fd/Royal_Enfield_logo_new.svg',
'Gilera':'en/3/3b/Gilera_logo.svg',
'SYM':'commons/c/cf/SYM_logo_of_Sanyang_Motor_20180408.svg',
'Baotian':'en/d/dd/Baotian_logo.png'}.items()}
for name in 'honda-motorcycles honda-motorcycles-2 honda-wing honda-motorcycle triumph-motorcycles triumph-2 triumph-motorcycles-1 suzuki suzuki-2 piaggio piaggio-1 kawasaki-2 kawasaki husqvarna-motorcycles beta-motorcycles keeway benelli royal-enfield-1 lexmoto ktm-3'.split(): 
 sources[name]=world+name+'.svg'
def prepare(t):
 u=sources[t]; fn=t+('.svg' if '.svg' in u else '.png'); output=t+'.clean.png'
 if os.path.exists(output): return
 content=get(u,fn)
 if not content:print('missing', t,flush=True); return
 if fn.endswith('svg'):
  if b'<svg' not in content or b'<script' in content or b'<!ENTITY' in content:print('rejected', t,flush=True); return
  r=subprocess.run(['inkscape',fn,'--export-type=png','--export-width=600','--export-filename='+output],capture_output=True)
  if r.returncode: print(r.stderr[-300:]); return
 else:
  try:Image.open(fn).save(output)
  except:print("bad file",fn);return
 print(t,Image.open(output).size,flush=True)
def compose(names,out='all.png',C=5):
 files=[k for k in names if os.path.exists(k)]
 if not files:return
 img=Image.new('RGB',(C*165,((len(files)+C-1)//C)*118),'#ffffff'); draw=ImageDraw.Draw(img)
 for i,k in enumerate(files):
  y=i//C*118;x=i%C*165
  ic=Image.open(k).convert('RGBA');ic.thumbnail((152,88));img.paste(ic,(x+(165-ic.width)//2,y+(88-ic.height)//2),ic)
  draw.text((x+4,y+90),Path(k).stem.replace('.clean',''),fill='black')
 img.save(out)
def download():
 with ThreadPoolExecutor(max_workers=4) as pool:
  list(pool.map(prepare,sources))
 compose([k+'.clean.png' for k in sources])
if __name__=='__main__':download()
