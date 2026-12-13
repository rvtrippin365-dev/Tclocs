from fetch import *
from summary import pages
out={}
S='API SG or higher · JASO MA'
E='API SE or higher'
F='API SF or SG'
old='API SF or SG, or API SH or SJ with JASO MA'
q='SAE 10W-40'
eco='Avoid oils labelled “Energy Conserving”.'
eco2='Avoid oils labelled “Energy Conserving” or “Resource Conserving”.'
alt='If unavailable, select an alternative from the manual’s temperature chart.'
ya='Avoid additives, diesel ratings of CD or higher and “Energy Conserving II” or higher.'
temp='Choose a grade from the manual’s temperature chart.'
def add(i,n,sp,nt='',grade=q,scope=None,more='',url=None,rf=None):
 if not scope:scope=t[i].get('scope',bikes[i]['edition'])
 if not url:url=urls[i]+'?page='+str(n)+'#manual'
 if not rf:rf='ManualsLib '+('pp. ' if more else 'p. ')+str(n)+more
 assert i not in out
 out[i]={'grade':grade,'spec':sp,'scope':scope,'url':url,'ref':rf}
 if nt:out[i]['note']=nt
def su(i,n,sp=F,nt=alt,**kw):add(i,n,sp,nt,**kw)
su(7,148,'API SJ, SL, SM or SN · JASO MA (MA1 or MA2)','Suzuki specifies ECSTAR R9000 or an equivalent meeting these standards. Do not mix oils. '+eco2+' See the chart for alternatives. Only API SJ or SL applies to 10W-30.',more='–149')
su(11,8)
su(13,18)
su(24,549,nt='')
su(48,30)
su(52,370,nt='')
su(57,16,old,eco+' '+alt,more='–17')
su(58,16,'API SF/SG or SH/SJ with JASO MA',scope='GSF650 series · 2007–2008')
su(68,58,'API SG, SH, SJ or SL · JASO MA',eco2+' '+alt,more='–59')
su(85,337,nt='',scope='GSF1200K1 · 2001')
su(111,15)
su(122,20,old,eco+' '+alt,more='–21')
su(156,11,old,eco+' '+alt,more='–12')
su(195,14,scope='SV1000S · 2003')
su(215,16,'API SF/SG or SH/SJ with JASO MA',scope='GSX650FK8 · 2008, combined GSF650 and GSX650F service manual',more=', 22',url=urls[58]+'?page=16#manual')
su(287,12)
su(290,44,S,eco2+' '+alt,more='–45')
su(291,46,S,eco2+' '+alt,url=t[291]['url'].split('#')[0]+'#page=46',rf='PDF pp. 46–47')
su(320,16,old,eco+' '+alt,more='–17')
su(337,17,'API SH, SJ or SL · JASO MA','The Brazilian handbook recommends semi-synthetic Motul 5100 or fully synthetic Motul 7100. '+eco,url=urls[337]+'#page=17',rf='PDF pp. 17–18',scope='GSX-S750 · Brazilian handbook')
su(388,12,'API SF/SG or SH/SJ with JASO MA',scope='GSR600K6 · 2006')
def ym(i,n,c,sp=S,nt='',gr=q,**kw):
 add(i,n,sp,(nt+' '+ya).strip(),gr,more=', '+str(c),**kw)
syn='Fully synthetic.'
sg='SAE 10W-40 or SAE 15W-50'
ym(8,127,95,nt=syn,gr=sg)
ym(15,103,72,nt=temp)
ym(25,96,65,nt=temp)
ym(34,135,103)
ym(47,90,'54–55',nt=temp)
ym(73,82,52,E,temp)
ym(80,23,76,'API SE or higher · ACEA G4 or G5',temp,scope='FZS600 · 2000 supplement, base service manual 5DM1-AE1 (1998)')
ym(81,105,72,scope='Tracer 900 · 2018',url=t[81]['url'][:-1]+'11',rf='CarManualsOnline pp. 105, 72')
ym(83,114,83)
ym(92,117,85,nt=syn,gr=sg)
ym(100,95,59,nt=temp)
ym(106,112,80,nt=temp)
add(131,106,E,temp+' Avoid friction modifiers, chemical additives, diesel ratings above CD and “Energy Conserving II” or higher.',more=', 65')
ym(143,89,60)
ym(144,107,66,E,temp,'SAE 10W-30 or SAE 20W-40')
ym(175,150,120)
ym(238,107,76,nt=temp)
ym(244,90,60)
ym(278,103,72,nt=temp)
ym(295,86,51,E,temp)
ym(312,77,46,E,temp)
ym(346,82,49,E,temp)
ym(367,76,48,nt=temp)
ym(370,89,59,nt=temp,scope='XVS1100A and XVS1100AA · 2011')
ym(394,26,95,nt=temp,scope='XT660Z · 2008, European model 11D1')
ym(401,90,55,E,temp)
def chart(i,grades,description):
 x=out[i]
 assert x['note'].startswith(temp)
 x['note']=x['note'].replace(temp,description+' Check the ambient temperature chart for '+grades+'.')
for i in [15,25,106,238,278]:
 chart(i,'10W-50, 15W-40, 20W-40 or 20W-50','10W-40 is one option for −10 to 40 °C.')
for i in [73,131,295,312,346,394,401]:
 chart(i,'10W-30, 15W-40, 20W-40 or 20W-50','10W-40 is one option for about −10 to 45 °C.')
for i in [100,367,370]:
 chart(i,'10W-30, 10W-50, 15W-40, 20W-40 or 20W-50','10W-40 is one option for −10 to 40 °C.')
chart(47,'10W-30, 15W-40, 20W-40 or 20W-50','10W-40 is one option for −10 to 40 °C.')
chart(80,'10W-30, 20W-40 or 20W-50','10W-40 is one of four grades on p. 23.')
out[143]['note']='The chart shows 10W-40 for −10 to 40 °C. '+ya
out[144]['note']='The chart shows about −10 to 35 °C for 10W-30 and 5 to 45 °C for 20W-40. '+ya
out[367]['note']=out[367]['note'].replace(ya,'See the clutch warning on additives, diesel CD and “Energy Conserving II” on p. 48.')
assert set(bikes)==set(out),set(bikes)-set(out)
Path('../japan.json').write_text(json.dumps(out,indent=2,ensure_ascii=False,sort_keys=True))
print('completed',len(out))
