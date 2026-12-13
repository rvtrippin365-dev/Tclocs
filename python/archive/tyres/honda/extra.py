import sys,os
from pathlib import Path
sys.path.insert(0,'..')
from initial import *
wanted = {1:165,6:138,16:83,21:185,22:111,23:149,28:158,30:119,31:52,36:186,41:[35,36,37],43:109,49:[26,27],54:148,70:134,72:141,90:184,93:[17,197],94:[49,50],103:231,105:41,109:49,112:[21,22],113:42,125:147,133:37,137:180,146:[116,117],149:111,154:180,157:118,161:[364,365],163:177,174:0,181:[50,51],184:139,192:0,204:57,207:132,223:52,226:42,234:129,240:158,253:153,254:186,263:0,265:171,271:131,277:136,283:149,288:[98,99],298:340,307:41,324:169,326:46,331:180,344:129,345:0,347:12,349:114,352:[53,54],357:[37,38],359:162,361:134,380:184}
jobs=[(i,n) for i,p in wanted.items() for n in (p if isinstance(p,list) else [p]) if n and (i,n) not in priority]
if __name__ == '__main__':
    print('own',len(jobs),jobs,flush=True)
    print('await',[(i,n,priority[i,n]) for i,p in wanted.items() for n in (p if isinstance(p,list) else [p]) if n and (i,n) in priority],flush=True)
    for i,n in jobs:
     if not Path(f'pages/{i}-{n}.info').exists():
      print(i,n,len(page(i,n)),flush=True)
      time.sleep(.8)
