from fetch import *
keys='15-103 25-96 47-90 73-82 100-95 106-112 131-106 143-89 144-107 238-107 278-103 295-86 312-77 346-82 367-76 370-89 401-90'.split()
def layout(k):
 p=next(p for p in (Path(k),Path('../pages')/k) if p.exists())
 d=html.fromstring(p.read_bytes().decode('utf8'))
 cells=[]
 for e in d.xpath('//div[@class="pdf"]//div[@style]'):
  m=re.search(r'left:(-?\d+)px;top:(-?\d+)px',e.attrib['style'])
  if not m:continue
  cells.append((int(m[1]),int(m[2]),txt(e.text_content())))
 return cells
if __name__=='__main__':
 for k in keys:
  cells=layout(k)
  arr=[(x,y,t) for x,y,t in cells if re.fullmatch(r'SAE \d+W.\d+|.*°C|.*˚C|.*20 30 40 .*|YAMALUBE 4.*',t)]
  print(k,arr[:3],arr[-2:])
