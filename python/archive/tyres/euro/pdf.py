from common import *
for i in [14,66,185,239,379]:
 pages=Path(f'../cache/{i}.txt').read_text().split('\f')
 print(i,pages[0][:150],len(pages))
 for p,txt in enumerate(pages,1):
  found=[]
  for line in txt.splitlines():
   if re.search(r'\b(?:psi|[bk]pa|bar|tread|wear indicator|pressure.*(?:cold|road)|cold.*pressure|t[yi]re (?:inflation )?pressure)',line,re.I):found.append(line.strip())
  if found:print(p,' | '.join(found)[:600])
