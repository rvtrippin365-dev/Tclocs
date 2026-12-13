from fetch import *
import json,re
from urllib.parse import urlsplit
rows=json.loads(Path('../italy.json').read_text())
rows['900']=json.loads(Path('extra900.json').read_text())
files={'130':['130-320','130-321','130-333'],'176':['176-34','176-46'],'187':['187-302','187-303','187-317'],'202':['202b-56','202c-114'],'214':['214-34'],'249':['249-308','249-324'],'305':['305-221','305-222'],'341':['341-232'],'353':['353-141'],'379':['379-109','379-118'],'389':['389-39','389d-90'],'396':['396-177','396-182'],'398':['398-169','398-174'],'900':['900-34','900-46']}
assert set(rows)==set(files)
keys=r'1[05]\s*W\s*[-–/]?\s*[45]0|\bAPI\b|\bA.P.I.\b|CCMC|JASO|SH[Ee][Ll][Ll].{0,12}Ultra|service|synthetic|dry clutch'
notes=[]
for k,row in rows.items():
 notes.append(k+' '+row['scope']+' · '+row['url'])
 for no,f in enumerate(files[k]):
  p=Path(f+'.txt')
  if not p.is_file():p=Path('../pages')/p
  s=p.read_text()
  if no==0:
   if k=='379':
    assert row['url'].split('#')[0] in Path('../../tyres/cache/379.info').read_text() and '#page=109' in row['url']
   else:
    h=html.fromstring(p.with_suffix('').read_text())
    can=h.xpath('//link[@rel="canonical"]/@href')
    if can:assert can[0].lower().split('#')[0]==row['url'].lower().split('#')[0],(k,can[0])
    else:assert '?page='+f.split('-')[-1] in row['url']
   assert re.sub('[^0-9W]','',row['grade']) in re.sub('[^0-9W]','',s),(k,row['grade'])
  notes.append(' '+str(p))
  lines=[x.strip() for x in s.splitlines() if re.search(keys,x,re.I)]
  notes+=['    '+x for x in lines[:7]]
 if k=='249':
  notes.append('  ../../tyres/index/249.txt · owner’s manual preview p. 309 and 310 confirms standard wet clutch exclusion')
 notes.append('')
Path('evidence.txt').write_text('\n'.join(notes))
print('Validated',len(rows),'grade and link matches')
