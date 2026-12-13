from alt import *
base=Path.cwd()
sys.path.insert(0,'..')
import mlpages
os.chdir(base)
from newimage import fetch as fetchImage
links=dict(gz='4703497/Suzuki-Gz125-2012',sv='1238612/Suzuki-Sv1000s',rv='1598504/Suzuki-Rv125')
for k in sys.argv[1:]:
 url='https://www.manualslib.com/manual/'+links[k[:2]]+'.html?page='+k[2:]
 fetch(url,k+'.html')
 if not Path(k+'.html').exists(): continue
 d=html.fromstring(Path(k+'.html').read_bytes())
 Path(k+'.txt').write_text(mlpages.lay(d))
 if not mlpages.lay(d): fetchImage(k)
 print(k,Path(k+'.txt').read_text()[:150],flush=True)
