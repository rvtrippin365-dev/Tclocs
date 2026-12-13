import sys,os,shutil
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'tyres'))
from mlpages import *
folder=root/'pages'
folder.mkdir(exist_ok=True)
jobs={}
for i,b in mlbikes.items():
 ip=Path(f'index/{i}.txt')
 if not ip.exists():continue
 pages=ip.read_text().splitlines()
 ranked=[]
 for l in pages:
  if not l:continue
  n=int(l.split()[0])
  s=l.lower()
  points=0
  if re.search(r'jaso|sae\s*[012]?\d\s*w|viscosity|(?:\d+[wW][\-/]\d+)|api\s+(service|class|s[gefjlkhnm])|motor oil|recommen\w+ oil|engine oil (grade|type)|oil recommendation|recommended lubricants|multi.?grade|oil specification|lubricants and fluids|oil quality',s):points+=15
  if 'engine oil' in s and re.search('specification|technical data|recommended|grade|lubricant|capacity|oil brand|brand|clutch|substances|type of oil|quantit',s):points+=8
  if 'engine oil' in s[:45] and not re.search('checking|engine oil level|oil pressure|oil change|switch|warning|inspection|filter|maintenance|index',s[:100]):points+=4
  if re.search('specifications|technical data|substances',s[:75]) and re.search('dimensions|engine oil|lubrication|lubricant|recommended|oil capacity|capacities|oil type|oil grade',s):points+=5
  if b['make']=='Yamaha' and re.search('dimensions|engine oil',s) and 'specification' in s:points+=10
  if points>0:ranked.append((points,n))
 for p,n in sorted(ranked,reverse=True)[:6]:jobs[i,n]=p
print(len(jobs),'for',len(set(i for i,n in jobs)),flush=True)
def run(job):
 i,n=job
 p=folder/f'{i}-{n}'
 t=p.with_suffix('.txt')
 if t.exists():return
 tp=Path('pages')/t.name
 if tp.exists() and tp.stat().st_size>10:
  shutil.copyfile(tp,t);return
 base=mlbikes[i]['url'].split('?')[0]
 try:
  download(base+'?page='+str(n),p)
  if p.exists():
   d=html.fromstring(p.read_bytes().decode('utf-8'))
   s=lay(d)
   if s:t.write_text(s)
   print(i,n,len(s),flush=True)
  else:print('error',i,n,flush=True)
 except Exception as e:print(i,n,e,flush=True)
 time.sleep(.26)
if __name__=='__main__':
 (root/'jobs.json').write_text(json.dumps({str(i):[n for j,n in jobs if j==i] for i in mlbikes},indent=1))
 with f.ThreadPoolExecutor(6)as ex:list(ex.map(run,sorted(jobs,key=jobs.get,reverse=True)))

