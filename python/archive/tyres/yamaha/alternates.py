from jobs import *
entries={231:'859169/Yamaha-Mbk-Yq100',88:'597213/Yamaha-Cygnus-X-Nxc125',80:'3829816/Yamaha-1998-Fzs600-5dm1-Ae1',333:'1161607/Yamaha-Xmax-Yp250r'}
def alternate(i,n=''):
 p=Path('yamaha/alt'+str(i)+('p'+str(n) if n else ''));url='https://www.manualslib.com/manual/'+entries[i]+'.html'+('?page='+str(n) if n else '')
 download(url,p)
 if p.exists():
  h=html.fromstring(p.read_text());s=lay(h) if n else '\n'.join(txt(a.getparent().getparent().text_content()) for a in h.xpath('//a[contains(@href,"?page=")]') if txt(a.text_content()).startswith('Page '))
  Path(str(p)+'.txt').write_text(s)
  print(i,n,len(s),flush=True)
 time.sleep(.75)
if __name__=='__main__':
 while len(Path('yamaha/log2').read_text().splitlines())<12:time.sleep(1)
 process(367,77)
 for i in entries:alternate(i)
