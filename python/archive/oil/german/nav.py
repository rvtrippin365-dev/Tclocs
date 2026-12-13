from fetch import *
urlroot='https://manuals.bmw-motorrad.com/manuals/BA-Extern/IN/BA-INTERNET-COM/'
def catalog(lang):
 fn=Path('catalog-'+lang+'.xml')
 download(urlroot+lang+'/Nav.xml',fn)
 if not fn.exists():return print('failed',lang,flush=True)
 print(lang,fn.stat().st_size,fn.read_text()[:200],flush=True)
if __name__=='__main__':
 with cf.ThreadPoolExecutor(2)as e:list(e.map(catalog,('01','07','00')))
