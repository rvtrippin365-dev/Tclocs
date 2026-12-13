from lib import *
db={i:{'reason':'Tyre specifications could not be confirmed in the available manual pages.'} for i in bikes}
def put(i,refs,p=None,t=None,scope=None,wear=None,note=None,url=None,reason=None):
 assert i in db
 if isinstance(refs,str):ref=refs
 else:
  if type(refs)==int: refs=[refs]
  ref='PDF p'+('p' if len(refs)>1 else '')+'. '+', '.join(map(str,refs))
  url=(url or bikes[i]['url'])+'#page='+str(refs[-1])
 db[i]={k:v for k,v in locals().copy().items() if k in ['p','t','scope','wear','note','url','ref','reason'] and v}
def ml(i,refs,p=None,t=None,**kw):
 if type(refs)==int: refs=[refs]
 ref='ManualsLib p'+('p' if len(refs)>1 else '')+'. '+', '.join(map(str,refs))
 url=kw.pop('url',bikes[i]['url'])+'?page='+str(refs[0])+'#manual'
 put(i,ref,p,t,url=url,**kw)
def save():
 for i,r in db.items():
  assert (r.get('ref') and r.get('p') and (r.get('t') or r.get('wear'))) or r.get('reason'),i
  for k in ['p','t']:
   for row in r.get(k,[]): assert len(row)==3 and all(isinstance(s,str) and s for s in row)
 out=Path('../results/brit.json')
 tmp=Path('out.json')
 tmp.write_text(json.dumps(db,indent=2,ensure_ascii=False))
 tmp.replace(out)
 print(collections.Counter((bool(d.get('p')),bool(d.get('t')),bool(d.get('wear'))) for d in db.values()))
 print('Remaining',*[i for i,d in db.items() if 'reason'in d])
def trp(f,fp,r,rp,cond='Cold'):
 return [cond,f'{f} bar ({fp} psi)',f'{r} bar ({rp} psi)']
trt=[['Minimum under 80 mph (130 km/h)','2 mm','2 mm'],['Minimum over 80 mph (130 km/h)','2 mm','3 mm']]
trw='Triumph recommends replacing tyres before they reach the minimum depth.'
for i,ref,pres,scope in [
 (4,[175,176,201,205,209],trp(2.34,34,2.9,42),'Street Triple RS, S (660 cc), R and R LRH'),
 (26,[169,170,198],trp(2.5,36,2.9,42),'Tiger 800 XR and XC ranges'),
 (45,[136,163,171],trp(2.2,32,2.5,36),'Bonneville T100 and T100 Bud Ekins'),
 (89,[136,163,167,171],trp(2.2,32,2.5,36),'T120, Ace, Diamond and Bud Ekins'),
 (136,[136,183],trp(2.2,32,2.5,36),'Street Twin 900 cc'),
 (183,[136,179],trp(2.5,36,2.9,42),'Speed Twin 1200 cc'),
 (225,[136,175],trp(2.1,30,2.5,36),'Street Scrambler 900 cc'),
 (276,[136,187],trp(2.5,36,2.5,36),'Thruxton RS 1200 cc'),
 (98,[128,129,154],trp(2.35,34,'2.90',42),'Speed Triple S and RS, 1050 cc'),
 (118,[128,129,154],trp(2.35,34,'2.90',42),'Speed Triple S and RS, 1050 cc'),
 (114,[156,157,182],trp(2.2,32,2.7,39),'Explorer XR and XC ranges, handbook 3851524-EN'),
 (119,[196,225],trp(2.2,32,2.7,39),'Tiger 1200 XR, XRX, XRX-LRH, XCX, XRT and XCA'),
 (127,[103,104,132],trp(2.3,33,2.5,36),'Bonneville Speedmaster'),
 (205,[86,87,107],trp(2.48,36,2.62,38),'Thunderbird'),
 (212,[145,146,169],trp(2.5,36,2.9,42),'Scrambler 1200 XC and XE'),
 (236,[195,196,252],trp(2.28,33,2.48,36),'Tiger Sport 660 cc only'),
 (252,[115,140],trp(2.34,34,'2.90',42),'Tiger Sport 1050 cc'),
 (289,[144,169],trp(2.9,42,2.9,42),'Rocket 3 R and GT'),
 (360,[96,120],['Cold','36 psi (2.5 bar)','42 psi (2.9 bar)'],'Sprint GT 1050 cc')
]:put(i,ref,[pres],trt,scope,wear=trw)
put(50,[156,187,193],[trp(2.48,36,2.89,42,'Tiger 900 and GT range, cold'),trp(2.34,34,2.89,42,'Rally and Rally Pro, cold')],trt,wear=trw)
put(257,24,[['Cold','2.5 kg/cm²','2.9 kg/cm²']],[['Minimum up to 80 mph (130 km/h)','2.0 mm','2.0 mm'],['Minimum over 80 mph (130 km/h)','2.0 mm','3.0 mm']],'Tiger 955 cc, service manual 3857017 issue 1')
put(86,61,[['Solo','1.75 kg/cm² (25 psi)','2.25 kg/cm² (32 psi)'],['With passenger','1.89 kg/cm² (27 psi)','2.39 kg/cm² (34 psi)']],wear='Replace tyres when the tread reaches the wear indicator or shows uneven wear, cuts or sidewall damage.',reason='No numeric tread limit was found on the inspection page.')
ret=[['Minimum','1 mm','2 mm']]
for i in [87,364]:
 put(i,62,[['Solo','32 psi','36 psi'],['With passenger','32 psi','39 psi']],ret)
