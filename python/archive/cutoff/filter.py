import json
from pathlib import Path
from collections import Counter
from copy import deepcopy
here=Path(__file__).resolve().parent
app=here.parent/'app'
base=json.loads((here/'before.json').read_text())['bikes']
spec=json.loads((here/'prior-tyres.json').read_text())
group={
 'Aprilia':{202,214,341,353},
 'BMW':{2,14,35,42,60,66,95,101,140,151,164,185,247,274,279,281,304,308,321,322,330,343,350,376},
 'Benelli':{176},
 'Ducati':{130,187,249,305,379,389,396,398},
 'Harley-Davidson':{19,27,59,110,115,117,124,129,177,191,222,237,256,300,339},
 'Honda':{21,28,30,31,36,41,90,93,94,103,109,113,161,163,174,181,184,192,203,204,223,226,234,254,271,275,277,297,298,307,324,331,344,345,352,359,361,380},
 'Indian':{218},
 'KTM':{141,142,243,335,351,378,386},
 'Kawasaki':{32,46,53,56,61,62,63,74,77,116,120,126,132,159,160,166,170,199,242,259,342,368,383},
 'Royal Enfield':{87,364,372},
 'Suzuki':{7,11,13,24,48,52,57,58,68,85,111,122,156,195,215,287,290,291,320,337,388},
 'Triumph':{4,20,26,45,50,89,98,104,107,114,118,119,127,136,165,172,183,193,205,208,212,225,235,236,252,257,268,276,289,293,360},
 'Yamaha':{8,15,25,34,47,73,80,81,83,92,100,106,131,143,144,175,238,244,278,295,312,346,367,370,394}
}
for make,ids in group.items():
 for i in ids:assert base[i-1]['id']==i and base[i-1]['make']==make,(i,make)
selected=[deepcopy(b) for b in base if b['id'] in group.get(b['make'],set())]
for b in selected:
 if b['id']==176:
  b['model']='Tornado Tre 900 / 1130'
  b['codes']=[p for p in b['codes'] if '125' not in p[1]]
  assert len(b['codes'])==4
 if b['id']==278:
  b['model']='TMAX 530 (XP500G)'
  b['edition']='XP500G · 2015 · 530 cc'
  b['codes']=[p for p in b['codes'] if '530' in p[1]]
  assert len(b['codes'])==1
  spec['278']['scope']='TMAX 530 (XP500G) · 2015'
if (here/'mt03.json').exists():
 mt=json.loads((here/'mt03.json').read_text())
 b=deepcopy(base[263]);b.update(mt['fields']);b['id']=401;b['codes']=[p for p in b['codes'] if p[1]=='MT-03']
 selected.append(b)
 spec['401']=mt['tyres']
tyres={str(b['id']):spec[str(b['id'])] for b in selected}
print('count',len(selected),'makes',len(group),'codes',sum(len(b['codes']) for b in selected),'libraries',sum(bool(b['library']) for b in selected),Counter(b['type'] for b in selected))
print('without p,t',[(b['id'],b['model'])for b in selected if not any(k in tyres[str(b['id'])]for k in ['p','t'])])
print('pressure/depth/both/wear',*(sum(f(v) for v in tyres.values())for f in [lambda v:'p'in v and all('—' not in r for r in v['p']),lambda v:'t'in v,lambda v:'t'in v and 'p'in v,lambda v:'wear'in v and 't'not in v]))
print('excluded')
print(' / '.join(b['model'] for b in base if b['id'] not in group.get(b['make'],set())))
if __name__=='__main__':
 (app/'assets/data.json').write_text(json.dumps({'bikes':selected},separators=(',',':'),ensure_ascii=False))
 (app/'src/tyres.json').write_text(json.dumps(tyres,indent=2,ensure_ascii=False)+'\n')
 logos=app/'assets/logos-sources.json'
 logo_data=json.loads(logos.read_text())
 logos.write_text(json.dumps({k:v for k,v in logo_data.items() if k in group},indent=2,ensure_ascii=False)+'\n')

