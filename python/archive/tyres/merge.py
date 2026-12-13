from mine import *
from collections import Counter
d={}
for path in sorted(Path('results').glob('*.json'))+sorted(Path('extra').glob('*.json')):
 source=json.loads(path.read_text())
 if path.parent.name=='results':assert not set(source)&set(d),path
 d.update(source)
 print(path,len(source),sum(bool(v.get('p')) for v in source.values()),sum(bool(v.get('t')) for v in source.values()))
if len(sys.argv)>1: assert len(d)==400, set(range(1,401))-set(map(int,d))
out={}
for b in bikes:
 i=str(b['id'])
 v=d.get(i,{'reason':'The tyre specifications for this edition have not been verified.'})
 got=v.get("p") or v.get("t") or v.get("wear")
 if got:
  assert v.get('ref'),(i,v)
  assert (v.get('url') or b['url']).startswith('https://'),(i,v)
  assert v.get('scope') or b['edition'],(i,v)
 if not got:assert v.get('reason'),(i,v)
 for k in ['p','t']:
  for row in v.get(k,[]):
   assert len(row)==3 and all(isinstance(s,str) and len(s.strip()) for s in row),(i,v)
   for f in row[1:]:
    if f!='—' and not re.search({'p':'(psi|kpa|bar|/cm|/in|atm|pa\\\\b)','t':'mm|in|″|"'}[k],f,re.I):print('UNIT',i,k,f)
 if v.get('p') or v.get('t'):
  if not v.get('p'):print('no p',i)
 out[i]=v
print(len(d),'assigned',sum(bool(v.get('p')) for v in d.values()),'pressures',sum(bool(v.get('t')) for v in d.values()),'numeric',sum(bool(v.get('wear')) and not v.get('t') for v in d.values()),'qualitative',sum(bool(v.get('t') and v.get('p')) for v in d.values()),'both',sum(bool(v.get('p') or v.get('t') or v.get('wear')) for v in d.values()),'any')
Path('../app/src/tyres.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
