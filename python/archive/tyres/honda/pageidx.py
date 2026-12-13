from basics import *
def pages(n):
 if not path(n).exists() or bikes[n]['source']!='ManualsLib':return {}
 doc=html.parse(str(path(n)))
 result={}
 for li in doc.xpath('//li'):
  text=' '.join(li.text_content().split())
  m=re.match('Page ([0-9]+)',text)
  if m:result[int(m[1])]=text
 return result
if __name__=='__main__':
 for n,b in bikes.items():
  p=pages(n)
  if not p:continue
  print(n, len(p),','.join(str(i)+x[0][:1] for i,row in p.items() if (x:=re.search('(?:air |cold )pressure|kpa|psi|tread|specifications?|service data|neum.ticos|presi.n|pression|profund|tyres?|tires?|pneus?|reifen|pneumatici|pneum.ticos|presso|inspection|minimum tread|speci[f]|kylm|inflation|vaku|pneus',row,re.I)) and not any(e in row.lower() for e in ('compression ratio','oil pressure','brake','valve','radiator','torque','oil filter','spark','chain','gear','route','electri','oil c','suspension','control','carbure','shift','valves','clutch'))) )