for i,n in [(155,69),(233,71)]:
 put(i,n,[['Solo','32 psi','32 psi'],['With passenger','32 psi','36 psi']],ret)
cold='Cold, solo or with passenger'
def kpa(n,p):return str(n)+' kPa ('+str(p)+' psi)'
def sup(f,fp,r,rp,cond=cold):
 return [cond,kpa(f,fp),kpa(r,rp)]
suw='The wear limit is reached when the wear bars contact the road.'
suww='The tread depth limits are reached before the wear bars touch the road.'
sut=[['Replace below','1.6 mm','2.0 mm']]
sust=[['Service limit','1.6 mm','2.0 mm']]
for i in [262,267]:
 put(i,[164,165],[sup(175,25,200,29)],[['Replace below','1.6 mm','1.6 mm']],wear=suw)
put(292,[34,354],[['Cold, solo','200 kPa','225 kPa'],['Cold, with passenger','200 kPa','280 kPa']],sust)
put(337,31,[sup(250,36,290,42)],sut,'Brazilian handbook',wear=suw,note='Measure the groove nearest the centre of the tyre.')
put(291,91,[sup(250,36,290,42)],sut,'GSR750/A, manual 99011-08J64-01A (June 2014)',wear=suww,url=bikes[291]['url'].replace('/downloads/download/','/downloads/send/'))
db[148]['reason']='The linked dealer page sells the manual and does not show the tyre specifications.'
db[268]['reason']='The linked Thruxton TFC manual is for a 1200 cc bike, not the 865 cc model.'
ml(7,[242,243],[sup(250,36,290,42)],sut,wear=suww)
ml(11,43,[sup(225,33,250,36)],sut,wear=suww)
ml(13,35,[sup(250,36,250,36)],sut,wear=suww)
ml(20,[107,118,85],[trp(2.27,33,2.62,38,'100/90-19 front, solo or fully laden, cold'),trp(2.27,33,2.82,41,'110/70-R17 front, Bonneville/SE supplement')],trt,wear=trw,note='Match the front wheel and tyre to the base handbook or the 17-inch wheel supplement.')
ml(268,[108,104,85],[trp(2.27,33,2.27,33,'Cold, solo'),trp(2.62,38,2.62,38,'Cold, fully laden')],trt,scope='865 cc Thruxton in the Bonneville family handbook',wear=trw,note='Use the 865 cc specifications in this source. The directory’s TFC handbook is for a different engine.',url=bikes[20]['url'])
solo='Cold, solo'
dual='Cold, with passenger'
ml(48,[63,64],[sup(225,33,250,36,solo),sup(225,33,280,41,dual)],sut,wear=suw)
ml(52,369,[sup(225,33,250,36)],[['Recommended limit','1.6 mm','2.0 mm']],scope='2002 GSF600K2 and GSF600SK2')
ml(57,[99,100],[sup(290,42,290,42)],sut,wear=suw)
ml(58,53,[sup(250,36,250,36,solo),sup(250,36,290,42,dual)],sust)
ml(68,[117,118],[sup(250,36,290,42)],sut,wear=suww)
ml(85,[33,32],[sup(250,36,250,36)],sust)
ml(104,[113,95],[trp(2.35,34,'2.50',36)],[['Minimum under 80 mph (130 km/h)','0.08 in','0.08 in'],['Minimum over 80 mph (130 km/h)','0.08 in','0.12 in']])
put(107,[96,117,120],[['Cold','36 psi (2.5 bar)','42 psi (2.9 bar)']],trt,scope='Sprint ST 1050 cc, joint Sprint ST and GT handbook',wear=trw,url=bikes[360]['url'])
ml(111,30,[sup(250,36,250,36,solo),sup(250,36,290,42,dual)],sut,wear=suw,scope='GSX1400 owner’s manual, 2001 publication')
ml(122,42,[sup(250,36,290,42)],sut,wear=suw)
ml(152,39,[sup(175,25,200,28,solo),sup(175,25,280,40,dual)],sust)
ml(156,82,[sup(250,36,250,36,solo),sup(250,36,280,41,dual)],sut)
ml(165,[128,104],[trp(2.2,32,2.9,42)],trt,scope='2018 Bonneville Bobber, 100/90-19 front',note='These figures do not apply to the Bobber Black.')
ml(167,[64,65],[sup(225,33,250,36,solo),sup(225,33,280,41,dual)],sut,wear=suw)
ml(172,[108,87],[trp(2.34,34,'2.90',42)],trt,wear=trw)
ml(189,61,[['Solo','1.27 kg/cm² (18 psi)','2.00 kg/cm² (28 psi)'],['With passenger','1.41 kg/cm² (20 psi)','2.11 kg/cm² (30 psi)']],ret,wear='Replace tyres with bald patches, swelling or damage.')
ml(193,[221,169],[trp(2.34,34,'2.90',42)],trt,wear=trw)
ml(196,[102,103],[sup(200,29,225,33)],[['Replace below','1.6 mm','1.6 mm']],wear=suw)
ml(208,[103,81],[trp(2.48,36,2.83,41)],trt,scope='Rocket III, 150/80 R16 front and 180/70 R16 rear')
for i in (228,301):
 ml(i,[177,132],[['Cold','1.79 bar (179 kPa, 26.0 psi)','2.28 bar (228 kPa, 33.0 psi)']],trt,wear=trw)
