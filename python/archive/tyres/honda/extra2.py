from pathlib import Path
from extra import *
more=[(i,n) for i,p in wanted.items() for n in (p if isinstance(p,list) else [p]) if n and (i,n) in priority]
more+=[(174,265),(174,266),(174,267),(174,13),(192,4),(263,100),(345,5),(345,45),(347,11),(93,198),(49,96),(49,97),(357,36),(288,15),(146,118),(125,148),(22,66),(30,53),(72,78),(234,59),(265,108),(271,61),(277,58),(344,63),(28,159)]
for i,n in more:
 if not Path(f'pages/{i}-{n}.info').exists():
  print(i,n,len(page(i,n)),flush=True)
  time.sleep(.6)
