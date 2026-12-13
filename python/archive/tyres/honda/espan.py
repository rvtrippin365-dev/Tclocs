import subprocess,sys
sys.path.insert(0,'..')
from get import *
for fname in ['NC750S.pdf','LEAD-NHX110WH.pdf','CB900F-02-0835MCZ640.pdf','CB1300_09.pdf']:
 p='honda/'+fname
 url='https://motos.honda.es/wp-content/uploads/manuales/'+fname
 download(url,p)
 if Path(p).read_bytes().startswith(b'%PDF'):
  subprocess.run(['pdftotext','-layout',p,p+'.txt'])
 time.sleep(.75)
