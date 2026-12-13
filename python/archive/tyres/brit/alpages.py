from alt import *
import sys
base=Path.cwd()
sys.path.insert(0,'..')
from mlpages import lay
os.chdir(base)
for group in sys.argv[1:]:
 k,url=group.split(':',1)
 fetch(url,k+'.html')
 if not Path(k+'.html').exists():continue
 d=html.fromstring(Path(k+'.html').read_bytes())
 Path(k+'.txt').write_text(lay(d))
 print(k,lay(d)[:600],flush=True)
 for a in d.xpath('//a[contains(@href,"/manual/")]')[:5]: print(a.get('href'),flush=True)
