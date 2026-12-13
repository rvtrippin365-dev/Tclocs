from pathlib import Path
import json,re,os,sys
from lxml import html
bikes={a['id']:a for a in json.load(open('../../app/assets/data.json'))['bikes'] if a['make'] in {'BMW','KTM'}}
tyres={int(i):v for i,v in json.load(open('../../app/src/tyres.json')).items() if int(i) in bikes}
tc=Path('../../tyres')
def idx(i):
 f=tc/f'index/{i}.txt' if i!=140 else tc/'euro/140c.txt'
 return f.read_text()if f.exists() else ''
def match(s):
 return re.search('sae ?[0-9]|[0-9]w[- ]?[0-9]|api (s.|s )|jaso|advantec|motorex|engine oil (type|brand|quantity|specification|viscosity)|grade of oil|viscosity|engine oil quality|bmw motorrad recommends',s,re.I)
if __name__=='__main__':
 for i,b in bikes.items():
  v=tyres[i]
  alt=v.get('url',b['url']).split('?')[0].split('#')[0]!=b['url'].split('?')[0].split('#')[0]
  c=(tc/f'cache/{i}.info').read_text().split()[1] if (tc/f'cache/{i}.info').exists() else ''
  print(i,b['edition'],v.get('scope',''), 'alt '+v['url'] if alt else '','diff' if c!=b['url'] else '')
  for line in idx(i).splitlines():
   if match(line):print(' ',line[:230])
