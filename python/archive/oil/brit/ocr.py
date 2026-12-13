import subprocess,sys,os,concurrent.futures as f
from pathlib import Path
from PIL import Image
import fitz
def one(t):
 i,p=t; out=f'ocr-{i}-{p}'
 if Path(out+'.txt').exists():return
 with fitz.open(f'../../tyres/cache/{i}', filetype='pdf') as d:
  im=d[p-1].get_pixmap(dpi=155)
  im.save(out+'.png')
 subprocess.run(['tesseract',out+'.png',out],env={**os.environ,'OMP_THREAD_LIMIT':'1'},capture_output=True)
with f.ThreadPoolExecutor(2) as pool:
 ls=[]
 for p in sys.argv[1:]:
  i,p=p.split(':')
  for n in p.split(','):
   if '-' in n:
    a,b=n.split('-');ls.extend((i,p) for p in range(int(a),int(b)+1))
   else:ls.append((i,int(n)))
 list(pool.map(one,ls))
