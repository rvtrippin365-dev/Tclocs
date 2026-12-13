from jobs import *
ya={b['id']:b for b in bikes if b['make']=='Yamaha'}
result={}
def psi(v):
 if isinstance(v,str):return v
 val,imp=v
 return (str(val)+' kPa')+(' ('+str(imp)+' psi)' if imp else '')
def record(i,ref,p=None,t=None,wear=None,scope=None,note=None,reason=None,src=None,url=None):
 if isinstance(ref,(int,list,tuple)):
  ns=[ref] if isinstance(ref,int) else list(ref)
  ref='ManualsLib '+('p. ' if len(ns)==1 else 'pp. ')+', '.join(map(str,ns))
  url=mlbikes[src or i]['url'].split('?')[0]+'?page='+str(ns[0])+'#manual'
 if p:p=[[kind,psi(front),psi(rear)] for kind,front,rear in p]
 if t and isinstance(t,(float,int)):t=[['Minimum',f'{t} mm',f'{t} mm']]
 result[i]={k:v for k,v in locals().items() if k in ['ref','p','t','wear','scope','note','reason','url'] and v}
def save():
 if 3 in result:result[336]=result[3]
 print('completed rows:',len(result),'missing ids:',sorted(set(ya)-set(result)))
 print('P count:',sum('p' in v for v in result.values()),'T count:',sum('t' in v for v in result.values()))
 allrows={str(i):result.get(i,{'reason':'Tyre specifications could not yet be confirmed from the linked manual.'}) for i in ya}
 Path('results/yamaha.json').write_text(json.dumps(allrows,indent=2,ensure_ascii=False))
