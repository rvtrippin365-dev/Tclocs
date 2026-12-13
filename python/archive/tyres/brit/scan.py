from lib import *
uniq=[]
for i,b in bikes.items():
 if not (cache/f'{i}.txt').exists() or b['url'] in uniq or (sys.argv[1:] and i not in map(int,sys.argv[1:])):continue
 uniq.append(b['url'])
 print('\n***************',i,b['edition'])
 for p,txt in enumerate(pdf(i)):
  for ln in txt.splitlines():
   if re.search(r'(tread depth|tread wear|depth of tread|wear indicator|profundidade|pressão.*pneu|pneu.*pressão|\bpsi\b|\blbf/in|\bbar\b|\bPSI)',ln,re.I) and not re.search(r'(handle|brake|fuel|light).*?\bbar\b',ln,re.I):print(p+1,ln.strip()[:180])
