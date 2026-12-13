from review import *
res={n:{'reason':'Tyre specifications could not be confirmed in the available pages.'} for n in bikes}
def p(x):
 if isinstance(x,str):return x
 return str(x[0])+' kPa'+(' ('+str(x[1])+' psi)' if len(x)>1 else '')
def pair(f,r,label='Cold'):return [[label,p(f),p(r)]]
def loads(f,r,R=None,F=None):
 return pair(f,r,'Rider only')+pair(F or f, R or r, 'With passenger')
def t(f='1.5',r='2.0',label='Minimum'):return [[label,str(f)+' mm',str(r)+' mm']]
def add(i,pages,pressures=None,tread=None,wear=None,**kw):
 n=str(i);pdf=bikes[n]['url'].endswith('.pdf')
 v={}
 if pressures:v['p']=pressures
 if tread:v['t']=tread
 if wear:v['wear']=wear
 if pages:
  pglist=list(dict.fromkeys(pages if isinstance(pages,list) else [pages]))
  v['ref']=('PDF' if pdf else 'ManualsLib')+(' pp. ' if len(pglist)>1 else ' p. ')+', '.join(str(k) for k in sorted(pglist))
  v['url']=bikes[n]['url']+('#page=' if pdf else '?page=')+str(pglist[0])+('' if pdf else '#manual')
 if not tread and pressures:v['reason']='No numerical tread limit was confirmed for this model in the available pages.'
 if not pressures and tread:v['reason']='Tyre pressures could not be confirmed in the available pages.'
 v.update(kw)
 res[n]=v
def write():
 print(len(res),sum('p' in v for v in res.values()),sum('t' in v for v in res.values()),sum('wear' in v for v in res.values()))
 Path('../results/honda.json').write_text(json.dumps(res,ensure_ascii=False,indent=2))
