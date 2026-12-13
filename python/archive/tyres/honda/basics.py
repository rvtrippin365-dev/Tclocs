import json,re,sys
from pathlib import Path
from lxml import html
bikes={str(b['id']): b for b in json.load(open('../../app/assets/data.json'))['bikes'] if b['make']=='Honda'}
def path(n,ext=''):return Path(f'../cache/{n}{ext}')
if __name__=='__main__':
 for n,b in bikes.items():
  cache=path(n);info=path(n,'.info')
  print(n,str(cache.stat().st_size) if cache.exists() else '-',info.read_text().strip()[:4] if info.exists() else '-',b['model'],b['edition'],b['url'])
