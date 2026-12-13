from fetch import *
links={'mlbmw':'https://www.manualslib.com/brand/bmw/motorcycle.html','mlbmw_de':'https://www.manualslib.de/brand/bmw/motorrader.html','mlbmw_fr':'https://www.manualslib.fr/brand/bmw/motos.html','mlbmw_es':'https://www.manualslib.es/brand/bmw/motocicletas.html','mlbmw_it':'https://www.manualslib.it/brand/bmw/motociclette.html','mcn':'https://www.ukgser.com/technicalinfo/','sb':'https://www.bmw-motorrad.co.uk/en/service/manuals/owners-handbook.html','mlbmw2':'https://www.manualslib.com/products/Bmw-R-1150-Gs-3712404.html'}
def look(key):
 download(links[key],key)
 if not Path(key).exists():return print('failed',key)
 d=html.fromstring(Path(key).read_bytes())
 a=[(' '.join(j.text_content().split()),j.get('href')) for j in d.xpath('//a[@href]') if re.search('1150|r\s?850|maintenance|oyou[r]|/pdf|manuals.bmw',j.get('href')+' '+j.text_content(),re.I)]
 Path(key+'.txt').write_text('\n'.join(repr(t)for t in a))
 print(key,len(a),flush=True)
if __name__=='__main__':
 with cf.ThreadPoolExecutor(2)as e:list(e.map(look,links))
