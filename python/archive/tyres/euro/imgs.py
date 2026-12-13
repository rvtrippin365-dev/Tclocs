from common import *
import subprocess
for k in ['305-253','305-220','2-172','187b-324']:
 p=Path('../pages/'+k)
 if not p.exists():p=Path(k)
 if not p.exists():continue
 d=html.fromstring(p.read_text())
 u=d.xpath('//link[@as="image" and @rel="preload"]/@href')[0]
 print(k,u)
 if u.endswith('.jpg') or (k.endswith('253') and u.endswith('.png')):
  subprocess.run(['curl','-fsSL','--max-time','15',u,'-o',k+u[-4:]])