a=(175,25);b=(200,29);c=(225,33);d=(250,36);e=(280,41);f=(290,42);g=(150,22)
visible='Replace the tyre immediately if a tread wear indicator becomes visible.'
before='Replace before the centre tread reaches the minimum depth.'
same='Replace when the centre tread reaches the minimum depth.'
usa='US and Canadian edition'
add(9,[13,60,102],loads(a,c),wear=visible)
add(51,[34,35],loads((150,),(200,),(250,)),wear='Replace the tyre when the wear indicator becomes visible.')
add(99,[45,46],loads((175,),(200,),(225,)),t(),before)
add(180,[12,50,94],loads((200,),(225,)),t('0.8','0.8'),visible,scope='NSC50MPD, Spanish edition')
add(275,[185,15,117],loads(d,f),t(),visible)
add(329,[15,16],pair('1.75 bar','2.25 bar'),t(),'Replace before reaching the minimum centre tread depth or the wear bar.')
add(1,[13,102,165],loads(b,c,d),wear=visible)
add(6,[13,74,138],loads(b,c),wear=visible)
add(16,83,loads(b,c),t('0.8','0.8'),same,scope='CBR125R with 80/90-17 front and 100/80-17 rear tyres')
add(21,185,pair(d,f,'Standard'),t(),scope=usa)
add(22,[13,111],loads(a,c))
add(23,[15,93,149],loads(b,c),wear=visible,reason='The handbook gives numerical limits for the SH150 variants only.')
add(28,[228,158],pair(d,f),wear='Check the wear indicators for excessive tread wear.',scope='VFR800/A Interceptor, 2005')
add(30,119,pair(d,f,'Standard'),t(),scope=usa)
add(31,[52,53],pair(d,f),t(),before)
add(36,186,pair(d,f,'Standard'),t(),scope=usa)
add(43,[13,69,109],loads(b,b),wear=visible)
add(49,[26,27],loads(a,b,c),wear=visible)
add(54,[13,92,148],loads(b,c),wear=visible)
add(72,141,pair(b,e,'Standard'),t(),scope=usa)
add(105,[21,22,41],loads(b,b,d),wear=visible)
add(203,None,reason='The linked shop sells a downloadable manual. The tyre tables are unavailable without purchase.')
add(311,None,reason='The linked catalogue offers paid access to the manuals.')
add(297,None,reason='The Honda library link opens a market selector. No model-specific tyre table could be verified.')
add(67,None,reason='The supplied link opens a search. No handbook for this model was verified.')
add(22,[13,66,111],loads(a,c),wear=visible)
add(28,[228,159],pair(d,f),t(),before+' '+visible,scope='VFR800/A Interceptor, 2005')
add(30,119,pair(d,f,'Standard'),t(),scope='US edition')
add(41,[35,36],loads(d,f),t(),before,scope='CB600F with 130/70ZR16 front and 180/55ZR17 rear tyres')
add(70,[134,68,12],loads(b,c),wear=visible)
add(90,184,pair(d,f,'Standard'),t(),scope=usa)
add(93,[197,17,111],pair(b,d,'CRF1000A/D · rider only')+pair(c,e,'CRF1000A II/D II · rider only')+pair(c,e,'With passenger · both versions'),t(label='Minimum · standard tyres')+t('3.0','3.0','Minimum · M+S tyres on ED types'),visible,scope='CRF1000A/D and CRF1000A II/D II',note='The M+S figures apply to ED, II ED, III ED and IV ED versions with M+S tyres.')
add(94,[48,49],loads(d,f),t(),before,scope='CBR900RR Fire Blade, manual 3CMCJ600, 120/70 ZR17 front and 190/50 ZR17 rear')
add(103,231,pair(d,f,'Standard'),t(),scope='CBR1000SP / CBR1000ST')
add(109,[49,50],pair((250,),(290,)),t(),before)
add(112,[21,22],loads(b,b,c),t(),before)
add(113,[42,43],pair(d,f),t(),before)
add(125,147,pair(g,g,'Up to 90 kg (200 lb) load')+pair(g,a,'Up to maximum capacity'),t('3.0','3.0'),scope=usa)
add(133,[37,38],loads(g,g,b),t('3','3'),before)
add(137,180,pair(d,f,'Standard'),t(),scope='CB500F, US and Canadian edition')
add(146,116,pair(b,b,'Standard'),t())
add(149,111,pair(g,g,'Standard'),t('3.0','3.0'))
add(154,180,pair(d,f,'Standard'),t(),scope='CBR500R, US and Canadian edition')
add(157,[118,58],pair(b,b,'Standard'),wear=visible)
add(161,[364,13],loads(c,d,e),t(),scope='CRF1100AL, AL2, AL4, DL, DL2 and DL4')
add(163,177,pair(d,f,'Standard'),t(),scope=usa)
add(174,[262,13,264,265,266],loads(d,e),t())
add(181,[50,51],pair(f,f),t(),before)
add(184,139,pair(d,f,'Standard'),t(),scope=usa)
add(192,[76,77],loads(d,f),t(),before)
add(204,[57,58,21],loads(d,f),t(),before)
add(207,[132,13],loads(b,d),t())
add(223,[52,53],pair(d,e),t(),before)
add(226,[42,43],loads(b,b,d),t(),before)
add(234,129,pair(d,f,'Standard'),t(),scope=usa)
add(240,[158,13],loads(b,c),t())
add(253,[153,89],loads(a,b,d),wear=visible)
add(254,[186,15],loads(d,f),t(),scope='CBR600R3')
add(263,102,loads(a,b,c),wear='Replace when the centre tread on either tyre reaches the wear indicator.')
add(265,[171,13],loads(b,c),t(),scope='ADV350A · FO, III FO, III HK, MA and III SI types')
add(271,131,pair(d,f,'Standard'),t(),scope=usa)
add(277,136,pair(d,f,'Standard'),t(),scope=usa)
add(283,149,pair(b,c,'Standard'),t())
add(288,[98,99],loads(a,(200,28),(225,32)),wear='Check both tyres for excessive tread wear.',scope='C90 with 2.50-17 tyres front and rear',note='Pressure units follow the original handbook, including its rounded psi figures.')
add(297,None,loads((250,),(290,)),t(),visible,scope='NC750SA / NC750SD, Honda España, manual 45MKA6000',ref='PDF pp. 12, 85, 157',url='https://motos.honda.es/wp-content/uploads/manuales/NC750S.pdf#page=157')
add(298,[340,17],loads(d,f),t())
add(307,[41,42],loads(b,b,(225,32)),t(),before)
add(324,169,pair(c,c,'Standard'),t(),scope=usa)
add(326,[46,47],pair((250,),(290,)),t(),before)
add(331,[180,14],loads(c,d,e),t('3.0','3.0'))
add(344,129,pair(d,f,'Standard'),t())
add(345,None,pair((250,),(290,)),t(),before,scope='CB900F, Honda España, 2006, manual 35MCZ640',url='https://motos.honda.es/wp-content/uploads/manuales/CB900F-02-0835MCZ640.pdf#page=49',ref='PDF pp. 49, 50')
add(347,[11,12],pair(b,b,'Up to 90 kg (200 lb) load')+pair(b,b,'Up to maximum capacity'),t(label='Service limit'))
add(349,[114,14],loads(d,d),t())
add(352,[53,54],loads(b,c,d),t(),before)
add(357,38,pair('26 psi','28 psi','Up to 200 lb (90 kg) load')+pair('28 psi','34 psi','Up to 300 lb (135 kg) load'),t(label='Centre tread limit'),scope='1972 CB500, 3.25-19 front and 3.50-18 rear')
add(359,162,pair(d,e,'Standard'),t())
add(361,134,pair(d,f,'Standard'),t())
add(380,184,pair(d,f,'Standard'),t(),scope=usa)
print('missing',[(n,bikes[n]['model']) for n,v in res.items() if 'p' not in v])
add(203,None,pair((250,),(290,)),t(),scope='NT650V 2004–05, Finnish handbook',ref='PDF p. 21',url=Path('203.url').read_text()+'#page=21')
add(311,None,loads((200,),(225,)),t(label='Recommended minimum'),scope='NSR125R JC22, Finnish handbook for the 1994-on series',ref='PDF p. 7',url=Path('311.url').read_text()+'#page=7')
# Keep load conditions exactly as confirmed by the market-specific tyre information labels.
add(103,[231,14],loads(d,f),t(),scope='CBR1000SP / CBR1000ST')
add(283,[149,12],loads(b,c),t())
add(344,[129,12],loads(d,f),t())
add(359,[162,12],loads(d,e),t())
add(361,[134,12],loads(d,f),t())
for n,pnum in [(157,57),(21,119),(30,52),(36,119),(72,77),(90,113),(137,111),(154,111),(163,116),(184,80),(234,58),(271,60),(277,57),(324,102),(380,116),(146,64),(149,51)]:
 assert 'cold' in pg(n,pnum)
 rec=res[str(n)]
 rec['p'][0][0]='Cold'
 reff=rec['ref']
 nums=sorted([int(x) for x in re.findall(r'\d+',reff)]+[pnum])
 rec['ref']='ManualsLib pp. '+', '.join(map(str,nums))
