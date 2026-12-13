from bmwpdf import *
replaceurl={140:"F_0175_ST_1003_F650GS_01.pdf",164:"R_0441_ST_1002_R1150GS_R1150Adv_01.pdf",274:"R_0417_WA_0902_R850-1150RT_01.pdf"}
replaceurl.update({int(k):v for k,v in json.loads(Path('direct.json').read_text()).items()})
replaceurl[279]='K_0509_RM_0509_K1300S_07.pdf'
results={}
evidence=[]
def save(i,p,grade,spec,note, *, scope=None,alt=None,more=(),ref=None):
 b=bikes[i]
 sc=scope or tyres[i].get('scope',b['edition'])
 link=urlroot+'PDF/'+replaceurl[i] if i in replaceurl else base(alt or i)
 pdf='.pdf' in link.lower()
 url=link+(f'#page={p}'if pdf else f'?page={p}#manual')
 if i in replaceurl and not ref:
  printed=p-(6 if i in [35,60,101] else 2)
  ref=f'PDF p. {p} (printed p. {printed})'
 row={'grade':grade,'spec':spec,'note':note,'scope':sc,'ref':ref or f'ManualsLib p. {p}','url':url}
 results[i]=row
 evidence.append(f'\n{i}   {sc}   {url}   {row["ref"]}')
 for n in (p,*more):
  if pdf:
   path=Path(replaceurl[i]+'.txt') if i in replaceurl else tc/f'cache/{i}.txt'
   s=path.read_text().split('\f')[n-1]
  else:
   path=Path(f'{alt or i}-{n}.txt')
   if not path.exists():path=Path('../pages')/path
   s=path.read_text()
  evidence.append(f'  {path}  {n}')
  evidence.extend('   '+l.strip() for l in s.splitlines() if re.search('SAE|API |JASO|additiv|synthetic|mineral|SH[.,]|ADVANTEC|temperature:|High Performance|Upper-cylinder|operat.+temp|Power Synt|Cross Power|special oil|ACEA',l,re.I))
def finish():
 out=Path('../german.json')
 temp=Path('batch.json')
 temp.write_text(json.dumps(dict(sorted(results.items())),indent=2,ensure_ascii=False)+'\n')
 temp.replace(out)
 Path('evidence.txt').write_text('\n'.join(evidence)+'\n')
 print(f'{len(results)} rows. Pending {set(bikes)-set(results)}')
for i,p in {2:190,14:245,35:251,42:184,60:226,66:272,95:181,101:168,151:137,185:220,247:157,281:219,304:215,308:178,321:169,322:135,343:213,350:258}.items():
 klass='SJ' if i in [35,60,101,151,322,350]else 'SL'
 grade='SAE 15W-50' if i in [101,151,322] else 'SAE 5W-40'
 oil='Pro' if i in [101,322] else 'Ultimate'
 note=f'BMW recommends ADVANTEC {oil}. Do not use oil additives.'
 kw={}
 if i in (14,66,185):
  n={14:239,66:266,185:218}[i]
  kw['ref']=f'PDF p. {p} (printed p. {n})'
 if i==247:
  note='Do not use oil additives.'
  kw['scope']='K 1600 GT · US, September 2014 edition'
 if i==66:kw['scope']='R 1300 GS · US, February 2023 edition'
 if i==185:kw['scope']='R 1250 RT · US, August 2019 edition'
 if i==151:note='BMW recommends its High Performance oil and advises against additives.'
 if i==2:kw['scope']='R 1200 GS · US, June 2016 edition'
 if i==350:
  note='The technical data lists API SJ. For top-ups BMW recommends ADVANTEC Ultimate, API SL, in the same grade. Do not use oil additives.'
  kw.update(more=(201,),ref='PDF pp. 201, 258 (printed pp. 199, 256)',scope='F 850 GS Adventure · August 2019 edition')
 if i==281:kw['scope']='F 900 XR · November 2019 edition'
 if i==304:kw['scope']='R 1250 RS · US, January 2019 edition'
 save(i,p,grade,'API '+klass+' · JASO MA2',note,**kw)