def one(f,r): return [('Cold',f,r)]
def seats(f1,r1,f2,r2):return [('Cold, 1 person',f1,r1),('Cold, 2 people',f2,r2)]
def load(m,b,f1,r1,f2,r2):return [(f'Cold, 0–{m} kg',f1,r1),(f'Cold, {m}–{b} kg',f2,r2)]
loadnote='Load includes rider, passenger, luggage and accessories.'
replace='Replace the tyre as soon as the centre tread reaches the specified minimum.'
indicator='Replace the tyre immediately if a wear indicator shows.'
p175=(175,25);p200=(200,29);p225=(225,33);p250=(250,36);p290=(290,42)
record(76,'PDF p. 51',load(83,167,p175,p200,p175,p250),1.6,replace,note=loadnote)
record(168,'PDF pp. 41–42',load(90,163,p175,(200,28),p175,(225,32)),1.6,replace,note=loadnote+' Rear psi figures are printed as 28 and 32 in this edition.')
record(194,'PDF pp. 48–49',[('Cold, 0–90 kg',p175,p200),('Cold, 90 kg to maximum',p175,p225)],1.6,replace,scope='CS50, CS50M and CS50Z',note='Maximum total load is 169 kg for CS50 and CS50M or 166 kg for CS50Z. '+loadnote)
record(44,'PDF pp. 53–54',load(90,180,(150,None),(150,None),(150,None),(170,None)),1.6,replace,scope='YQ50 and YQ50L, manual 5WJ-F8199-E0',url=ya[231]['url'],note=loadnote)
record(250,'PDF pp. 52–53',seats(p175,p200,p175,p225)+[('Cold, maximum load (171 kg)',p175,p250)],1.6,replace,note=loadnote)
record(81,'CarManualsOnline pp. 77–78',seats(p225,p250,p250,p290),1.6,replace,url='https://www.carmanualsonline.info/yamaha-tracer-900-2018-owners-manual/8')
# more models
record(3,61,seats((150,22),p250,(150,22),p250),1.6,replace)
record(5,[47,48],load(90,198,p175,p200,p175,(280,41)),1.6,replace,'YBR125ED',loadnote)
record(8,100,one(p250,p290),1.0,indicator,'US edition, YZFR1R1, YZFR1R1C, YZFR1MR and YZFR1MRC')
record(10,[61,62],seats(p200,(220,32),p200,(220,32)),1.6,replace)
record(15,[76,77],one(p250,p290),1.0,indicator,'US edition, YZFR6J and YZFR6JC')
record(25,70,one(p225,p250),1.0,indicator,'US edition, MT07P and MT07PC')
record(34,[108,109],seats(p250,p290,p250,p290),1.5,replace,'MTN890R')
record(38,59,load(90,180,(180,26),p200,(180,26),p225),1.6,replace,note=loadnote)
high=('Cold, high speed',p225,p250)
high2=('Cold, high speed',p250,p290)
record(47,[61,62],[('Cold, 0–90 kg',p225,p250),('Cold, FZ6-NAHG 90–191 kg',p250,p290),('Cold, FZ6-NHG 90–196 kg',p250,p290),high],1.6,replace,'FZ6-NHG and FZ6-NAHG',loadnote)
record(73,[55,56],load(90,203,p250,p250,p250,p290)+[high2],1.0,indicator,'XJR1300T',loadnote)
record(82,[44,45],load(90,178,(150,21.8),(175,25.4),(175,25.4),(200,28.9)),1.6,replace,'DT125R only',loadnote)
record(83,[90,91],seats(p250,p290,p250,p290),1.6,replace,'FJR1300-AE')
record(92,[92,93],one(p250,p290),1.0,indicator,'US edition, MT10P and MT10PC')
record(100,66,[('Cold, 0–90 kg',p225,p250),('Cold, XJ6F 90–185 kg',p250,p290),('Cold, XJ6FA 90–180 kg',p250,p290),high],1.6,replace,'XJ6F and XJ6FA',loadnote)
record(106,87,one((220,32),p250),1.0,replace,'XTZ07AS, Canadian edition')
record(131,[74,75],[('Cold, up to 90 kg',p250,(270,39)),('Cold, 90 kg to maximum',p250,p290),high2],1.0,indicator,'US edition, FZS1000N and FZS1000NC','Maximum total load is 189 kg for FZS1000 or 188 kg for FZS1000C. '+loadnote)
record(143,[64,65],seats(p225,p250,p225,p250),1.6,replace,'MTT690 and MTT690-U')
record(144,[75,76],[('Cold, up to 90 kg',p250,(270,39)),('Cold, 90 kg to maximum',p250,p290),high2],1.0,indicator,'US edition, FZS1000R, FZS1000RC, FZS1000SR and FZS1000SRC','Maximum total load is 189 kg for FZS1000 and FZS1000S or 188 kg for FZS1000C and FZS1000SC. '+loadnote)
record(175,124,seats(p250,p290,p250,p290),1.6,replace)
record(190,52,load(90,185,p200,p200,p200,p225),1.6,replace,'WR125R and WR125X, December 2008 edition',loadnote)
record(209,[66,67],[('Cold, 0–90 kg',(190,28),(220,32)),('Cold, 90 kg to maximum',(210,30),p250)],1.6,replace,note='Maximum load is 182 kg for YP125R, 179 kg for YP125RA, 180.5 kg for Sport and 171.8 kg for RA Business. '+loadnote)
record(232,56,seats((180,26),p200,(180,26),p225),1.6,replace,'MTM125-C')
record(238,82,load(90,221,p250,p290,p250,p290),1.0,indicator,'US edition, XSR900N and XSR900NC',loadnote)
record(244,65,seats(p225,p250,p225,p250),1.0,indicator,'MTM690')
record(264,60,load(90,160,p200,p250,p200,p250),1.6,replace,'MTN320-A',loadnote)
record(278,77,load(90,195,p225,p250,p225,(280,41)),1.0,indicator,'US edition, XP500G',loadnote)
record(295,58,load(90,203,p225,p250,p225,p290)+[high],1.6,replace,'TDM900, July 2003 edition',loadnote)
record(312,[51,52],load(90,198,p225,p225,p225,p250),1.6,replace,'XVS650A, August 2003 edition',loadnote)
record(328,53,[('Cold, up to 90 kg',(175,None),(200,None)),('Cold, 90 kg to maximum',(175,None),(225,None))],.8,'Replace worn or damaged tyres.','CS50 and CS50Z, 2002 service manual','Maximum total load is 161.5 kg for CS50 or 158.3 kg for CS50Z. '+loadnote+' Check local minimum tread requirements.')
record(340,52,load(90,156,p175,p200,p175,p200),1.0,replace,note=loadnote)
record(346,[55,56],load(90,186,(210,30),(210,30),(220,32),(230,33)),1.0,indicator,'XT660X only, January 2004 edition',loadnote)
record(362,61,seats(p175,p200,p175,p200),1.0,replace)
record(365,68,seats((150,22),(170,25),(150,22),(170,25)),1.6,replace,'WR125-A only, 2026 edition')
record(367,[77,51],load(90,210,p225,p250,p225,p250),1.6,replace,'XVS950A, September 2008 edition',loadnote)
record(370,[63,64],load(90,200,p200,p225,p225,p250),1.0,indicator,'XVS1100A only. The AA variant has separate settings on p. 66.',loadnote)
for i,model in [(392,'XT125X(V)'),(395,'XT125R(V)')]:
 record(i,[73,17,26,27,74],load(90,178,(180,26.1),(190,27.6),(200,'29.0'),(210,30.5)),wear='Replace a tyre immediately if the tread shows signs of wear.',scope=model+', 2006 Yamaha service manual',note=loadnote,reason='The manual gives conflicting minimum depths on pages 17 and 73. Confirm the limit with Yamaha.',src=395)
