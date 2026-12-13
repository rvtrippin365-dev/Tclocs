import sys
sys.path.insert(0,'..')
from mlpages import *
for k in sys.argv[1:]:
 i,n=map(int,k.split('-'));p=Path(f'pages/{i}-{n}')
 if not p.exists():page(i,n)
 if not p.exists():continue
 if not Path(f'pages/{k}.txt').exists() or len(Path(f'pages/{k}.txt').read_text())<60:
  subprocess.run(['python3','image.py',k],cwd='brit')
 print(k,flush=True)
 time.sleep(.95)
