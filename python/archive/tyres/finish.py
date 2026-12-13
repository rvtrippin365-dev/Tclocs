from mine import *
from collections import Counter
raw=json.load(open('original-app.json'))
B=raw['bikes']
datafile=Path('../app/src/tyres.json')
t={int(k):v for k,v in json.loads(datafile.read_text()).items()}
assert set(t)==set(range(1,401))
t[286]={'scope':'Royal Alloy GT125 · GT125/GT150 handbook','p':[['Cold','32 psi','34 psi']],'t':[['Replace at or below','1.6 mm','1.6 mm']],'ref':'PDF pp. 22, 36–37, 40','url':'https://www.royalalloy.com/wp-content/uploads/2026/10/royal-alloy-gt-125-150-user-manual.pdf#page=36'}
# p. 81 is a different chart without unit labels. Never treat an unlabeled value as verified.
for i in [173,266,315]:
 v=t[i];v.pop('p',None)
 v['reason']='The Piaggio chart on page 81 omits the pressure units. No tread depth is shown. Confirm the exact variant in the handbook.'
 if i==173:v['reason']='The chart covers the two-stroke Typhoon and omits pressure units. No confirmed figures for the listed 125 4T.'
 v.pop('note',None)
revisions={
 2:('R 1200 GS · 2016 US',None),71:('Agility 50 / 125 · US, 12-inch wheels',None),88:('Cygnus X NXC125 · 5ML-F8199-E0',None),140:('F 650 GS / Dakar · October 2003',None),176:('Tornado Tre 1130',None),187:('Multistrada V4 S Essential · 2020 handbook',None),231:('YQ100 · 2000, 5ME1-AE1','Service manual'),268:('Thruxton 865 · Bonneville family handbook',None),305:('Diavel ABS / Carbon ABS · 2014',None),313:('Vespa S 125','Manual'),
 94:('CBR900RR 929 cc · 3CMCJ600',None)
}
for i,(edition,kind) in revisions.items():
 b=B[i-1];v=t[i]
 url=v['url'].split('?')[0]
 assert 'www.manualslib.com/manual/' in url
 b.update(url=url,source='ManualsLib',edition=edition)
 if kind:b['type']=kind
for i in [79,318]:
 B[i-1].update(type='Owner’s manual',url=t[i]['url'].split('#')[0],edition='Vivacity 50 / 100 · Danish handbook',source='Scootergrisen')
t[88]['note']='Load includes rider, passenger, luggage and accessories.'
t[187]['note']=t[187]['note'].replace('The directory lists 2014. ','')
t[231]['note']='Use only for YQ100. Check local tread requirements.'
t[268]['note']='Use only the 865 cc Thruxton specifications in this multi-model handbook.'
t[305]['note']=t[305]['note'].replace('The directory lists 2018. ','')
t[108]['scope']='Superlight 125-2G · February 2015 · 110/90-16 front, 130/90-15 rear'
t[94]['note']='Check for 929 cc and the listed 120/70 ZR17 front and 190/50 ZR17 rear tyres. The year on the hosting page is unconfirmed.'
for i in [206,310]:
 B[i-1]['edition']=B[i-1]['edition']+' · match unconfirmed'
for i,v in t.items():
 b=B[i-1]
 if 'scope' in v and 'url' in v and v['url'].split('?')[0].split('#')[0]==b['url'].split('?')[0].split('#')[0] and not re.search(r'\b(19|20)\d\d\b',v['scope']) and (year:=re.search(r'\b(19|20)\d\d\b',b['edition'])) and i not in (94,53,370):
  v['scope']=v['scope']+' · '+year[0]
 if v.get('ref') and not v.get('url'):v['url']=b['url']
 if not v.get('t') and v.get('reason','').startswith(('No numeric tread limit','No numerical tread limit')):v['reason']='No numeric tread limit was verified.'
 if v.get('reason','').startswith('The directory links to a search.'):v['reason']='The search link did not yield a matching handbook.'
 if v.get('reason','').startswith('The listing offers the manual for sale.'):v['reason']='The listing offers the manual for sale without a tyre table.'
 if v.get('reason')==v.get('note'):v.pop('note',None)
def ok(row):return row and all(r[1]!='—' and r[2]!='—' for r in row)
print(Counter((bool(v.get('p')),bool(v.get('t')),bool(v.get('wear'))) for v in t.values()))
print('pressure pairs',sum(bool(ok(v.get('p'))) for v in t.values()),'depth pairs',sum(bool(ok(v.get('t'))) for v in t.values()),'both pairs',sum(bool(ok(v.get('p')) and ok(v.get('t'))) for v in t.values()))
print('wear only',sum(bool(v.get('wear') and not v.get('t')) for v in t.values()),'none',sum(not any(v.get(k) for k in ['wear','t','p']) for v in t.values()))
print('still missing:',[(k,B[k-1]['model']) for k,v in t.items() if not v.get('p')])
Path('../app/assets/data.json').write_text(json.dumps(raw,separators=(',',':'),ensure_ascii=False))
datafile.write_text(json.dumps(t,indent=2,ensure_ascii=False)+'\n')
