from pathlib import Path
import json,re,sys,os
src=Path('/workspace/work')
cache=src/'tyres/cache'
idx=src/'tyres/index'
bikes={b['id']:b for b in json.load(open(src/'app/assets/data.json'))['bikes'] if b['make'] in ('Triumph','Royal Enfield')}
tyres={int(k):v for k,v in json.load(open(src/'app/src/tyres.json')).items() if int(k) in bikes}
def pfile(i):
 p=cache/f'{i}.txt'
 return p.read_text().split('\f') if p.exists() else []
def index(i):
 p=idx/f'{i}.txt'
 return p.read_text() if p.exists() else ''
def par(x):return re.sub(r'\s+',' ',x).strip()
def summary():
 for i,b in bikes.items():print(i,b['model'],b['edition'],len(pfile(i)),len(index(i)), b['url'],tyres[i].get('url') if tyres[i]['url'].split('?')[0].split('#')[0]!=b['url'].split('?')[0].split('#')[0] else '')
if __name__=='__main__':summary()
