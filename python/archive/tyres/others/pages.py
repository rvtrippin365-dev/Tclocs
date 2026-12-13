from read import *
for i,b in bikes.items():
 f=Path(f'cache/{i}')
 if not f.exists():print(i,'none');continue
 d=html.fromstring(f.read_bytes().decode())
 m={int(a.get('data-page')):a.get('data-caption') for a in d.xpath('//a[@data-caption][@data-page]')}
 print(i, b['model'],len(m),' '.join(f"{n}:{t}" for n,t in m.items() if re.search(r't[yi]res?|tread|pneumatic|pressure|wheels?|tyr|data|specification|pneu|reifen|characteristics|wheels',t,re.I)))
