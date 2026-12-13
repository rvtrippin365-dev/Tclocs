from fetch import *
from urllib.parse import urljoin
us={
'ben': 'https://www.manualslib.com/brand/benelli/motorcycle.html',
'benfm':'https://www.benelliforum.com/',
'eng':'https://www.engenia.com.au/',
'mtmt':'https://www.motorcycle-manual.com/benelli/',
'moto':'https://www.motorcyclespareparts.eu/en/benelli-parts',
'carls':'https://www.carlsalter.com/benelli-service-manuals.asp',
'tre':'https://www.benelli-tornado.de/',
'benuk':'https://www.benelli.co.uk/',
'beno':'https://www.benelli.com/gb-en/',
'ukr':'https://www.benelliclubgb.com/',
'mit':'https://www.manualeofficina.com/benelli/',
'gem':'https://www.motomanuals.net/benelli.htm'}
def fetch(k):
 u=us[k]
 p=Path('ben'+k+'.html')
 if not p.exists():
  r=subprocess.run(['curl','-fsSL','--max-time','20','--max-filesize','25000000',u,'-o',str(p)],capture_output=True)
  if r.returncode:print(k,r.stderr,flush=True);return
 d=html.fromstring(p.read_text(errors='ignore'))
 hits=[]
 for a in d.xpath('//a[@href]'):
  text=' '.join(a.text_content().split())[:110]
  href=a.get('href')
  if re.search(r'900|tornado|workshop|download|manual.|literature|tech[n ]|technical',text+' '+href,re.I) and (not k=='ben' or re.search('tornado|900',text+href,re.I)):hits.append(text+' | '+urljoin(u,href))
 print(k,p.stat().st_size,len(hits),flush=True)
 Path('ben'+k+'.txt').write_text('\n'.join(hits))
if __name__=='__main__':
 with ThreadPoolExecutor(4) as pool:list(pool.map(fetch,us))
