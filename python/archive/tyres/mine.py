from get import *
from lxml import html
mine={b['id']:b for b in bikes if 'manualslib.' not in b['url'] and b['make'] not in ['Honda','Yamaha','BMW','KTM','Ducati','Aprilia','Triumph','Royal Enfield','Suzuki','Kawasaki','Harley-Davidson']}
if __name__=='__main__':
 for i,b in mine.items():
  p=Path(f'cache/{i}')
  t=Path(str(p)+'.txt')
  print(i,b['make'],b['model'],b['edition'],str(t.stat().st_size) if t.exists() else (re.sub(r'\s+',' ',html.fromstring(p.read_text(errors='ignore')).xpath('string(//title)'))[:75] if p.exists() else 'ERR'),urlparse(b['url']).netloc)
