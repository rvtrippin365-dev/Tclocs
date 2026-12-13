from lib import *
db=json.load(open('../results/brit.json'))
def getpages(i):
 d=db[str(i)]
 if d['ref'].startswith('PDF'):
  j=360 if i==107 else i
  if i==291: return Path('291.txt').read_text().split('\f')[90]
  return '\n'.join(pdf(j)[int(x)-1] for x in re.findall(r'[0-9]+',d['ref']))
 else:
  if i in [148,158,195]:return ''
  j={268:20,215:58}.get(i,i)
  out=''
  for n in re.findall(r'[0-9]+',d['ref']):
   text=next((p for p in [Path(f'../pages/{j}-{n}.txt'),Path(f'{j}-{n}.txt')] if p.exists()),None)
   if text: out+=text.read_text()+'\n'
  return out
if __name__=='__main__':
 for i,b in sorted(bikes.items(),key=lambda kv:kv[1]['make']):
  d=db[str(i)]
  try: t=getpages(i)
  except:continue
  if not t: continue
  if b['make']=='Triumph':
   vals=[s.strip() for s in t.splitlines() if re.search(r'(80\s*m|130\s*k|mm \(|0\.0?8 in|[(]0.12|2\s*mm|3\s*mm|reach.*(?:min|tread)|before)',s,re.I) and len(s)<135]
   print(i, ' '.join(vals)[:380])
  elif b['make']=='Suzuki':
   vals=[s.strip() for s in t.splitlines() if re.search(r'wear bars?|contact.*road|before.*wear',s,re.I)]
   print(i, 'wear' if d.get('wear') else 'none', ' '.join(vals)[:340])
