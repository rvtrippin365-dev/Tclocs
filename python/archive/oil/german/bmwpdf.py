from nav import *
from lxml import etree
import subprocess
d=etree.parse('catalog-01.xml')
def fetchpdf(key):
 u=urlroot+'PDF/'+key
 p=Path(key)
 download(u,p)
 print(u,p.stat().st_size if p.exists() else 'error',flush=True)
 if p.exists(): subprocess.run(['pdftotext','-layout',key,key+'.txt'],capture_output=True)
if __name__=='__main__':
 keys=[]
 for m in d.xpath('//NAV-MODELL'):
  if m.get('T-BEZ') in ['R 1150 GS','R 1150 RT','F 650 GS','R 1150 GS Adventure']:
   print(m.get('T-BEZ'),m.get('MARKT'),m.get('TYPSCHL'))
   for yr in m.xpath('.//MODELLJAHR'):
    filenames=yr.xpath('BA-SPRACHE[@LANGUAGE="01"]/@FILENAME')
    print(' ',yr.findtext('NAME'),filenames)
    keys.extend(f for f in filenames if '_WA_' in f)
 with cf.ThreadPoolExecutor(2)as e:list(e.map(fetchpdf,sorted(set(keys))))
