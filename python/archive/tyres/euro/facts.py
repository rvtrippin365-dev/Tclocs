from common import *
from q202 import urls
R={}
def put(i,p=None,pages=[],t=None,wear=None,scope=None,note=None,reason=None,alt=None,pg=None):
 base=alt or bikes[i]['url']
 kind='ManualsLib' if 'manualslib.com' in base else 'PDF'
 page=pg or (pages[0] if pages else None)
 ref=kind+' '+('pp. ' if len(pages)>1 else 'p. ')+', '.join(map(str,sorted(set(pages)))) if pages else None
 url=base+(f'?page={page}#manual' if kind=='ManualsLib' else f'#page={page}') if page else None
 R[i]={k:v for k,v in dict(p=p,t=t,wear=wear,scope=scope,ref=ref,url=url,note=note,reason=reason).items() if v}
def save():
 for i,v in R.items():
  assert i in bikes
  if v.get('p') or v.get('t') or v.get('wear'): assert v.get('ref') and v.get('url')
  if not v.get('p') or not (v.get('t') or v.get('wear')): assert v.get('reason')
  for r in v.get('p',[])+v.get('t',[]):assert len(r)==3 and all(isinstance(q,str) for q in r)
  assert '\\n' not in json.dumps(v)
 p=Path('../results/euro.json')
 Path('tmp.json').write_text(json.dumps(dict(sorted(R.items())),indent=2,ensure_ascii=False))
 os.replace('tmp.json',p)
 print(len(R),len([i for i,v in R.items() if 'p' in v]),len([i for i,v in R.items() if 't' in v or 'wear' in v]), sorted(set(bikes)-set(R)))
wear='Check the main tread grooves. A tyre is worn out when its tread is level with the wear indicators.'
def bmw(i,p,pages,scope=None,**kw):
 put(i,p,pages,wear=wear,scope=scope,reason='No numeric tread limit found on the cited pages.',**kw)
