from q202 import *
for k,n in [('55b',31),('187b',366),('187b',365)]:
 load(k,n)
 if Path(f'{k}-{n}').exists():
  d=html.fromstring(Path(f'{k}-{n}').read_text())
  u=d.xpath('//link[@as="image" and @rel="preload"]/@href')[0]
  subprocess.run(['curl','-fsSL','--max-time','15',u,'-o',f'{k}-{n}.jpg'])
from jobs import collect
collect({305:[253],379:[]})
