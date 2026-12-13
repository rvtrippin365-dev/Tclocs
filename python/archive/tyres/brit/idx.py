from lib import *
for i,b in bikes.items():
 if 'manualslib' not in b['url']:continue
 ls=Path(f'../index/{i}.txt').read_text().splitlines()
 print('\n***',i,b['model'],ls[-1][:10] if ls else "EMPTY")
 for ln in ls:
  m=re.search(r'\b(tir[eE]s?|tyres?|tread|inflation|ps[iI]|wear bars?|tyres?pressure)\b',ln,re.I)
  if m:print(ln[:4],ln[max(0,m.start()-30):m.start()+70])
