from lib import *
seen=set()
for i,b in bikes.items():
 if b['url'] in seen:continue
 seen.add(b['url'])
 pages=pfile(i)
 if len(pages)==0:
  print('IDX',i,b['model'])
  for x in index(i).splitlines():
   if re.search(r'JASO|\bAPI\b|synthetic|\bSAE\b|\d+\s*w\s*[-/]?\s*\d+|grade of engine oil|oil specification|specification and grade|recommended engine oil|recommended lubricant|lubricants|fluids and',x,re.I):print(x[:180])
  continue
 print('PDF',i,b['model'],par(pages[0])[:230])
 for n,x in enumerate(pages,1):
  if re.search(r'JASO|\bAPI\b|synthetic|\bSAE\b|\d+\s*w\s*[-/]?\s*\d+',x,re.I):print(n,' /// '.join(par(r) for r in x.splitlines() if re.search(r'JASO|\bAPI\b|synthetic|\bSAE\b|\d+\s*w\s*[-/]?\s*\d+|\bMA[12]?\b|\bS[G-Z]\b|semi|grade|viscosity',r,re.I))[:540])
