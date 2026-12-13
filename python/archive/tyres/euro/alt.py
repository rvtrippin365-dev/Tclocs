from common import *
import subprocess,time
urls={
 '270.pdf':'https://www.ktmshop.se/bike-manuals/16_3213338_en_OM.pdf',
 '202b':'https://www.manualslib.com/manual/363604/Aprilia-Rsv-Mille-Part-3-1999.html',
 '55b':'https://www.manualslib.com/manual/363722/Aprilia-Sr-50-2004.html',
 '187b':'https://www.manualslib.com/manual/2107822/Ducati-Multistrada-V45.html',
}
def load(k,n=None):
 name=k if not n else k+'-'+str(n)
 u=urls[k]+('?page='+str(n) if n else '')
 p=Path(name)
 if not p.exists():
  print(u,flush=True)
  r=subprocess.run(['curl','-fsSL','--max-time','35',u,'-o',name])
  if r.returncode:return None
  time.sleep(.8)
 if name.endswith('.pdf'):
  subprocess.run(['pdftotext','-layout',name,name+'.txt'])
  return
 d=html.fromstring(p.read_text())
 if n:
  sys.path.insert(0,os.path.abspath('..'))
  cwd=os.getcwd()
  from mlpages import lay
  os.chdir(cwd)
  t=lay(d)
  Path(name+'.txt').write_text(t)
  return t
 idx={}
 for node in d.xpath('//div[contains(@class,"summarydiv")]//li'):
  num=int(re.search(r'Page (\d+)',node.text_content())[1])
  idx[num]=' '.join(node.text_content().split())
 Path(name+'.txt').write_text('\n'.join(idx.values()))
 print(name,len(idx))
if __name__=='__main__':
 for k in urls:load(k)
