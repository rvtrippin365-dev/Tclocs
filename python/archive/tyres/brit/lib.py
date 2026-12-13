from pathlib import Path
from lxml import html
import json,re,sys,collections
cache=Path('../cache')
bikes={b['id']:b for b in json.load(open('../../app/assets/data.json'))['bikes'] if b['make'] in ('Triumph','Suzuki','Royal Enfield')}
def pdf(i):
 return (cache/f'{i}.txt').read_text().split('\f')
def doc(i):
 return html.fromstring((cache/f'{i}').read_bytes())
if __name__=='__main__':
 for i,b in sorted(bikes.items(),key=lambda kv:kv[1]['make']):
  p=cache/str(i)
  print(i,b['make'],b['model'],'|',b['edition'],(cache/f'{i}.info').read_text()[:3] if (cache/f'{i}.info').exists() else '--',str(len(pdf(i)))+' pp' if (cache/f'{i}.txt').exists() else str(p.stat().st_size//1000)+'kb' if p.exists() else '??',b['url'])
