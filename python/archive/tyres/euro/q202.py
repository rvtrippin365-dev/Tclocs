from morealt import *
urls['202c']='https://www.manualslib.com/manual/363610/Aprilia-Rsv-Mille-2002.html'
if __name__=='__main__':
 for p in [112,42,43,3,2]:
  load('202c',p)
  if Path('202c-'+str(p)).exists():
   d=html.fromstring(Path(f'202c-{p}').read_text())
   u=d.xpath('//link[@as="image" and @rel="preload"]/@href')[0]
   subprocess.run(['curl','-fsSL','--max-time','15',u,'-o',f'202c-{p}.jpg'])