save(140,70,'SAE 15W-50 or SAE 10W-40','API SF–SH or CCMC G4–G5','Use non-synthetic HD oil without additives. 15W-50 from −15 °C or 10W-40 from −20 to 20 °C. See the temperature chart for other grades.',scope='F 650 GS and Dakar · October 2003 GB maintenance instructions',ref='PDF p. 70 (printed p. 68)')
for i,p,sc in [(164,76,'R 1150 GS and GS Adventure · October 2002 GB maintenance instructions'),(274,71,'R 1150 RT · April 2003 GB maintenance instructions')]:
 save(i,p,'SAE 20W-50 or SAE 15W-50','API SF–SH or CCMC G4–G5','Use HD oil without additives. 20W-50 from −10 °C or 15W-50 from −15 °C. See the temperature chart for other grades.',scope=sc,ref=f'PDF p. {p} (printed p. {p-2})')
save(279,142,'SAE 5W-40 or SAE 10W-50','API SJ or higher · JASO MA or higher','BMW revised the original oil grades. The May 2009 US edition lists both from −20 °C. For earlier bikes, check the correction for your edition.',scope='K 1300 S · US, May 2009 second edition')
evidence.append('  BMW K_0509_RM_0908_K1300S_07.pdf p. 175 corrects the earlier p. 140 with API SJ+ and JASO MA+ and these two viscosities but a printed limit of ≥20 °C. May 2009 UK and US editions not assumed interchangeable. US May 2009 p. 140 explicitly gives ≥−4 °F / ≥−20 °C, used for this scoped entry.')
save(330,127,'SAE 15W-40 or SAE 10W-40','Mineral · API SF–SH','Use 15W-40 from −10 °C or 10W-40 from −20 °C for low temperatures. BMW advises against oil additives.',more=(128,),ref='ManualsLib pp. 127–128')
save(376,139,'SAE 10W-40 or SAE 15W-40','Mineral · API SF–SH','Use 10W-40 from −20 °C or 15W-40 from −10 °C. BMW lists Castrol GPS 10W-40 (API SG, JASO MA) and advises against additives.')
for i,p,temp in [(141,245,237),(142,177,165),(351,165,155)]:
 spec='JASO T903 MA' if i==141 else 'JASO T903 MA2'
 low='synthetic' if i==141 else 'fully synthetic'
 note=f'Use fully synthetic 10W-50 at 0 °C and above or {low} 5W-40 below 0 °C. KTM recommends Motorex Power Synt 4T.'
 save(i,p,'SAE 10W-50 or SAE 5W-40',spec,note,more=(p+1,temp),ref=f'ManualsLib pp. {temp}, {p}–{p+1}',scope='1290 Super Duke GT · 2024'if i==351 else None)
for i,p,sc in [(243,133,'790 Duke · 2024'),(378,336,'790 Adventure · 2019'),(386,165,'890 Adventure · 2024')]:
 save(i,p,'SAE 10W-50','JASO T903 MA2','Fully synthetic. KTM recommends Motorex Power Synt 4T.',scope=sc)
save(335,168,'SAE 10W-60','JASO T903 MA','Synthetic. KTM recommends Motorex Cross Power 4T.',more=(169,),ref='ManualsLib pp. 168–169')
evidence.append('  Chart details verified visually on gs650.png, gs1150.png and rt1150.png. The two multigrades chosen for each are examples in the chart, no exclusions implied. HD SF/SG/SH or CCMC G4/G5. #140 prohibits synthetic oils.')
evidence.append('  F 800 ST printed p. 126 temperature lower limits verified visually in st800.png from corresponding June 2007 BMW handbook, matching the February 2007 grade table.')
finish()
