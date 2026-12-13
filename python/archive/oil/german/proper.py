from bmwpdf import *
codes={2:('R1200GS','07','0616'),35:('S1000RR','01','0421'),42:('R1200RT','07','0717'),60:('S1000XR','07','0823'),95:('S1000R','07','0418'),101:('RNINET','01','0620'),151:('F800GS','01','0612'),247:('K1600GT','07','0914'),279:('K1300S','07','0908'),281:('F900XR','01','1119'),304:('R1250RS','07','0119'),308:('R1200RS','01','0416'),321:('R1200R','07','0615'),322:('F800GT','07','0815'),330:('F800ST','01','0207'),343:('F900R','01','1119'),350:('F850GSADVENTURE','01','0819'),376:('K1200S','07','0707')}
matchlist={}
for i,(model,lang,wanted) in codes.items():
 possible={}
 for m in d.xpath('//NAV-MODELL'):
  if m.get('T-BEZ').upper().replace(' ','')!=model:continue
  if (lang=='07')!=(m.get('MARKT')=='USA'): continue
  for yr in m.xpath('.//MODELLJAHR'):
   filenames=yr.xpath(f'BA-SPRACHE[@LANGUAGE="{lang}"]/@FILENAME')
   for k in filenames:possible[k]=yr.findtext('NAME')
 matches=[k for k in possible if ('_'+wanted+'_')in k]
 if len(matches)==1:matchlist[i]=matches[0]
 else:print(i,model,lang,wanted,[(k,possible[k])for k in possible if ('_'+wanted[2:] in k or wanted[2:]+'_' in k)][:8],len(possible), flush=True)
if __name__=='__main__':
 print(matchlist,flush=True)
 if len(sys.argv)>1:
  with cf.ThreadPoolExecutor(2)as e:list(e.map(fetchpdf,matchlist.values()))
