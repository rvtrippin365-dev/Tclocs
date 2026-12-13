import re,json
from pathlib import Path
rows=json.load(open('results/yamaha.json'))
for key,row in rows.items():
 i=int(key)
 nums=list(map(int,re.findall(r'(?<!\w)\d+',row['ref'])))
 if i in (88,231):
  paths=[Path(f'yamaha/alt{i}p{n}.txt') for n in [49,50] if i==88] or [Path(f'yamaha/alt{i}p{n}.txt') for n in [19,68,69]]
 elif i in (76,168,194,250,44):
  parts=Path(f'cache/{231 if i==44 else i}.txt').read_text().split('\f')
  s=' '.join(parts[n-1] for n in nums);paths=[]
 elif i==81:
  s=Path('yamaha/81_8').read_text();paths=[]
 elif i==80:
  paths=[Path('pages/80-10.txt'),Path('yamaha/alt80p97.txt')]
 else:
  paths=[Path(f'pages/{ {336:3,392:395}.get(i,i)}-{n}.txt') for n in nums]
 if paths:
  s=' '.join(p.read_text() for p in paths)
  if not all('200 https://' in Path(str(p)[:-4]+'.info').read_text() for p in paths):print('failed page?',i)
 s=re.sub(r'\s+',' ',s.lower().replace(',','.').replace(' | ',' ').strip())
 for k in ['p','t']:
  for values in row.get(k,[]):
   for val in values[1:]:
    for value,unit in re.findall(r'(\d+(?:\.\d+)?) (psi|kPa|mm)',val):
     if not re.search(r'(?<![0-9.])'+re.escape(value)+r'\s*'+unit.lower(),s):
      print('not found',key,value,unit)
 if 'wear' in row and not re.search(r'wear|worn|replac|change',s):print('wear not found',key)
 if not (row.get('t') and row['t'][0][1]==row['t'][0][2]) and 'reason' not in row:print('missing explanation',key)
print('Checked',len(rows))