single='Solo, cold'
double='Passenger and/or luggage, cold'
loaded='Passenger and luggage, cold'
usF='36.3 psi (2.5 bar)'
usR='42.1 psi (2.9 bar)'
usL='33.4 psi (2.3 bar)'
def cold(f,r):return [['Cold',f,r]]
ktmt=[['Minimum','2 mm (0.08 in)','2 mm (0.08 in)']]
bmwt=[['Recommended minimum at centre','2 mm (0.08 in)','3 mm (0.12 in)']]
# verified PDFs
bmw(14,[[single,'2.5 bar','2.9 bar'],[loaded,'2.5 bar','2.9 bar']],[194,195])
bmw(66,cold(usF,usR),[211],'R 1300 GS, US model')
bmw(185,cold(usF,usR),[175],'R 1250 RT, US model')
put(239,[[single,'2.0 bar (29 psi)','2.0 bar (29 psi)'],['Passenger or full payload, cold','2.0 bar (29 psi)','2.2 bar (32 psi)']],[80,79],t=ktmt)
put(270,[['Road, cold','1.5 bar (22 psi)','1.5 bar (22 psi)'],['Off-road, cold','1.0 bar (15 psi)','1.0 bar (15 psi)']],[93],t=ktmt,scope='450 EXC AU and EU, 2016, KTM handbook 3213338en',alt=urls['270.pdf'])
ducIssue='The printed bar and kg/cm² figures conflict. Confirm cold pressures with Ducati for your exact bike.'
put(379,pages=[107,108],t=[['Minimum at most worn point','2 mm','2 mm']],reason=ducIssue)
# BMW
bmw(2,cold(usF,usR),[198,142,143],'R 1200 GS, US model, 2016',alt=urls['2b'])
bmw(35,cold('2.5 bar','2.9 bar'),[257,206])
bmw(42,cold(usF,usR),[190,138],'R 1200 RT, US model')
bmw(60,[[single,usL,usF],[loaded,usF,usR]],[231,177],'S 1000 XR, US model')
bmw(95,cold(usF,usR),[188,145],'S 1000 R, US model')
bmw(101,[[single,'2.5 bar','2.7 bar'],[loaded,'2.5 bar','2.9 bar']],[173,126])
bmw(151,[[single,'2.2 bar','2.4 bar'],[double,'2.4 bar','2.8 bar']],[141,103])
put(164,[[single,'2.2 bar (31.9 psi)','2.5 bar (36 psi)'],['Two-up, cold','2.5 bar (36 psi)','2.7 bar (39 psi)'],[loaded,'2.5 bar (36 psi)','2.9 bar (42 psi)']],[56,57],t=bmwt,scope='R 1150 GS and Adventure, road or massive-bar tyres')
bmw(247,cold(usR,usR),[195,132],'K 1600 GT, US model')
put(274,[[single,'2.2 bar (31.3 psi)','2.5 bar (35.5 psi)'],['Two-up, cold','2.5 bar (35.5 psi)','2.7 bar (38.4 psi)'],[loaded,'2.5 bar (35.5 psi)','2.9 bar (41.2 psi)']],[41,40],t=bmwt)
bmw(279,[[single,usF,usR],[double,usF,usR]],[149,111],'K 1300 S, US model')
bmw(281,cold('2.5 bar','2.9 bar'),[169])
bmw(304,[[single,usF,usR],[loaded,usF,usR],['Sporting use',usF,usR]],[220,167],'R 1250 RS, US model')
bmw(308,cold('2.5 bar','2.9 bar'),[130])
put(140,[[single,'1.9 bar (27.56 psi)','2.1 bar (30.46 psi)'],[loaded,'2.1 bar (30.46 psi)','2.3 bar (33.36 psi)']],[43,44,86],t=bmwt,scope='F 650 GS and F 650 GS Dakar, October 2003 GB handbook',alt=urls['140c'],note='Use only for the generation covered by this 2003 handbook.')
bmw(321,cold(usF,usR),[173,122],'R 1200 R, US model')
bmw(322,cold(usF,usR),[139,98],'F 800 GT, US model')
bmw(330,[[single,'2.5 bar','2.8 bar'],[double,'2.5 bar','2.8 bar']],[131,95])
bmw(343,cold('2.5 bar','2.9 bar'),[169])
bmw(350,[[single,'2.2 bar','2.5 bar'],[double,'2.5 bar','2.9 bar']],[265,211],'F 850 GS Adventure')
bmw(373,[['Solo or two-up, cold','1.7 bar','1.9 bar']],[129,82])
bmw(376,[[single,usF,usR],[double,usF,usR]],[144,106],'K 1200 S, US model')
bmw(381,[['Solo or two-up, cold','2.2 bar','2.3 bar']],[123,77])
# KTM
ktmPass='Passenger or full payload, cold'
ktmAll='Solo, passenger or full payload, cold'
p20='2.0 bar (29 psi)'
p22='2.2 bar (32 psi)'
p23='2.3 bar (33 psi)'
p24='2.4 bar (35 psi)'
p25='2.5 bar (36 psi)'
p26='2.6 bar (38 psi)'
p29='2.9 bar (42 psi)'
ktmOff=['Off-road, cold','1.0 bar (15 psi)','1.0 bar (15 psi)']
ktmRoad=['Road, cold','1.5 bar (22 psi)','1.5 bar (22 psi)']
ktmSolo='Solo or with passenger, cold'
ktmFull='Full payload, cold'
put(40,[[single,p20,p20],[ktmPass,p20,p22]],[164,162],t=ktmt)
put(65,[ktmRoad,ktmOff],[114,113],t=ktmt)
put(134,[ktmRoad,ktmOff],[114,113],t=ktmt)
put(141,[[ktmAll,p24,p29]],[179,178],t=ktmt,scope='1290 Super Adventure, 2016')
put(142,[[single,p25,p25],[ktmPass,p25,p29]],[132,131],t=ktmt,scope='1290 Super Duke R, 2021')
put(162,[[single,p20,p20],[ktmPass,p20,p22]],[82,81],t=ktmt)
put(178,[['Road, cold',p20,p20],ktmOff],[113,112],t=ktmt,scope='350 EXC-F, 2024, EU, AR, ASEAN, BR and special models')
put(198,[['Road, cold',p20,p20],ktmOff],[113,112],t=ktmt)
put(243,[[single,p23,p26],[ktmPass,p23,p26]],[89,88],t=ktmt)
put(335,[[single,p20,p20],[ktmPass,p20,p22]],[104,103],t=ktmt,scope='690 SMC, 2008, EU and AUS/UK')
put(351,[[ktmAll,p25,p29]],[120],t=ktmt)
put(378,[[ktmSolo,p24,p24],[ktmFull,p26,p29]],[253,251],t=ktmt)
put(386,[[ktmSolo,p24,p24],[ktmFull,p26,p29]],[125,124],t=ktmt)
# Ducati
du2=[['Minimum at most worn point','2 mm','2 mm']]
du2in=[['Minimum at most worn point','2 mm (0.08 in)','2 mm (0.08 in)']]
duNote='The manual specifies an increase of 0.2–0.3 bar on bumpy roads to protect the front rim.'
put(130,[[single,'2.50 bar','2.50 bar'],[double,'2.5 bar','2.9 bar']],[317,319],t=du2,note=duNote)
put(187,[['Scorpion Trail II, solo, cold','2.4 bar (34.8 psi)','2.5 bar (36.2 psi)'],['Scorpion Trail II, passenger and/or bags + top case, cold','2.4 bar (34.8 psi)','2.9 bar (42.0 psi)'],['Scorpion Rally, solo, cold','1.6 bar (23.2 psi)','1.6 bar (23.2 psi)'],['Scorpion Rally, passenger and/or bags + top case, cold','1.8 bar (26.1 psi)','2.2 bar (31.9 psi)']],[324,27,300,301,365],t=du2in,scope='Multistrada V4 S Essential, manual 91375161EN, printed November 2020',alt=urls['187b'],note='The directory lists 2014. Match the V4 S handbook and Pirelli tyre before use. '+duNote)
put(249,[['Road, solo, cold','2.3 bar (33.36 psi)','2.1 bar (30.46 psi)'],['Road, passenger and bags, cold','2.5 bar (36.26 psi)','2.9 bar (42.06 psi)']],[332,307],t=du2in,note=duNote)
put(305,[[single,'2.50 bar (36.26 psi)','2.50 bar (36.26 psi)'],[double,'2.6 bar (37.70 psi)','2.9 bar (42.06 psi)']],[219,220,252,253],t=du2in,scope='Diavel ABS and Diavel Carbon ABS, manual 913.7.353.1A',note='ManualsLib labels this edition 2014. The directory lists 2018. '+duNote)
put(389,pages=[34,35],t=du2,scope='1098 and 1098S, 2007',reason=ducIssue)
put(396,pages=[175,176],t=du2,scope='749 and 749S, 2005',reason=ducIssue)
put(398,pages=[167,168],t=du2,scope='999R',reason=ducIssue)
# Aprilia
standard='Standard, room temperature'
roomSolo='Solo, room temperature'
roomPassenger='With passenger, room temperature'
noNum='No numeric tread limit found on the cited pages.'
put(55,[[standard,'180 kPa (1.8 bar)','200 kPa (2.0 bar)'],['Passenger where allowed, room temperature','180 kPa (1.8 bar)','220 kPa (2.2 bar)']],[64,30,31],t=[['Minimum','1.5 mm','1.5 mm']],scope='SR 50, 2004, English edition 8202441',alt=urls['55b'])
put(84,[[roomSolo,'180 kPa (1.8 bar)','200 kPa (2.0 bar)'],[roomPassenger,'180 kPa (1.8 bar)','230 kPa (2.3 bar)']],[77,33],t=[['Minimum','2 mm','2 mm']],scope='RS 125, 2006 road manual',note='The directory’s 2008 US edition is for closed-course competition. These road values apply only to the 2006 manual.',alt=urls['84d'])
put(202,[[roomSolo,'230 kPa (2.3 bar)','250 kPa (2.5 bar)'],[roomPassenger,'250 kPa (2.5 bar)','280 kPa (2.8 bar)']],[112,42,43,2],t=[['Minimum','2 mm','2 mm'],['US minimum in manual','3 mm','3 mm']],scope='RSV Mille and Mille R, 2002 Australian handbook',note='For the road tyres listed on page 112 only. The directory link contains introductory pages from 1999.',alt=urls['202c'])
put(214,[['One person, ambient temperature','2.3 bar (230 kPa, 33.36 psi)','2.5 bar (250 kPa, 36.26 psi)'],['Two people, ambient temperature','2.5 bar (250 kPa, 36.26 psi)','2.8 bar (280 kPa, 40.61 psi)']],[21,11,32,33,34],scope='Tuono V4 1100 Factory, 2021',wear='The US, Latin American and Asia-Pacific schedules call for a tyre wear check before every ride.',reason=noNum,note='For the 200/55 ZR17 rear size, the manual specifies Pirelli Diablo Supercorsa SP only.')
put(261,[[roomSolo,'170 kPa (1.7 bar)','190 kPa (1.9 bar)'],['Passenger where allowed, room temperature','180 ± 10 kPa (1.8 ± 0.1 bar)','210 ± 10 kPa (2.1 ± 0.1 bar)']],[70,33,34],t=[['Minimum','2 mm','2 mm']])
put(341,[['One person, room temperature','33.36 psi (230 kPa, 2.3 bar)','36.26 psi (250 kPa, 2.5 bar)'],['Two people, room temperature','36.26 psi (250 kPa, 2.5 bar)','40.61 psi (280 kPa, 2.8 bar)']],[221,167,169,220],scope='RSV4 Factory, English/French edition',t=[['Minimum','0.079 in (2 mm)','0.079 in (2 mm)'],['US minimum in manual','0.118 in (3 mm)','0.118 in (3 mm)']])
put(353,[['Original equipment, cold','250 kPa (36 psi)','280 kPa (41 psi)']],[139,7,62,63],t=[['Minimum','0.12 in (3 mm)','0.12 in (3 mm)']],scope='Tuono 1000, 2006 US model',note='The original equipment sizes on page 139 are 120/70 ZR17 front and 190/50 ZR17 rear.')
put(374,[[standard,'170 kPa (1.7 bar)','190 kPa (1.9 bar)'],[roomPassenger,'170 kPa (1.7 bar)','210 kPa (2.1 bar)']],[372,291,318,319],scope='Mojito 125 and Mojito Custom 125, 2004',t=[['Minimum','1.5 mm','1.5 mm'],['US minimum in manual','3 mm','3 mm']])
if __name__=='__main__':save()
