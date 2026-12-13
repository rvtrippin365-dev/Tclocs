from h import *
from lxml import html
out={}
evidence={}
pdfs={203:ho/'203.pdf.txt',275:ty/'cache/275.txt',297:ho/'NC750S.pdf.txt',345:ho/'CB900F-02-0835MCZ640.pdf.txt'}
def add(i,scope,pp,api,grade='SAE 10W-30',note='',label='both',s=None):
 b=bikes[i]
 if isinstance(pp,int):pp=[pp]
 page=pp[0]
 pdf=i in pdfs
 url=wheels[i]['url'].split('#')[0]+'#page='+str(page) if pdf else b['url']+'?page='+str(page)+'#manual'
 ref=('PDF' if pdf else 'ManualsLib')+' '+('p.'if len(pp)==1 else 'pp.')+' '+(str(page)+'–'+str(pp[-1]) if len(pp)>1 and (pp[-1]-page==len(pp)-1) else ', '.join(map(str,sorted(pp))))
 spec=s or 'API '+api+' or higher · JASO T 903 MA'
 if label=='both':note+=' Avoid oils labelled “Energy Conserving” or “Resource Conserving”.'
 if label=='energy':note+=' Avoid oils labelled “Energy Conserving”.'
 out[i]=dict(grade=grade,spec=spec,note=note.strip(),scope=scope,ref=ref,url=url)
 evidence[i]={}
 for n in pp:
  if pdf:
   source=pdfs[i]
   text=source.read_text().split('\f')[n-1]
   evidence[i][n]=[str(source),'\n'.join(line.strip() for line in text.splitlines() if re.search('SF-|SJ |API|10W|10 W-|SG |JASO|Energy Conserving|Resource Conserving|ACEITE DEL MOTOR|MOOTTORIÖLJY|molybd|molibdeno',line,re.I))]
  else:
   f=next((folder/f'{i}-{n}.txt' for folder in (Path('../pages'),ty/'pages') if (folder/f'{i}-{n}.txt').exists()),None)
   if not f and (Path('pages')/f'{i}-{n}').exists():f=Path('pages')/f'{i}-{n}'
   text=(f.read_text() if f.suffix=='.txt' else html.parse(str(f)).xpath('string(//div[@class="pdf"])')) if f else ''
   ls=[line for line in text.splitlines() if re.search('SAE|10W-|0W-|API|SG |SJ |SL |JASO|engine oil|synthetic|conserving|graphite|molybd|standard MA|Viscosity|MA$',line,re.I)]
   pic=Path('pages')/f'{i}-{n}.jpg'
   assert ls or pic.exists(),(i,n)
   evidence[i][n]=[str(f),'\n'.join(ls),str(pic) if pic.exists() else None]
gn='Pro Honda GN4 four-stroke oil or equivalent.'
std='Honda four-stroke motorcycle oil or equivalent.'
noadd='Use four-stroke motorcycle oil without graphite or molybdenum additives.'
def chart(i,scope,p):
 add(i,scope,p,None,'SAE 10W-40','The chart shows 10W-40 from about −10 °C to above 40 °C. Check the ambient temperature chart for other grades.','',s='High-detergent oil · Meets or exceeds API SE, SF or SG')
def older(i,scope,p,recommended=30,alt=None):
 grade='SAE 10W-'+str(recommended)
 if not alt:alt='The chart also lists 10W-'+('30' if recommended==40 else '40')+' from about −10 °C upwards.'
 add(i,scope,[p,p+1],'SG',grade,alt+' '+noadd,'energy')
add(21,'CBR1000RR · US and Canada · 2024',[185,115,116],'SJ',note=gn)
add(28,'VFR800/A Interceptor · US and Canada · 2005',[114,115],'SG','SAE 10W-40','Pro Honda GN4 or HP4 without molybdenum, or equivalent. Avoid graphite additives. Check the temperature chart for other grades.','energy')
add(30,'CBR600RR · US · 2024',[119,49],'SJ',note=gn)
older(31,'CBR600F · 2005',94,40)
add(36,'NC750X · US and Canada · 2024',[186,116],'SJ',note=gn)
chart(41,'CB600F Hornet · 1997 handbook',63)
add(90,'CB1000R · US and Canada · 2024',[184,109],'SJ',note=gn)
add(93,'Africa Twin CRF1000A/D and CRF1000A II/D II',[198,106],'SG',note=std)
chart(94,'CBR900RR Fire Blade · 929 cc · handbook 3CMCJ600',84)
add(103,'CBR1000SP / CBR1000ST · 2024',[231,149],'SL','SAE 0W-30 or 10W-30','Semi-synthetic or fully synthetic four-stroke motorcycle oil.')
cbf='10W-30 covers −10 to 30 °C in the chart. Check the chart for other temperatures.'
older(109,'CBF600N · 2006',92,alt=cbf)
older(113,'CBF1000/A · 2006',89,alt=cbf)
add(161,'Africa Twin CRF1100AL / DL · Malaysia, Indonesia and Taiwan · 2019',[365,247],'SG',note=std)
add(163,'CB650R · US and Canada · 2025',[177,113],'SJ',note=gn)
add(174,'Gold Wing GL1800 · 2025',170,'SJ',note=std)
older(181,'CBR1100XX · 2006',96)
add(184,'CBR650R · US and Canada · 2023',[139,77],'SJ',note=gn)
older(192,'CB1300 / S / A / SA',129)
add(203,'NT650V Deauville · Finnish handbook · 2004–05',39,None,'SAE 10W-40','The Finnish handbook lists 10W-40 for year-round use. Check its chart for other viscosities.','',s='SF or SG')
older(204,'NT700V / VA Deauville · European edition',110)
chart(223,'XL1000V Varadero · Montesa Honda edition',102)
older(226,'VT750C · handbook 32MEG630',79)
add(234,'CBR650F · US and Canada · 2018',[129,54],'SG',note=gn)
add(254,'CBR600R3 · 2024',[186,123,124],'SJ',note=std)
add(271,'CB650F · US and Canada · 2018',[131,56],'SG',note=gn)
add(275,'CB750A Hornet · 2025',[185,112],'SJ',note=std)
add(277,'VFR1200F / FD · US and Canada',[136,56],'SG',note=gn,label='energy')
add(297,'NC750SA / SD · Europe · 2016 Spanish handbook',[157,81],'SG',note=std)
add(298,'NT1100 · 2025',[340,247],'SJ',note=std)
chart(307,'XL650V Transalp · handbook 32MCB600',79)
add(324,'CMX1100A / D · US and Canada · 2021',[169,98],'SG',note=gn)
add(331,'XL750 Transalp · 2023',[180,117],'SJ',note=std)
add(344,'VFR1200X Crosstourer · 2012',[129,60],'SG',note=std,label='energy')
older(345,'CB900F Hornet · 919 cc · Honda España · 2006 handbook',93)
older(352,'FJS600 D/A Silver Wing',109,40)
add(359,'X-ADV 750 · ADV750',[162,79],'SG',note=std)
add(361,'VFR800X Crossrunner · 2015 handbook',[134,63],'SG',note=std)
add(380,'CB750 · US and Canada · 2025',[184,112],'SJ',note=gn)
assert set(out)==set(bikes)
print(len(out),Counter(x['grade'] for x in out.values()),Counter(x['spec'] for x in out.values()))
Path('evidence.json').write_text(json.dumps(evidence,indent=2,ensure_ascii=False)+'\n')
Path('../honda.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
