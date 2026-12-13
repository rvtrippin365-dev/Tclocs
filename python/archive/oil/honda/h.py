from pathlib import Path
import json,re,sys
from collections import Counter
app=Path('../../app')
ty=Path('../../tyres')
ho=ty/'honda'
bikes={b['id']:b for b in json.load(open(app/'assets/data.json'))['bikes'] if b['make']=='Honda'}
wheels={int(k):v for k,v in json.load(open(app/'src/tyres.json')).items() if int(k) in bikes}
if __name__=='__main__':
 for i,b in bikes.items():
  w=wheels[i]
  print(i,'|',b['model'],'|',b['edition'],'|',w.get('scope',''),'|',b['url'], 'alt:'+w['url'] if b['url'] not in w['url'] else '', 'PDF' if (ty/'cache'/f'{i}.txt').exists() else '')
