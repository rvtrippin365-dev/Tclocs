from init import *
m=json.loads(Path('../german.json').read_text())
assert set(map(int,m))==set(bikes)
for k,row in m.items():
 i=int(k)
 assert set(row)=={'grade','spec','scope','ref','url','note'}
 assert all(row.values())
 assert not set(';:') & set(row['note'])
 assert 'SAE' in row['grade']
 if '#page=' in row['url']:
  f=Path(row['url'].split('#')[0].split('/')[-1]+'.txt')
  n=int(row['url'].split('#page=')[1])
  if not f.exists():f=tc/f'cache/{i}.txt'
  text=f.read_text().split('\f')[n-1]
  assert 'SAE' in text
  flat=re.sub(r'\s+|[.\-/]', '', text)
  for g in row['grade'].split(' or '):assert re.sub(r'\s+|[.\-/]','',g)in flat,(i,g)
  assert f' {n}' in row['ref']
 else:
  n=int(row['url'].split('?page=')[1].split('#')[0])
  f=Path(f'{i}-{n}.txt')
  if not f.exists():f=Path('../pages')/f
  assert f.exists() and (str(n) in row['ref'])
  assert ('SAE' in f.read_text() or i==330)
print('All 31 rows complete, linked and cross-checked')
