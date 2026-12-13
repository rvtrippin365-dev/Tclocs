from mine import *
from alternates import aurls
d={}
for i,b in mine.items():
 reason='The directory links to a search. A matching manual could not be verified.' if b['type']=='Model search' else 'The listing offers the manual for sale. No matching tyre table could be verified.'
 d[i]={'reason':reason}
def add(i,scope,p,pages,t=None,wear='',note='',url=None,reason='',ml=False):
 url=url or mine[i]['url']
 if not '#' in url:url+='#page='+re.search(r'\d+',pages)[0]
 d[i]={k:v for k,v in dict(scope=scope,p=p,t=t,wear=wear,note=note,ref=('ManualsLib ' if ml else 'PDF ')+pages,url=url,reason=reason or ('' if t else 'No numeric tread limit was verified.')).items() if v}
def rows(a,b,c,d,u='bar'):
 return [[l,x+' '+u,y+' '+u]for l,x,y in [('Rider only',a,b),('With passenger',c,d)]]
def both(label,v):return [[label,v,v]]
indicator='Replace the tyre as soon as the tread wear indicators become visible.'
for i in (79,318):
 add(i,'Vivacity '+('50' if i==79 else '100')+' · 120/70-12 front, 130/70-12 rear',[['Cold','1.3 bar','1.6 bar']],'p. 13',url=aurls[79],note='Danish owner’s handbook for the 50 and 100. Check both tyre sizes.')
add(108,'Superlight 125-2G · 110/90-16 front, 130/90-15 rear',[['Cold','230 kPa','225 kPa']],'p. 14',note='Use only with the 125-2G handbook. Other Superlight editions specify different pressures.')
add(139,'Ludix 50 · Danish owner’s handbook',[[l,a+' bar',b+' bar'] for l,a,b in [('10 Base','1.8','2.0'),('10 L','2.0','2.2'),('Off-road','1.3','1.6'),('Blaster / Sport','1.7','2.0'),('14 Base / 14 L','1.8','2.0')]],'p. 11',url=aurls[139])
add(188,'Senda 50 · Nordic handbook, 2006',[[l,a+' kPa',b+' kPa']for l,a,b in [('R / X-Treme R / DRD Racing R · solo','100','120'),('R / X-Treme R / DRD Racing R · two up','110','130'),('SM / X-Treme SM / DRD Racing SM · solo','170','200'),('SM / X-Treme SM / DRD Racing SM · two up','180','220'),('Black DRD Edition · solo','170','200'),('Black DRD Edition · two up','180','210')]],'pp. 52–53',[['Replace at or below','1.6 mm','—']],note='Other editions give different pressures. Confirm the variant and manual before use.',url=aurls[188],reason='The Danish and Swedish text specifies a threshold for the front tyre only.')
add(200,'Primavera S 125 · 125/150 handbook',rows('1.8','2.0','1.8','2.2'),'pp. 68–69, 100',wear=indicator)
d[206]={'reason':'The linked manual covers the CPx. Its tyre figures could not be confirmed for the CPA.'}
add(210,'Tweet 125 E5',rows('1.75','2.0','2.0','2.25'),'p. 24',wear='Have the tyre replaced when the tread reaches the wear indicator marked B.')
add(213,'LML Star 4T',rows('1.4','1.6','1.4','2.0'),'p. 6')
add(218,'2025 Scout Classic, Bobber, Super Scout, Sport Scout and 101 Scout',[['Cold · both load bands','36 psi (248 kPa)','40 psi (276 kPa)']],'pp. 144–145',both('Replace below','1.6 mm'),wear='Measure near the centre of each tyre. The wear bars appear at around 1/16 inch.')
add(246,'Echo 50 E4 · 3.50-10 tyres',rows('1.75','2.00','2.00','2.25','kg/cm²'),'p. 31',both('Recommended minimum','2.0 mm'),wear='Measure at the centre and check the wear marks.',url=aurls[246]+'?page=31#manual',ml=True,note='Check the exact model. This source does not establish figures for the Echo Plus.')
add(294,'Superlight 125 4T · multilingual handbook',rows('2.00','2.00','2.00','2.25'),'pp. 28, 94, 160',both('Tread limit','1.6 mm'),note='The Italian and Spanish tables agree on 1.6 mm for both tyres. The English table prints a pressure unit for front depth. Check your edition before use.')
add(302,'TKR / Trekker 50 · 2009 Danish handbook',[['Cold','1.3 bar','1.6 bar']],'pp. 3, 10',wear='Have the tyre replaced when the tread reaches the wear indicator marked B.')
for i,title,n in [(306,'2023 RR 300 2T Standard and Race',77),(391,'2026 Xtrainer 300 2T',63)]:
 add(i,title,[['Road','1.5 bar','1.8 bar'],['Off-road','1 bar','1 bar']],'pp. 11, '+str(n))
d[310]={'reason':'The manual identifies the BT49QT-9. Coverage of the BT49QT-9D variant could not be confirmed.'}
add(369,'Gilera Stalker 50 · owner’s manual',[['Standard','1.2 bar','1.7 bar'],['Rider and luggage','1.2 bar','2 bar']],'pp. 20, 30',wear=indicator,url=aurls[3691]+'?page=30#manual',ml=True)
add(375,'Medley ABS Sport 125 · edition 02_01/2021',rows('2.2','2.4','2.2','2.6'),'pp. 76–77, 115',wear=indicator)
add(382,'2023 Evo 2T 300 · trials tyres 2.75-21 / 4.00-18',[['Trials setup','0.4–0.5 bar','0.3–0.4 bar']],'pp. 11, 52',note='Trials motorcycle with the listed tyre sizes. Confirm suitability for your riding conditions with Beta.')
add(385,'XS125-K',rows('1.75','2.00','1.75','2.25','kg/cm²'),'pp. 17, 22, 32',wear=indicator)
d[390]={'reason':'The manual listing was inaccessible. The 180 VXR specification could not be verified.'}
add(400,'X9 125 4T 4V · 125/180 manual update',[['Cold · standard','2.1 bar','2.3 bar'],['Rider and luggage','2.1 bar','2.5 bar']],'p. 28',note='For the 125 cc update with a 140/60-14 rear tyre. The earlier 249 cc table covers a different bike.')
Path('results/personal.json').write_text(json.dumps(d,ensure_ascii=False,indent=1))
print(len(d),sum(bool(v.get('p')) for v in d.values()))

