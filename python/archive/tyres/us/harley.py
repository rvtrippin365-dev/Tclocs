from get import *
from lxml import html
from urllib.parse import urljoin
tasks=[]
for i in [19,59,115,117,124,191]:
 doc=html.parse('us/'+str(i))
 for j,a in enumerate(doc.xpath('//a[@href]')):
  t=a.text_content().strip()
  if re.search(r'\b(specifications|tires?|wheels?|pressure|loading)\b',t,re.I) and not re.search(r'whitewall|wire|paint',t,re.I):
   u=urljoin('https://serviceinfo.harley-davidson.com/',a.get("href"))
   if 'procedure' in u:
    tasks.append((u,f'us/h{i}_{j}'))
    print(i,j,t,flush=True)
def task(x):
 url,p=x;download(url,p)
 if Path(p).exists():
  doc=html.parse(p)
  for el in doc.xpath('//script|//style'):el.getparent().remove(el)
  for el in doc.xpath('//td|//th'):el.tail=' || '
  for el in doc.xpath('//tr|//p|//h3'):el.tail='\n'
  Path(p+'.txt').write_text('\n'.join(' '.join(l.split()) for l in doc.getroot().text_content().splitlines() if l.strip()))
 time.sleep(.2)
with f.ThreadPoolExecutor(3) as ex:list(ex.map(task,tasks))
