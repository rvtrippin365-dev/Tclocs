from read import *
import itertools
seen=set()
for i,b in bikes.items():
 for f in [Path(f'cache/{i}'),*Path('pages').glob(f'{i}-*')]:
  if f.suffix in ['.info','.txt','.part']:continue
  d=html.fromstring(f.read_text())
  for a in d.xpath('//a[contains(@href,"/manual/")]'):
   url=a.get('href').split('?')[0].split('#')[0]
   if url in seen:continue
   if re.search(r'(Vespa-(?:S-|946|Elettrica)|Piaggio-Vespa-(?:S-|946|Elettrica)|Qm125gy|Zt125|Kymco-Agility-City-125|Kymco-Agility-125|Zontes-.*G1|Vespa-Et2|Vespa-Px-125-T5|Benelli-Tornado-Tre-?900|Vespa-Gt-125|Vespa-Gts-Super-300)',url,re.I):
    print(i,url)
    seen.add(url)
