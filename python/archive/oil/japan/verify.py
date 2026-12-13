from make import *
import unicodedata as uni
from urllib.parse import urlsplit,parse_qs
from chart import keys
def clean(t):
 return ' '.join(uni.normalize('NFKC',t).replace('|',' ').split())
def cite(i,n):
 if i==81:
  f=tyres/f'yamaha/81_{11 if n==105 else 8}'
  s=html.fromstring(f.read_bytes()).find('.//body').text_content()
  s=s.split('Page '+str(n)+' of 114')[1].split('$(document)')[0]
 elif i in [291,337]:
  f=tyres/('brit/291.txt' if i==291 else 'cache/337.txt')
  s=f.read_text().split('\f')[n-1]
 else:
  src=58 if i==215 else i
  f=next((p for p in (Path(f'{src}-{n}.txt'),Path(f'../pages/{src}-{n}.txt')) if p.exists()),None)
  if not f:
   f=tyres/f'index/{src}.txt'
   s=next(l for l in f.read_text().splitlines() if l.startswith(str(n)+' '))
  else:s=f.read_text()
 return os.path.relpath(f),s
observations={
7:'7-148.jpg places the SJ / SL-only asterisk beside the alternative 10W-30.',
13:'13-18.jpg top left, second column. Read directly as API SF or SG, SAE 10W-40. OCR is distorted.',
24:'24-549.jpg and 24-crop.jpg show GSX-R750X 1999 API SF or SG. This supersedes SE/SF/SG for the 1996 base bike.',
47:'The written oil list omits 10W-50 shown only in the chart. Only shared grades were included.',
52:'2002 K2/SK2 supplementary specifications override any earlier GSF600 variants.',
58:'Combined service manual, 2007-08 codes on pages 18 and 21 in ../../tyres/index/58.txt.',
68:'p. 59 warning on Energy/Resource Conserving verified in index preview.',
80:'The 2000 supplementary manual p. 3 requires base 5DM1-AE1 (../../tyres/index/80.txt). Chart 80-23.jpg and crop 80-crop.jpg used for grades. Page 76 caution and API/ACEA standards only, as its artwork repeats 10W-30.',
81:'CarManualsOnline pages grouped by tens. Grade on 105 in /11 and caution on 72 in /8.',
85:'2001 K1 service data.',
111:'111-15.jpg engine oil box reads SAE 10W-40, API SF or SG.',
131:'Printed caution p. 65 specifically excludes above CD. P. 106 also excludes friction modifiers.',
195:'2003 SV1000S. Same API and SAE in both original 195-14.jpg and 1195-14.jpg, alternate /manual/1238612/Suzuki-Sv1000s.html?page=14.',
215:'The combined GSF650 and GSX650F manual, p. 22, explicitly identifies GSX650FK8.',
337:'Manual recommends API SH/SJ/SL and JASO MA. A separate minimum of API SF is mentioned. Listed the recommended SH/SJ/SL.',
367:'p. 48 left margin is clipped. Only mention the visible caution labels. Oil list is clear on p. 76.',
394:'European model code 11D1 on p. 25 (../../tyres/index/394.txt). Temperature chart image 394-95.jpg.',
401:'Manual confirms the 660 cc engine on the same page as the oil data.'
}
evidence={}
for i,d in sorted(out.items()):
 refs=[int(x) for x in re.findall(r'\d+',d['ref'])]
 if i not in (81,291,337):
  assert int(parse_qs(urlsplit(d['url']).query)['page'][0])==refs[0]
  assert d['url'].endswith('#manual')
 elif i in [291,337]:
  assert d['url'].endswith('#page='+str(refs[0]))
 assert 'SAE ' in d['grade'] and d['spec'].startswith('API ') and not any(c in d.get('note','') for c in ';:')
 entry={'edition':d['scope'],'source':d['url'],'pages':{}}
 for n in refs:
  f,s=cite(i,n)
  a=[clean(l) for l in s.splitlines() if re.search(r'\b10\s*W[-/]|synthetic|JASO|API |[Ss][Ff]/[Ss][Gg]|"CD"|CONSERVING|SG or|GSX650FK8|G4 or G5|[A-Z]nergia|ENERGY CON|[MA]A\b|diesel',l)]
  entry['pages'][n]={'file':f,'match':' / '.join(a)[:315]}
  if not a: print(i,n,'No matching lines',f)
 if i in observations:entry['detail']=observations[i]
 k=f'{i}-{refs[0]}'
 if k in keys:entry['chart']='crop-'+k+'.png aligned to grade and tick labels from the ManualsLib page text. '+d.get('note','').split(' Avoid')[0]
 if i in [11,13,24,48,111,195]:entry['scan']=k+'.jpg'
 if i in [85,24,52,11,13,48,111,287,195]:
  assert d['spec']=='API SF or SG'
 evidence[i]=entry
print(len(evidence),'entries')
Path('evidence.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2))
