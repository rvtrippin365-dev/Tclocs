from jobs import *
import urllib.parse as U
def get(item):
 name,url=item
 p=Path('yamaha/'+str(name))
 download(url,p)
 if p.exists():
  if b'%PDF' in p.open('rb').read(1000):
   subprocess.run(['pdftotext','-layout',str(p),str(p)+'.txt'],capture_output=True)
  else:
   h=html.parse(str(p));rows=[]
   for a in h.xpath('//a[@href]'):
    href=a.get('href');txta=txt(a.text_content())
    if 'uddg=' in href:href=U.parse_qs(U.urlparse(href).query)['uddg'][0]
    rows.append(txta[:125]+' | '+U.urljoin(url,href))
   Path(str(p)+'.links').write_text('\n'.join(rows))
  print(name,p.stat().st_size)
 else:print(name,'fail')
 time.sleep(.6)
def many(inputs):
 with f.ThreadPoolExecutor(4) as ex:list(ex.map(get,inputs.items()))
if __name__=='__main__':
 q=U.quote_plus('Piaggio Typhoon 125 pressure owner manual PDF')
 many({'grisen':'https://scootergrisen.org/scooterhjemmeside/scooter_manualer.php','vespa':'https://www.vespaforum.com/manuals/','vespa2':'https://www.scooterhelp.com/serial/serial.manuals.html','vespa3':'https://www.vesparesources.com/','ddg':'https://html.duckduckgo.com/html/?q='+q,'bing':'https://www.bing.com/search?q='+q,'search':'https://search.yahoo.com/search?p='+q,'a':'https://www.manuals.co.uk/piaggio','b':'https://www.manua.ls/piaggio','g':'https://www.manua.ls/gilera','vespaclub':'https://www.vespaclubofbritain.co.uk/','c':'https://www.manualedereparatie.info/en/categorii/Piaggio.html','y':'https://cdn2.yamaha-motor.eu/prod/owner-manuals/Motorcycles/PBLAF8199E0E.PDF'})
