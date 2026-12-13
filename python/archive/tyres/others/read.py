import sys,os,json,re
from pathlib import Path
from lxml import html
bikes=json.load(open('../app/assets/data.json'))['bikes']
bikes={b['id']:b for b in bikes if 'manualslib.' in b['url'] and b['make'] not in ['Honda','Yamaha','BMW','KTM','Ducati','Aprilia','Triumph','Royal Enfield','Suzuki']}
if __name__=='__main__':
 print(len(bikes))
 for i,b in bikes.items():print(i,b['make'],b['model'],b['edition'],b['url'].split('/manual/')[-1])
