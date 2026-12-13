from search import *
src={'mt07':'4503598/Yamaha-Mt-03-2007','mt06':'611281/Yamaha-Mt-03','xp1':'916228/Yamaha-Tmax-Xp500','xp2':'773444/Yamaha-Tmax-Xp500z','xp3':'3177294/Yamaha-Tmax-Xp500-2012'}
def base(key):return 'https://www.manualslib.com/manual/'+src[key]+'.html'
def page2(key,pg):
 dest='yamaha/'+key+'-'+str(pg)
 download(base(key)+'?page='+str(pg),dest)
 if Path(dest).exists():
  h=html.parse(dest);s=lay(h)
  print(key,pg,h.find('.//title').text[:80],flush=True)
  Path(dest+'.txt').write_text(s)
 time.sleep(.6)
def run(key):
 get((key,base(key)))
 if not Path('yamaha/'+key).exists():return
 h=html.parse('yamaha/'+key);pgs=[]
 print(key,lay(h)[:125],flush=True)
 for a in h.xpath('//a[contains(@href,"?page=")]'):
  v=txt(a.text_content())
  if re.fullmatch(r'(?:Page [0-9]+: )?(Tires|Tyres|Specifications)',v,re.I):
   n=int(re.search('page=(\\d+)',a.get('href'))[1])
   pgs.extend([n,n+1] if 'mt' in key and 'specific' not in v.lower() else [n] if 'specific' in v.lower() else [])
 print(key,list(dict.fromkeys(pgs)),flush=True)
 for p in dict.fromkeys(pgs):page2(key,p)
if __name__=='__main__':
 with f.ThreadPoolExecutor(2) as ex:list(ex.map(run,src.keys()))
