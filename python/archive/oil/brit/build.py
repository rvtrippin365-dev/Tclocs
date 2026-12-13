from lib import *
data={}
evidence={}
def getp(i,n,ml):
 if ml:
  for path in [Path(f'../pages/{i}-{n}.txt'), Path(f'{i}-{n}.txt'),src/f'tyres/pages/{i}-{n}.txt']:
   if path.exists():return path.read_text()
 elif i in [236,257]:
  for path in [Path(f'ocr-{i}-{n}.txt'), src/f'tyres/brit/ocr-{i}-{n}.txt']:
   if path.exists():return path.read_text()
 else:return pfile(i)[n-1]
 raise ValueError((i,n))
sh='API SH or higher · JASO MA'
sn='API SN or higher · JASO MA2'
sl='API SL or higher · JASO MA2'
early='SAE 10W-40 or 15W-50'
recent='SAE 10W-40 or 10W-50'
temp='The chart shows 10W-40 from −10 to 40 °C and 10W-50 from −10 °C to above 40 °C.'
add='Do not use oil additives.'
semi='Semi-synthetic or fully synthetic motorcycle oil.'
chart=semi+' '+temp+' '+add
new='Triumph recommends its Performance fully synthetic oil. Semi-synthetic is also permitted. '+temp+' '+add
old=semi+' '+add
re_n='The handbook gives fully synthetic ELF MOTO4 TECH 10W-50 as an example.'
def put(i,n,scope,grade=recent,spec=sh,note=chart,extra=None):
 assert i in bikes and i not in data
 if type(n)==int:n=[n]
 j=20 if i==268 else i
 url=bikes[i]['url']
 ml='manualslib' in url
 if ml:url+=f'?page={n[0]}#manual'
 else:url+='#page='+str(n[0])
 ref=('ManualsLib' if ml else 'PDF')+(' p. ' if len(n)==1 else ' pp. ')+', '.join(map(str,n))
 if extra:ref+=' · '+extra
 ev={}
 for k in n:
  raw=getp(j,k,ml)
  lt=[par(x) for x in raw.splitlines() if re.search(r'(?i)(?:[o0-9]\s*w\s*[/ -]|[Ss]ynthetic|API\b|JASO|\bMA\b|MA2|oil viscosity|additives|grade|Mobil 1|hot viscosity)',x)]
  assert lt,(i,k)
  ev[k]=lt
 data[i]={'grade':grade,'spec':spec,'note':note,'scope':scope,'ref':ref,'url':url}
 evidence[i]={'model':bikes[i]['model'],'url':url,'pages':ev}
put(4,[143,202,206,210],'Street Triple S (660 cc), R, R LRH and RS · Dec 2019 handbook')
put(20,[66,110],'Bonneville · US 2008 handbook',early,sh,old)
put(26,[142,143,200],'Tiger 800 XR and XC ranges · Aug 2017 handbook')
put(45,[104,164,172],'Bonneville T100 and T100 Bud Ekins · Aug 2019 handbook')
put(50,[128,189,195],'Tiger 900, GT and Rally ranges · Dec 2019 handbook')
put(87,21,'Interceptor 650 · Europe and UK · June 2024 handbook','SAE 10W-50',sl,re_n)
put(89,[104,164,168,172],'Bonneville T120, Ace, Diamond and Bud Ekins · Aug 2019 handbook')
for i in [98,118]:put(i,[101,102,155],'Speed Triple S and RS (1050 cc) · Nov 2017 handbook')
put(104,[114,73],'Daytona 675 · US 2006 handbook',early,sh,old)
put(107,124,'Sprint ST 1050 · Service manual, section 8.6',early,sh,old)
put(114,[140,139,185],'Explorer XR and XC ranges · Dec 2015 handbook','SAE 10W-40',sh,'Triumph recommends fully synthetic 10W-40 for most conditions. The chart shows −10 to 40 °C for this grade. The handbook gives conflicting alternatives of 10W-50 and 15W-50. Check with Triumph before using another grade.')
put(119,[178,226],'Tiger 1200 XR and XC ranges · Oct 2017 handbook')
put(127,[82,133],'Bonneville Speedmaster · Aug 2017 handbook')
put(136,[104,184],'Street Twin 900 · Aug 2019 handbook')
put(165,[82,129],'Bonneville Bobber and Bobber Black · 2018')
put(172,[66,109],'Tiger 1050 · US 2008 handbook',early,sh,old)
put(183,[104,180],'Speed Twin 1200 · Aug 2019 handbook')
put(193,[136,222],'Trident 660 · Dec 2023 handbook',recent,sn,new)
put(205,[64,108],'Thunderbird · May 2009 handbook',early,sh,old)
put(208,[64,104],'Rocket III Touring · Feb 2010 handbook',early,sh,old)
put(212,[118,170],'Scrambler 1200 XC and XE · Nov 2018 handbook')
put(225,[104,176],'Street Scrambler 900 · Aug 2019 handbook')
put(235,[64,112],'Daytona 955i · 2005 handbook',early,sh,old)
put(236,[158,253],'Tiger Sport 660 · Sept 2024 handbook',recent,sn,new)
put(252,[95,94,142],'Tiger Sport 1050 · Feb 2016 handbook','SAE 10W-40',sh,'Semi-synthetic or fully synthetic motorcycle oil. Only 10W-40 appears in all three sections. The handbook gives conflicting alternatives of 10W-50 and 15W-50. Check with Triumph before using another grade.')
put(257,[119,22],'Tiger 955i · Feb 2001 service manual','SAE 10W-40 or 15W-40','API SH · JASO MA','Semi-synthetic or fully synthetic motorcycle oil. Both sections list API SH. The lubrication section also lists SG and SJ. Avoid 0W and 5W oils, and any 10W grade above 10W-40.')
put(268,[66,110],'Thruxton 865 · Bonneville family · US 2008 handbook',early,sh,old)
put(276,[104,188],'Thruxton RS 1200 · Aug 2019 handbook')
put(289,[123,170],'Rocket 3 R and GT · May 2019 handbook','SAE 15W-50',sh,old)
put(293,[78,127],'Sprint ST · US handbook · Apr 2010',early,sh,old)
put(360,[74,123],'Sprint GT 1050 · Apr 2010 handbook',early,sh,old)
put(364,21,'Continental GT 650 · Europe and UK · Apr 2023 handbook','SAE 10W-50',sl,re_n)
put(372,[148,150],'Super Meteor 650 · US 2024 handbook','SAE 10W-50',sl,re_n)
assert set(bikes)==set(data)
for i,r in data.items():
 assert i in bikes and all(v for v in r.values())
 assert all(':' not in v and ';'not in v for k,v in r.items() if k!='url')
Path('evidence.json').write_text(json.dumps(evidence,indent=2,ensure_ascii=False))
p=Path('out.json')
p.write_text(json.dumps(dict(sorted(data.items())),indent=2,ensure_ascii=False)+'\n')
p.replace('../brit.json')
print(len(data),'rows')