ml(235,[111,87],[trp('2.50',36,'2.90',42)],trt,wear=trw)
ml(248,[46,47],[sup(175,25,200,29,solo),sup(175,25,225,33,dual)],sut,wear=suww)
ml(290,[99,100],[sup(250,36,290,42)],sut,wear=suw)
ml(293,[124,100],[['Cold','36 psi (2.5 bar)','42 psi (2.9 bar)']],trt,wear=trw)
ml(320,84,[sup(225,33,280,41)],sut,wear=suww)
ml(372,[145,199],[['Solo','41 psi','36 psi'],['With passenger','41 psi','41 psi']],ret)
ml(388,43,[[solo,'250 kPa','250 kPa'],[dual,'250 kPa','290 kPa']],sust)
ml(24,[548,547],[sup(250,36,250,36)],sust,scope='GSX-R750X, 1999 supplement')
ml(158,31,[[cold,'125 kPa','125 kPa']],[["Replace at","4.0 mm","4.0 mm"]],scope='RV125K3, 130/80-18 front and 180/80-14 rear',url='https://www.manualslib.com/manual/1598504/Suzuki-Rv125.html')
ml(186,[244,243,248],[sup(125,18,175,25,'Cold, solo, all four variants'),sup(125,18,230,33,'Cold, with passenger, AY50 and AY50W only')],[['Service limit','1.6 mm','1.6 mm']],scope='2003 AY50K3, SK3, WK3 and WSK3')
ml(215,[53,36],[sup(250,36,250,36,solo),sup(250,36,290,42,dual)],sust,url=bikes[58]['url'],scope='GSX650FK8, combined GSX650F and GSF650 service manual')
ml(217,[278,36,37],[sup(125,18,150,22,solo),sup(125,18,175,25,dual)],[['Service limit','3.0 mm','3.0 mm']],scope='DR-Z400SK1, 2001 supplement')
ml(255,[14,36],[['Solo','18 psi','28 psi'],['With passenger','20 psi','30 psi']],[['Service limit','1.00 mm','1.00 mm']],scope='Bullet Classic EFI (C5)')
ml(287,[68,69],[sup(200,29,250,36)],sut,wear=suww)
ml(148,[32,31],[sup(175,25,200,29,solo),sup(175,25,225,33,dual)],[['Replace at','1.6 mm','1.6 mm']],scope='GZ125, 2012 service manual 99500-31500-01E, 110/90-16 front and 130/90-15 rear',url='https://www.manualslib.com/manual/4703497/Suzuki-Gz125-2012.html')
ml(195,46,[sup(250,36,250,36,solo),sup(250,36,290,42,dual)],sust,url='https://www.manualslib.com/manual/1238612/Suzuki-Sv1000s.html',scope='2003 SV1000S, 120/70 ZR17 front and 180/55 ZR17 rear',note='Check both tyre sizes before using these figures. The linked directory copy includes a conflicting table for different tyre sizes.')
save()
