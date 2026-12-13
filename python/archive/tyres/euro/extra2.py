from alt import *
for n in [30,64]:
 d=html.fromstring(Path(f'55b-{n}').read_text())
 u=d.xpath('//link[@as="image" and @rel="preload"]/@href')[0]
 subprocess.run(['curl','-fsSL','--max-time','15',u,'-o',f'55b-{n}.jpg'])
for n in [54,55]:load('202b',n)
if not Path('187b-301.txt').exists():load('187b',301)
from jobs import collect
collect({140:[102],321:[122],55:[64,30],134:[113,114]})
