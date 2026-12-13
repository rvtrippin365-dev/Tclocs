from fetch import *
out={}
def add(i,scope,grade,spec,note,p,ref=None,key=None):
 k=key or i
 u=urls[k]+(f'#page={p}' if i==379 else f'?page={p}#manual')
 o={'grade':'SAE '+grade,'scope':scope,'ref':ref or 'ManualsLib p. '+str(p),'url':u}
 if spec:o['spec']=spec
 if note:o['note']=note
 out[i]=o
m='15W-50'
a='10W-40'
api='API SN · JASO MA2'
std='CCMC G-4 · API SG or higher'
chart='Use a different viscosity only if the manual’s chart allows it for your local average temperature.'
ultra='Ducati recommends Shell Advance 4T Ultra.'
add(130,'Multistrada 1200 · 2016',m,'API SM · JASO MA2',ultra+' Other motorcycle oils must match this grade and both standards.',320,'ManualsLib pp. 320–321')
add(176,'Tornado Tre 1130 only',m,'Synthetic · API SJ · JASO MA · CCMC G4','If unavailable, Benelli specifies a fully synthetic alternative meeting or exceeding API SJ, ACEA A3, JASO MA and CCMC G4. The 900 needs its own handbook.',34,'Handbook pp. 63, 87')
add(187,'Multistrada V4 S Essential · November 2020 handbook',m,api,'Ducati recommends Shell Advance 4T Ultra. The UK edition recommends Shell Advance Ducati 15W-50 Fully Synthetic.',302,'ManualsLib pp. 302–303, 317')
add(202,'RSV Mille · 1999 · Part 3',m,std,'The handbook recommends Extra Raid. Alternatives must meet or exceed both standards.',56,'Handbook p. 122 · lubricant chart',key='202b')
add(214,'Tuono V4 1100 Factory · 2021','10W-50','API SL · JASO MA2','Use a synthetic-based four-stroke oil that meets or exceeds both standards, including for top-ups.',34,'Service manual · MAIN 34')
add(249,'Panigale V4 · 2024 · standard wet clutch',m,api,'Shell Advance 4T Ultra or, for the UK, Shell Advance Ducati 15W-50 Fully Synthetic. Never use Ducati Corse Performance Oil by Shell with the standard wet clutch.',308,'ManualsLib pp. 308–309, 324')
add(305,'Diavel ABS and Diavel Carbon ABS · 2014',m,api,ultra,221,'ManualsLib pp. 221–222')
add(341,'RSV4 Factory · English/French handbook',m,std,'Aprilia recommends AGIP TEC 4T. Use oil meeting or exceeding both standards.',232)
add(353,'Tuono 1000 · US 2006',m,std,'Aprilia recommends Extra Raid 4 or TEC 4T. Alternatives must meet or exceed both standards.',141)
add(379,'848 EVO · 2013',m,'Shell Advance 4T Ultra',chart,109,'Handbook p. 108 · PDF p. 109')
add(389,'1098 and 1098S · 2007',a,'High-detergent oil · SE, SF, SG or higher','Shell Advance Ultra 4. '+chart,39,'ManualsLib p. 39 · section C2')
add(396,'749 and 749S · 2005',a,'Shell Advance Ultra 4',chart,177,'Handbook p. 80 · ManualsLib p. 177')
add(398,'999R only',a,'Shell Advance Ultra 4',chart,169,'Handbook p. 76 · ManualsLib p. 169')
assert set(out)==set(bikes)
Path('../italy.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')

r=out[176].copy()
r['url']='https://www.manualslib.com/manual/1050158/Benelli-Tornado-Tre-Novecento-900.html?page=34#manual'
r['scope']='Tornado Tre Novecento 900'
r['note']=r['note'].replace(' The 900 needs its own handbook.','')
Path('extra900.json').write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n')
