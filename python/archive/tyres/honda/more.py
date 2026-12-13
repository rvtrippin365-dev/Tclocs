import sys,time
from pathlib import Path
sys.path.insert(0,'..')
from mlpages import *
for item in sys.argv[1:]:
 i,n=item.split('-')
 if Path(f'pages/{i}-{n}.info').exists():continue
 print(i,n,len(page(i,n)),flush=True)
 time.sleep(.75)
