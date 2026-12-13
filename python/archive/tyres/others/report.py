from read import *
from fetch import other
out={}
no='No numerical tread limit verified in the available pages.'
wi='Replace the tyre as soon as its tread wear indicators appear.'
law='Replace when the tread reaches the applicable legal wear limit.'
ind='Replace at the wear indicators or the local legal limit, whichever comes first.'
def bar(f,r,extra='',cond='With passenger',start='Solo',u='bar'):
 p=[[start if extra else 'Cold',f'{f} {u}',f'{r} {u}']]
 if extra:p.append([cond,f'{f} {u}',f'{extra} {u}'])
 return p
def tread(n,label='Minimum',r=None):
 return [[label,f'{n} mm',f'{r or n} mm']]
def put(i,n,p=None,t=None,w=None,s=None,note=None,reason=None,link=None,ref=None):
 obj={'ref':ref or ('ManualsLib '+('p. ' if len(n)==1 else 'pp. ')+', '.join(map(str,n)))}
 base=bikes[link or i]['url']
 if i in other:base='https://www.manualslib.com/manual/'+other[i]
 obj['url']=base.split('?')[0]+'?page='+str(n[0])+'#manual'
 if p:obj['p']=p
 if t:obj['t']=t
 if w:obj['wear']=w
 if s:obj['scope']=s
 if note:obj['note']=note
 if not t:obj['reason']=reason or no
 elif reason:obj['reason']=reason
 out[i]=obj
def save():
 path=Path('results/others.json');path.write_text(json.dumps(dict(sorted(out.items())),ensure_ascii=False,indent=2))
 print(len(out),'records,',sum(1 for v in out.values()if 'p' in v),'pressures,',sum(1 for v in out.values()if 't' in v),'measurements.',set(bikes)-set(out))
