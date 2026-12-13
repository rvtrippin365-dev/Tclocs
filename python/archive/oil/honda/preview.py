from h import *
for i,b in bikes.items():
 p=ty/'index'/f'{i}.txt'
 if not p.exists():continue
 rows=p.read_text().splitlines()
 print(i,len(rows),b['model'])
 for line in rows:
  if re.search(r'\b(SAE|JASO|API)\b|\d0\s*[wW]\s*-?\s*\d0|Oil Recommendation|oil selection|oil viscosity',line,re.I):print(' ',line[:370])