record(394,[112,113],load(90,190,(210,30),(230,33),(230,33),p250)+[('Cold, high speed',(210,30),(230,33))],1.6,'Replace tyres as soon as they reach the wear limit.',note=loadnote+' Road settings only.')
record(399,24,seats((150,22),p200,(150,22),p200),scope='LCG125 and LCG125D, 2022 Yamaha India supplement',reason='No tread limit was found in the available pages of this supplement.')
record(88,'ManualsLib pp. 49–50',load(90,170,(175,26),p200,p200,p225),1.6,replace,'Cygnus X NXC125, 5ML-F8199-E0','Use the linked NXC125 tyre reference. The directory PDF is for XC125. '+loadnote,url='https://www.manualslib.com/manual/597213/Yamaha-Cygnus-X-Nxc125.html?page=49#manual')
record(231,'ManualsLib pp. 19, 68–69',seats((150,None),(150,None),(150,None),(150,None)),[['Wear limit','0.8 mm','0.8 mm']],'Replace the tyre as soon as it reaches the wear limit.','YQ100, 2000 service manual 5ME1-AE1','The directory PDF covers the YQ50. Use the YQ100 reference here and check local tread requirements.',url='https://www.manualslib.com/manual/859169/Yamaha-Mbk-Yq100.html?page=19#manual')
record(80,'ManualsLib supplement pp. 3, 10 and base manual 5DM1-AE1 p. 97',[('0–90 kg',(225,None),(250,None)),('90–187 kg',(225,None),(290,None)),('High speed',(225,None),(290,None))],1.6,'Replace a tyre immediately at the wear limit.','FZS600 5DM7, 5DM8 and 5DM9','Pressures follow the 2000 supplement, which supersedes the base manual. '+loadnote,url=mlbikes[80]['url']+'?page=10#manual')
for i,scope in [(258,'WR250FP'),(284,'WR450FP')]:
 record(i,[87,11,45],[('Cold, off-road only',(100,15),(100,15))],scope=scope+', off-road only',note='This handbook covers off-road use only. These pressures do not apply to road riding.',reason='No numeric tread limit was found in the available tyre checks.')
record(333,[46,64],load(90,235,(190,27.02),(220,31.29),(210,29.86),(250,35.55)),1.6,replace,'YP250R, handbook 1C0-F8199-E1','The listed psi figures follow this edition exactly. '+loadnote)
for i,n in [(76,51),(168,41),(194,48),(250,52),(44,53)]:
 result[i]['url']=result[i].get('url',ya[i]['url'])+'#page='+str(n)
save()
