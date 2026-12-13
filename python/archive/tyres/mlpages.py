from get import *
from lxml import html
from collections import defaultdict
mlbikes={b['id']:b for b in bikes if 'manualslib.' in b['url']}
Path('pages').mkdir(exist_ok=True)
Path('index').mkdir(exist_ok=True)
def txt(s):return re.sub(r'\s+',' ',s.strip())
def getindex(i):
 d=html.fromstring(Path('cache/'+str(i)).read_text())
 out=defaultdict(list)
 for a in d.xpath('//a[contains(@href,"?page=")]'):
  num=re.search(r'\?page=(\d+)',a.get('href'))
  if not num or a.get('href').split('?')[0].split('/')[-1].lower()!=mlbikes[i]['url'].split('?')[0].split('/')[-1].lower():continue
  n=int(num[1]);val=txt(a.text_content())
  if val.startswith('Page '): val=txt((a.xpath('ancestor::li[1]') or [a.getparent()])[0].text_content()).removeprefix('Page '+num[1])
  elif val.isnumeric() or len(val)>100:continue
  if val and val not in out[n]:out[n].append(val)
 idx={n:txt(' '.join(out[n])) for n in sorted(out) if out[n]}
 Path('index/'+str(i)+'.txt').write_text('\n'.join(f'{n} {s}' for n,s in idx.items()))
 return idx
def lay(d):
 cells=[]
 for el in d.xpath('//div[@class="pdf"]//div[@style]'):
  x=re.search(r'left:(\d+)',el.get('style'));y=re.search(r'top:(\d+)',el.get('style'))
  if x and y:cells.append((int(y[1]),int(x[1]),txt(el.text_content())))
 lines=[];top=-10
 for y,x,t in sorted(cells):
  if y-top>6:lines.append([]);top=y
  lines[-1].append((x,t))
 return '\n'.join(' | '.join(t for x,t in sorted(line)) for line in lines)
def page(i,n):
 i=int(i);n=int(n)
 base=mlbikes[i]['url'].split('?')[0]
 p=Path(f'pages/{i}-{n}')
 t=Path(str(p)+'.txt')
 if not t.exists():
  download(base+'?page='+str(n),p)
  if not p.exists():return ''
  d=html.fromstring(p.read_text())
  s=lay(d)
  if not s:return ''
  t.write_text(s)
 return t.read_text()
if __name__=='__main__':
 for i in mlbikes:getindex(i)