res['94']['note']='Check the exact edition and wheel sizes. The listed year could not be confirmed from the handbook.'
def include(n,pnum):
 rec=res[str(n)]
 nums=sorted(set([int(x) for x in re.findall(r'\d+',rec['ref'])]+[pnum]))
 rec['ref']='ManualsLib pp. '+', '.join(map(str,nums))
for i,j in [(21,120),(30,53),(36,121),(72,78),(90,114),(103,154),(125,80),(137,112),(146,65),(149,52),(154,112),(161,252),(163,117),(184,81),(207,69),(234,59),(240,95),(254,128),(265,108),(271,61),(277,58),(283,85),(298,252),(324,103),(331,122),(344,62),(349,67),(359,84),(361,68),(380,117)]:
 text=(pg(i,j) or ix(i,j)).replace('\n',' ')
 assert re.search(r'visible, replace the t[yi]res immediately',text,re.I)
 res[str(i)]['wear']=visible
 include(i,j)
include(125,79)
include(161,3)
res['161']['scope']='CRF1100AL / DL series, handbook for Malaysia, Indonesia and Taiwan'
include(94,128)
include(94,129)
res['94']['scope']='CBR900RR Fire Blade, 929 cc, manual 3CMCJ600'
res['94']['note']='The handbook lists 120/70 ZR17 front and 190/50 ZR17 rear tyres. Check your model carefully because the listed year is unconfirmed.'
for n,v in res.items():
 assert set(v).issubset({'p','t','wear','scope','ref','url','note','reason'})
 if 'p' in v or 't' in v or 'wear' in v:assert 'ref' in v and v['url'].startswith('https://')
 if not v.get('p') or not v.get('t'):assert v.get('reason')
 for field in ('p','t'):
  for row in v.get(field,[]):assert len(row)==3 and all(isinstance(t,str) and t and '\n' not in t for t in row)
assert len(res)==75
include(174,172)
include(174,173)
res['174']['wear']=visible
res['174']['note']='Check cold tyres with a separate gauge. The display can lag behind the actual pressure.'
res['67']['reason']='The link opens a search. No Honda handbook with tyre specifications for the Dylan 125 could be verified.'
write()
