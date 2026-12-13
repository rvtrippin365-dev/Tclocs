from read import *
for i,b in bikes.items():
 f=Path('cache/'+str(i))
 if not f.exists():print(i,'unavailable');continue
 d=html.fromstring(f.read_bytes().decode('utf8','replace'))
 print(i,b['model'],d.findtext('.//title').strip())
 pages={}
 for a in d.xpath('//a[contains(@href,"?page=")]'):
  n=int(re.search('page=(\\d+)',a.get('href'))[1])
  text=' '.join(a.text_content().split())
  if text.startswith('Page '):
   t=' '.join(a.xpath('ancestor::li[1]')[0].text_content().split())
   if len(t)>len(pages.get(n,'')):pages[n]=t
 p='\n'.join(str(n)+' '+v for n,v in sorted(pages.items()))
 Path(f'others/{i}.txt').write_text(p)
 for n,v in sorted(pages.items()):
  if re.search(r'\bt[yi]res?|tread|pneumatic|gomme|pression de gonflage|pneus|presión neumáticos|profundidad dibujo|pneumatic[io]|Reifen|air pressure|neumatic|\bpsi\b|kpa\b|\bbar\b|kg/cm',v,re.I): print(v[:400])
 print('pages',len(pages))
