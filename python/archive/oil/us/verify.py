from lib import *
from collections import Counter
q=json.loads(Path('../us.json').read_text())
e=json.loads(Path('evidence.json').read_text())
assert q.keys()==e.keys()
assert set(map(int,q))==set(bikes)
for i,r in q.items():
 assert set(r)=={'grade','spec','scope','ref','url','note'}
 assert r['url'].startswith('https://') and re.search('SAE [0-9]{2}W-[0-9]{2}',r['grade'])
 for k,v in r.items():
  assert isinstance(v,str) and v and (k=='url' or not re.search('[;:\n]',v))
 assert all(Path(f).exists() and Path(f).stat().st_size>140 for f in e[i]['files'])
 if int(i)!=53 and bikes[int(i)]['make']=='Kawasaki':
  assert r['url']==tyres[int(i)]['url']
 if 'harley' in r['url']:
  assert '200 '+r['url'] in Path(e[i]['files'][0].replace('.txt','.html.info')).read_text()
print(len(q),Counter(bikes[int(i)]['make'] for i in q),len({r['url'] for r in q.values()}))
print('Tyres match oil source',json.loads(Path('53-tyres.json').read_text())['url']==q['53']['url'])