for i in [12,169]:put(i,[16,28],bar('1.3','1.8','2','Rider and luggage','Standard'),w=ind,s='Zip 50 2T only',link=169)
put(17,[24,11],bar('1.8','2.0','2.2'))
put(18,[20,31],bar('1.2','1.7','1.9','Rider and luggage','Standard'),w=ind)
put(29,[58,57],bar('1.8','2.0','2.2'),w=ind)
put(37,[26,40,41],bar('1.8','2.2'),w=law)
put(39,[27,13],[['Cold','19 psi (1.3 bar)','23 psi (1.6 bar)']],[['UK law at publication, >50 cc','1 mm','1 mm']],w='Replace at the wear bars. The book describes a 1 mm legal limit over three quarters of the tread, all the way round, with no bald patches. It mentions 2 mm as a safer rider preference.',s='Speedfight and Speedfight 2, listed 100 cc variants only',note='The handbook quotes UK law at publication. Check current requirements where you ride.')
put(64,[30],[['Solo','1.3 bar (18.9 psi)','1.8 bar (26.1 psi)'],['With passenger','1.6 bar (23.2 psi)','2.0 bar (29 psi)']],tread('2'),wi,'ET4, US handbook')
put(69,[33,22,23],bar('1.7','2','2.2','Rider and luggage','Standard'),w=law)
put(71,[36],[['Solo','1.5 kg/cm²','2.0 kg/cm²'],['With passenger','1.75 kg/cm²','2.25 kg/cm²']],s='Agility City 125 only, 100/80-14 front and 120/80-14 rear',note='Use the Agility City 125 service manual linked here. The directory’s original handbook covers a mobility scooter.')
put(75,[11,10,168],bar('2','2.2','2.5','Rider and luggage','Standard'),s='Liberty 125 4T, 90/80-16 front and 110/80-14 rear')
put(96,[21,34],bar('1.6','2','2.3'),w=ind)
put(97,[24,39,40],bar('1.8','2','2.2'),w=ind)
put(102,[20,29,30],bar('1.6','2','2.2'),w=ind)
put(121,[33,27],[['Cold','1.75 kg/cm²','2.0 kg/cm²']],w=wi,s='Jet 50 series, 120/70-12 front and 130/70-12 rear')
put(123,[24],w=wi,s='ZT125-G1, translated edition',reason='The tyre check points to a separate specifications table. No pressure figures or numerical depth verified.')
put(128,[6,9],bar('1.25','1.75'),s='V-Clic 50 Euro 2, 3.50-10 tyres')
put(135,[39,38,23],bar('1.8','2','2.3'),w=ind)
put(145,[39],t=tread('1.6','Replace at or below','2'),s='QM125GY-2B, 2008 handbook',reason='Cold checks specified, but pressure values could not be verified.')
put(150,[53,52],[['Cold','190 kPa','210 kPa']],tread('1.6','Minimum at centre'),w='Replace at the stated limit. Follow local regulations.',note='Maximum combined rider, passenger, cargo and accessory load is 185 kg.')
put(153,[10,124],bar('1.8','2'))
put(176,[39],[['Cold, standard','250 kPa (36.25 psi)','—']],w='Follow the applicable Highway Code minimum.',s='Tornado Tre 1130 only, not the 900 RS or Naked T 125',note='The linked manual covers the 1130. Its rear pressure is inconsistent across units. Confirm with Benelli before inflating.',reason='Rear pressure conflicts within the table. No numerical tread limit verified.')
put(182,[22,11],[['10-inch wheels, solo','1.3 bar','1.6 bar'],['10-inch wheels, passenger','1.3 bar','1.8 bar'],['12-inch wheels, solo','1.6 bar','1.8 bar'],['12-inch wheels, passenger','1.6 bar','2 bar']],w='Have the tyre replaced when the tread reaches the wear mark.',s='Kisbee 50, 2021. Match your wheel size.')
put(201,[30],bar('2.0','2.25'),tread('2.0','Recommended minimum at centre'),w='Observe the wear marks and local minimum tread depth.',s='LJ50QT with 120/70-12 front and 130/70-12 rear tyres',note='Adjust for load as directed in the handbook.')
put(221,[18],[['Standard','200 kPa','225 kPa']],tread('1','Replace below'))
for i,page in [(224,15),(230,13)]:put(i,[page],[['Cold, standard','1.8 bar','2 bar']],note='The separate 2.2 bar passenger entry does not specify the wheel. Confirm the two-up settings with the manufacturer before use.')
put(227,[12,11],[['Cold','250 kPa','250 kPa']],tread('0.8','Replace below'))
put(251,[18],[['Rider and passenger','200 kPa','225 kPa']],tread('1.5','Replace at centre depth','2.0'))
put(272,[81,82],[['Solo','200 kPa (29 psi)','225 kPa (32 psi)'],['With passenger','200 kPa (29 psi)','250 kPa (36 psi)']],w='Replace both tyres immediately when the wear indicator appears.')
put(285,[104,103],[['Road, EU/AR standard models','2.0 bar (29 psi)','2.0 bar (29 psi)'],['Off-road only','1.0 bar (15 psi)','0.8 bar (12 psi)']],tread('2'),w='Check the applicable legal minimum as well.',s='TE 300, 2023 handbook 3402635en')
put(303,[24,18],bar('2.00','2.00','2.25',u='kg/cm²'),w=wi)
put(314,[16],[['Standard','250 kPa','250 kPa']],tread('1.6','Replace below'),s='BT49QT-9, 120/70-12 front and 130/70-12 rear')
put(317,[31,47],[['Solo','1.75 kg/cm²','2.00 kg/cm²'],['With passenger','2.00 kg/cm²','2.25 kg/cm²']],tread('2.0','Recommended minimum at centre'),w='Observe the wear marks and local minimum tread depth.',s='Echo 50 E4, LJ50QT-5L with 10-inch wheels')
put(325,[97,98],[['Solo or with passenger','225 kPa (33 psi)','225 kPa (33 psi)']],w='Replace when the wear bar touches the road surface.',s='RK V125 C only, English edition')
put(348,[73],[['Cold','200 kPa','225 kPa']])
put(356,[11,14,15],[['Cold','225 kPa','225 kPa']],w='Replace once two thirds of the original tread block height has worn away.',s='Light Bee with 70/100-19 off-road tyres',reason='The handbook gives a proportion of tread wear rather than a millimetre depth.')
put(363,[167,194],[['Cold','190 ± 10 kPa','210 ± 10 kPa']],tread('1.6','Minimum at centre'),w='Replace at the stated limit. Follow local regulations.',note='Maximum combined rider, passenger, cargo and accessory load is 185 kg.')
put(366,[29],[['Cold','1.75 kg/cm²','2.0 kg/cm²']],w='Use the sidewall triangles to locate the wear indicators. Replace worn-out tyres.',s='DD 50, FT05 series with 3.00-10 42J tyres')
put(377,[45,33],bar('1.8','2'),w=ind,s='Liberty E-Mail electric only')
put(384,[13],bar('1.8','2.0'),s='Looxor 50, 80/80-16 front and 100/70-16 rear')
put(387,[26,25,43,44],[['Basic, solo','2.0 bar','2.2 bar'],['Basic, with passenger','2.0 bar','2.6 bar'],['With accessories, solo','2.3 bar','2.2 bar'],['With accessories and passenger','2.3 bar','2.6 bar']],w=ind)
put(33,[9],[['Solo','1.5 atm (21.33 psi)','1.75 atm (25.76 psi)'],['With passenger','1.5 atm (21.33 psi)','3 atm (42.67 psi)']],s='Vespa PX 125 T5 only',note='Historical handbook values as printed. Confirm the applicable settings for the tyres fitted to this scooter.')
put(78,[13],[['Solo','1.3 bar (18.9 psi)','1.8 bar (26.1 psi)'],['With passenger','1.6 bar (23.2 psi)','2.0 bar (29 psi)']],s='ET2, US handbook',reason='The linked scan ends before the maintenance chapter on tyres.')
out[313]={'reason':'The 1955 manual covers vintage models, not the modern Vespa variants in this group.'}
out[17]['wear']='Have the tyres replaced when the tread reaches the wear mark.'
put(123,[33,44],[['Before riding, normal temperature','250 kPa','250 kPa']],w='Replace when the wear bar touches the road surface.',s='ZT125-G1 Euro 5, UK handbook',note='One pressure is given for both tyres. The manual warns against riding below 250 kPa.',ref='PDF pp. 33, 44')
out[123]['url']="https://zontes.co.uk/wp-content/uploads/2021/04/ZT125-G1%20User's%20Manual%20Euro%205.pdf#page=33"
put(313,[34,19,63],bar('1.6','2.0','2.3'),w=ind,s='Vespa S 125 only, 110/70-11 front and 120/70-10 rear')
out[313]['url']='https://www.manualslib.com/manual/1930558/Vespa-S-125.html?page=34#manual'
out[145]['note']='The shared GY-series handbook uses QM200GY as its example. Check your model-specific tyre label for pressures.'
out[145]['ref']='ManualsLib pp. 2–3, 39'
out[71]['note']='Use only for the 14-inch tyres listed on page 36. Other wheel sizes have different specifications.'
out[71]['ref']='ManualsLib pp. 3, 36'
put(71,[22,23,38,53,54],[['Solo','17.5 psi (1.25 kg/cm²)','29.0 psi (2.0 kg/cm²)'],['With passenger','17.5 psi (1.25 kg/cm²)','32.0 psi (2.25 kg/cm²)']],w='Replace as soon as the tread wears flush with the indicators.',s='Agility 50 and Agility 125, US handbook with 120/70-12 front and 130/70-12 rear',note='Check cold with both tyres on the ground and nobody on the scooter. Excludes City, RS and 16+ versions.')
out[71]['url']='https://www.manualslib.com/manual/627957/Kymco-Aglity-50.html?page=22#manual'
out[17].update({'scope':'2021 Speedfight 50 Euro 5, F1ADJA, 130/60-13 tyres','ref':'ManualsLib pp. 8–9, 11, 24'})
out[182].update({'p':bar('1.6','1.8','2.0'),'scope':'2021 Kisbee 50, 110/70-12 tyres front and rear','ref':'ManualsLib pp. 9, 11, 22'})
out[64].update({'scope':'Vespa ET4 150, US handbook','ref':'ManualsLib pp. 30, 44'})
out[128]['ref']='ManualsLib pp. 5, 6, 9'
out[176]['note']='Check after parking for at least three hours. The rear pressure is inconsistent across units. Confirm with Benelli before inflating or adjusting for long trips.'
out[176]['reason']='Rear pressure and numerical tread limit unverified.'
out[176]['scope']='Tornado Tre 1130 only'
out[356]['reason']='Wear is specified as a proportion of tread height.'
for i in [224,230]:out[i]['note']='The passenger entry does not identify the wheel. Confirm both pressures with the manufacturer before carrying a passenger.'
for i,v in out.items():
 if v.get('reason')==no:v['reason']='No numeric tread limit was verified.'
 assert 'url' in v and 'ref' in v
 assert v['url'].startswith('https://')
 for row in v.get('p',[])+v.get('t',[]):
  assert len(row)==3 and all(str(x).strip() for x in row)
 assert v.get('p') and v.get('t') or v.get('reason')
assert set(bikes)==set(out)
save()
print(sum('wear' in v and not 't' in v for v in out.values()),'additional qualitative')
