from pathlib import Path
from glob import glob
import json,re
folder=Path('/workspace/work')
tyres=folder/'tyres'
bikes={i['id']: i for i in json.load(open(folder/'app/assets/data.json'))['bikes'] if i['make'] in ('Yamaha','Suzuki')}
t= {int(k):v for k,v in json.load(open(folder/'app/src/tyres.json')).items() if int(k) in bikes}
if __name__=='__main__':
 for j,d in sorted(bikes.items(), key=lambda k:(k[1]['make'],k[0])):
  print(j,d['make'],d['model'],d['edition'],d['url'],(t[j].get('url','').split('?page=')[0] if d['url'].split('?page=')[0] not in t[j].get('url','') else ' '),t[j].get('scope'),(tyres/f'cache/{j}.txt').exists(), (tyres/f'index/{j}.txt').exists())
