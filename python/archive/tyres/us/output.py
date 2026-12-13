from get import *
res={}
def put(ids,**d):
 for i in ids:
  assert i not in res
  res[i]=d
def hd(ids,front,solo,pillion,scope=''):
 put(ids,p=[['Cold • rider only',front,solo],['Cold • with passenger',front,pillion]],
     t=[['Replace immediately at','1 mm','1 mm']],wear='Replace before the wear bars appear. Replace immediately if they are visible.',
     ref='Specifications, Tire Pressures and Tire Replacement',**({'scope':scope} if scope else {}))
hd([19,27],'30 psi (206 kPa)','36 psi (248 kPa)','40 psi (275 kPa)')
hd([115,256],'36 psi (248 kPa)','36 psi (248 kPa)','40 psi (276 kPa)')
hd([117],'36 psi (248 kPa)','38 psi (262 kPa)','40 psi (276 kPa)','2006 VRSCA, VRSCD and VRSCR')
hd([124,237,300],'30 psi (206 kPa)','36 psi (248 kPa)','40 psi (275 kPa)','2009 Dyna excluding FXDF')
hd([129],'36 psi (248 kPa)','36 psi (248 kPa)','40 psi (275 kPa)','2009 Dyna FXDF only')
for ids,pr in (([59,177],'42 psi (290 kPa)'),([110,222,339,191],'40 psi (276 kPa)')):
 put(ids,p=[['Cold • ambient ≤20 °C','36 psi (248 kPa)',pr]],
     t=[['Replace immediately at','1 mm','1 mm']],wear='Replace before the wear bars appear. Replace immediately if they are visible.',
     note='Above 20 °C or after riding, use the temperature adjustments in Table 2. Recheck cold after at least two hours.',
     ref='Checking Tire Pressure and Inspecting Tires, Tables 1–2 and Inspecting Tires')
put([171],p=[['Cold • up to 97.5 kg load','225 kPa (32 psi)','250 kPa (36 psi)'],['Cold • 97.5–181 kg load','225 kPa (32 psi)','280 kPa (41 psi)']],
 t=[['Minimum • under 130 km/h','1 mm','2 mm'],['Minimum • over 130 km/h','1 mm','3 mm']],note='Load includes rider, passenger, baggage and accessories.',ref='PDF p. 52 (printed pp. 104–105)')
def write():
 Path('results/us.json').write_text(json.dumps(res,ensure_ascii=False,indent=2))
 print('Entries',len(res))
common_t=[['Minimum • under 130 km/h','1 mm','2 mm'],['Minimum • over 130 km/h','1 mm','3 mm']]
public={int(l.split()[0]):l.split()[1] for l in Path('us/k.log').read_text().splitlines() if 'https:' in l and l.split()[0] not in ('403','200')}
def owner(x):return 'https://pws.ktivs.net/dispeBook?file='+x+'&lang_code=EN'
def k(i,pp,front,rear,part=None,scope='',note=''):
 url=owner(part) if part else public[i]
 put([i],p=[['Cold',front,rear]],t=common_t,url=url,ref=('Printed pp. ' if '–' in pp else 'Printed p. ')+pp+' • Wheels',**({'scope':scope} if scope else {}),**({'note':note} if note else {}))
for i,pp in [(32,'166–167'),(46,'153–154'),(56,'154–155'),(120,'152–153'),(126,'189–190'),(132,'199–200'),(160,'195–196'),(368,'142–143')]:
 k(i,pp,'250 kPa (36 psi)','290 kPa (42 psi)')
for i,pp in [(61,'122–123'),(116,'132–133'),(159,'156–157'),(166,'127–128'),(170,'156–157')]:
 k(i,pp,'225 kPa (32 psi)','250 kPa (36 psi)')
k(74,'172–173','290 kPa (42 psi)','290 kPa (42 psi)')
k(199,'147','290 kPa (42 psi)','290 kPa (42 psi)')
k(383,'134–135','250 kPa (36 psi)','250 kPa (36 psi)')
k(242,'125–126','250 kPa (36 psi)','290 kPa (41 psi)')
k(62,'140','250 kPa (36 psi)','290 kPa (41 psi)','99987-1214','Z1000 ZR1000A • US 2004, handbook 99987-1214')
k(63,'110','250 kPa (36 psi)','290 kPa (41 psi)','99986-1199','Z750 ZR750-J1H • handbook 99986-1199')
k(327,'119–120','200 kPa (28 psi)','225 kPa (32 psi)','99976-0199','Z125 BR125K • European handbook 99976-0199')
k(358,'107–108','200 kPa (28 psi)','225 kPa (32 psi)','99976-0201','Ninja 125 BX125A • European handbook 99976-0201')
k(342,'200–201','290 kPa (42 psi)','290 kPa (42 psi)','99987-1515','Concours 14 and 14 ABS • US 2008, handbook 99987-1515')
put([259],p=[['Cold • up to 97.5 kg load','280 kPa (40 psi)','200 kPa (28 psi)'],['Cold • 97.5–180 kg load','280 kPa (40 psi)','225 kPa (32 psi)']],t=common_t,ref='Printed pp. 117–120 • Wheels',scope='Vulcan 900 Custom, VN900F • US 2024',url=public[259],note='Load includes rider, passenger, baggage and accessories.')
put([371],p=[['Cold','200 kPa','225 kPa']],t=common_t,ref='PDF p. 132 (printed p. 130)',url='https://www.2ri.de/Files/1/Kawasaki_Ninja_250R_2009_53954.pdf#page=132',scope='Ninja 250R EX250KA • German edition, April 2009')
put([53],p=[['Cold • up to 182 kg load','250 kPa (36 psi)','290 kPa (41 psi)']],t=[['Service limit • up to 130 km/h','1 mm','2 mm'],['Service limit • over 130 km/h','1 mm','3 mm'],['Dunlop standard depth','4.0 mm','5.4 mm'],['Michelin standard depth','3.8 mm','5.6 mm']],scope='Ninja ZX-6R ZX600-J1 only • service manual',ref='PDF pp. 14, 176 (sections 1-5 and 9-3)',url='https://www.2ri.de/Files/1/Kawasaki_Ninja_ZX-6R_2002.pdf#page=176',note='Germany has a 1.6 mm front service limit in this manual. Standard depths refer to Dunlop D207F/D207 and Michelin Pilot Sport M. The listing names other variants. Verify the model code first.')
put([77],p=[['Cold • up to 150 kg load','225 kPa (33 psi)','250 kPa (36 psi)'],['Cold • 150–210 kg load','225 kPa (33 psi)','290 kPa (42 psi)']],t=common_t,scope='Versys 650 KLE650H • US 2024',url=owner('99803-0404'),ref='Printed pp. 167–168 • Wheels')
assert set(res)=={b['id']for b in bikes if b['make'] in ('Kawasaki','Harley-Davidson')}
write()
