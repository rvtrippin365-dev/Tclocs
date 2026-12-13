from lib import *
res={}
evidence={}
def put(i,grade,spec,note,scope,ref,url,files):
 assert i in bikes and i not in res
 res[i]=dict(grade=grade,spec=spec,note=note,scope=scope,ref=ref,url=url)
 evidence[i]=dict(files=files,scope=scope,ref=ref,url=url)
def save():
 out=Path('../us.json')
 Path('evidence.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2))
 Path('new.json').write_text(json.dumps(dict(sorted(res.items())),ensure_ascii=False,indent=2))
 Path('new.json').replace(out)
 print('Verified',len(res),'remaining',sorted(set(bikes)-set(res)))
for parent,ids in [(19,[19,27]),(115,[115,256]),(117,[117]),(124,[124,129,237,300]),(59,[59,110,177,222,339]),(191,[191])]:
 source=Path(f'h{parent}.html.info').read_text().split()[1]
 txt=Path(f'h{parent}.txt').read_text()
 assert 'SAE 20W50' in txt
 if parent in (59,191):
  assert 'SAE 15W50' in txt
  grade='SAE 20W-50'
  spec='Harley-Davidson H-D 360'
  note='Preferred for normal riding when the lowest expected temperature is above 4 °C. Table 1 also lists SYN3 full synthetic 15W-50 or 20W-50 above −1 °C and other options for hot weather.'
 else:
  assert 'SAE 10W40' in txt
  grade='SAE 10W-40 or SAE 20W-50'
  spec='Harley-Davidson H-D 360 multigrade'
  note='Use the lowest temperature expected before the next oil change. Choose 10W-40 below 4 °C or 20W-50 above 4 °C.'
  if parent!=117:
   assert 'SAE 60' in txt
   note+=' Table 1 also lists SAE 50 above 16 °C and SAE 60 above 27 °C.'
 for i in ids:
  assert bikes[i]['url']==bikes[parent]['url']
  put(i,grade,spec,note,bikes[i]['edition'],'Engine Lubrication, Table 1',source,[f'h{parent}.txt'])
indian=(cache/'218.txt').read_text().split('\f')[193]
Path('indian-194.txt').write_text(indian)
assert all(s in indian for s in ['15W-60','API SM','ILSAC GF-4','JASO MA'])
put(218,'SAE 15W-60','JASO MA · API SM · ILSAC GF-4','Indian recommends its 15W-60 Synthetic Blend engine oil. JASO MA compliance is required. Do not mix in oil additives.',tyres[218]['scope'],'PDF p. 194, Engine Oil Recommendation',bikes[218]['url']+'#page=194',['indian-194.txt'])
modern={32:139,56:126,74:121,77:139,120:118,126:163,132:163,159:133,160:173,166:104,170:133,259:88,368:110}
older={46:101,61:86,62:100,63:74,116:92,199:102,242:90,342:160,383:89}
for i,p in {**modern,**older}.items():
 url=tyres[i]['url']
 alias={77:'ver24',62:'z104',342:'zg8'}.get(i,i)
 assert url.split('file=')[1].split('&')[0] in (us/f'k{alias}h.info').read_text()
 files=[f'k{i}-{p+2}.txt']
 if i not in (62,63): files+=[f'k{i}-{p+3}.txt']
 txt='\n'.join(Path(f).read_text()for f in files)
 assert '10W-40' in txt and 'JASO MA' in txt and 'Recommended Engine Oil' in txt, i
 ref=f'Printed p. {p}, Engine Oil' if len(files)==1 else f'Printed pp. {p}–{p+1}, Engine Oil'
 scope=tyres[i].get('scope',bikes[i]['edition']).replace(' • ',' · ')
 if i==63:scope='Z750 ZR750-J1H · 2004 · handbook 99986-1199'
 if i in modern:
  assert 'API SG, SH' in txt and 'MA2' in txt and 'Synthetic' in txt and 'additive' in txt,i
  spec='API SG, SH, SJ, SL or SM · JASO MA, MA1 or MA2'
  note='Kawasaki lists four-stroke motorcycle oils, including semi-synthetic and fully synthetic options. Do not mix in additives. See the temperature chart for other viscosities.'
 else:
  assert 'API SE, SF or SG' in txt,i
  if i==116:
   assert 'API SH, SJ, SL or SM' in txt and 'additive' in txt,i
   spec='API SE, SF or SG · Alternatively, API SH, SJ, SL or SM with JASO MA, MA1 or MA2'
  elif i in (46,61,342):
   assert 'API SH, SJ or SL' in txt,i
   spec='API SE, SF or SG · Alternatively, API SH, SJ or SL with JASO MA'
  else:
   assert 'API SH or SJ' in txt,i
   spec='API SE, SF or SG · Alternatively, API SH or SJ with JASO MA'
  note=('Do not mix in additives. ' if i==116 else '')+'Use the handbook’s temperature chart to check which viscosity suits your riding conditions.'
 put(i,'SAE 10W-40',spec,note,scope,ref,url,[f.replace('.txt','.jpg') for f in files])
manual53=Path('manualZX600J3.html.info').read_text().split()[1]
assert '99987-1091' in manual53 and 'ZX600-J3' in Path('sourceZX600J3.html').read_text()
scope53='Ninja ZX-6R ZX600-J3 · US 2002'
tyre53={
'p':[['Cold • up to 182 kg load','250 kPa (36 psi)','290 kPa (41 psi)']],
't':[['Minimum • under 130 km/h','1 mm','2 mm'],['Minimum • over 130 km/h','1 mm','3 mm']],
'scope':scope53,
'ref':'Printed pp. 116–117 • Wheels',
'url':manual53,
'note':'Load includes rider, passenger, baggage and accessories. Check cold after riding no more than one mile in the last three hours.'
}
Path('53-tyres.json').write_text(json.dumps(tyre53,ensure_ascii=False,indent=2))
put(53,'SAE 10W-40','API SE, SF or SG · Alternatively, API SH or SJ with JASO MA','The chart shows 10W-40 from −10 °C to 40 °C. Check the chart for other grades by temperature.',scope53,'Printed pp. 9, 79, Engine Oil',manual53,['sourceZX600J3.html','k53-11.jpg','k53-81.jpg'])
assert set(res)==set(bikes)
save()
