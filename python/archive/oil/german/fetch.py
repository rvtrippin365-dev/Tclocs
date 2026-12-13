from init import *
import time
import concurrent.futures as cf
origin=os.getcwd()
sys.path.insert(0,str(tc.resolve()))
from mlpages import lay,download
os.chdir(origin)
alts={'140E':'3204984/Bmw-F-650-Gs-2003.html','164A':'884258/Bmw-R-1150-Gs.html','274A':'368770/Bmw-R1150rt-Maintenance-Bmw-Integral-Abs.html','274B':'3929101/Bmw-R-1150-Rt-2004.html','274C':'3136912/Bmw-R-1150-Rt.html','274D':'911233/Bmw-R-1150-Rt.html'}
def base(i):
 if str(i) in alts:return 'https://www.manualslib.com/manual/'+alts[str(i)]
 return bikes[int(i)]['url']
def get(s):
 i,_,n=s.partition('-')
 u=base(i)+('?page='+n if n else '')
 p=Path(s);t=p.with_suffix('.txt')
 if not p.exists():
  download(u,p);time.sleep(.35)
 if not p.exists():return print('failed',s)
 d=html.fromstring(p.read_text())
 if n:
  o=lay(d)
 else:
  o='\n'.join(' '.join(a.text_content().split()) for a in d.xpath('//li[.//a[starts-with(normalize-space(),"Page ")]]')if len(a.text_content())<900)
 t.write_text(o)
 print(s,len(o),flush=True)
 return d
if __name__=='__main__':
 with cf.ThreadPoolExecutor(2)as ex:list(ex.map(get,sys.argv[1:]))
