from pathlib import Path
from lxml import html
import os,sys,re,json,subprocess
from urllib.parse import urljoin
root=Path('/workspace/work')
ty=root/'tyres'
us=ty/'us'
cache=ty/'cache'
bikes={b['id']:b for b in json.load(open(root/'app/assets/data.json'))['bikes'] if b['make'].lower() in ['kawasaki','harley-davidson','indian']}
tyres={int(k):v for k,v in json.load(open(root/'app/src/tyres.json')).items() if int(k) in bikes}
if __name__=='__main__':
 for i,b in sorted(bikes.items(),key=lambda x:x[1]['make']):
  t=tyres[i]
  print(i,b['make'][:2],b['model'],'|',b['edition'],'|',b['url'],'->',t.get('scope'),t.get('url') if not t.get('url','').startswith(b['url']) else t.get('ref'))
 print(len(bikes))
