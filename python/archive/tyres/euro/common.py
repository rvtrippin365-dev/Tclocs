import json,re,glob,os,sys
from lxml import html, etree
from pathlib import Path
from collections import Counter
bikes={b['id']:b for b in json.load(open('../../app/assets/data.json'))['bikes'] if b['make'] in ('BMW','KTM','Ducati','Aprilia')}
c=Path('../cache')
def printb(i):
 b=bikes[i]
 fn=c/str(i)
 print(i,b['make'],b['model'],'|',b['edition'],'|',b['url'], '|' ,fn.stat().st_size if fn.exists() else 'Missing', 'PDF' if Path(str(fn)+'.txt').exists() else '')
if __name__=='__main__':
 for i in bikes:printb(i)
 print(len(bikes),Counter(b['source'] for b in bikes.values()))
