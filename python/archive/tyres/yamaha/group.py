from search import *
from base64 import b64decode
def query(q):return 'https://www.bing.com/search?q='+U.quote_plus(q)+'&setlang=en-US&cc=us'
def links(key):
 path=Path('yamaha/'+key+'.links')
 if not path.exists():return
 for a in path.read_text().splitlines():
  if ' | ' not in a:continue
  t,u=a.split(' | ',1)
  if '/ck/a?' in u and '&u=' in u and len(t)>7 and 'https' not in t:
   try:print(t[:46],b64decode(U.parse_qs(U.urlparse(u).query)['u'][0][2:]+'===').decode())
   except:pass
if __name__=='__main__':
 qs={str(i):query(k) for i,k in [(138,'"piaggio typhoon" filetype:pdf'),(173,'piaggio typhoon 125 owners handbook PDF'),(219,'"vespa px200" tire pressure pdf'),(266,'"piaggio skipper" 125 tire pressure pdf'),(315,'"piaggio zip 125" tire pressure manual pdf'),(179,'"gilera dna 125" service manual PDF'),(390,'"gilera runner" 180 vxr filetype:pdf')]}
 many({'vm':'https://www.vespaforum.com/manuals/More%20Manuals/','vv':'https://www.vespaforum.com/manuals/Vespa/','gr':'https://scootergrisen.org/scooterhjemmeside/','cg':'https://www.manualedereparatie.info/en/categorii/gilera.html','vfiles':'https://www.vesparesources.com/files/','scoot':'https://www.scooterhelp.com/','scoot2':'https://www.scooterhelp.com/serial/vespa.manuals.html','scB':'https://search.brave.com/search?q=piaggio+typhoon+125+manual+pdf','vwiki':'https://wiki.germanscooterforum.de/index.php/Vespa_PX_200','old':'https://www.oldtimerfreunde.fi/vespa/','scooterpdf':'https://www.scooterdoc.com/','xt':'https://www.motorcyclespecs.co.za/model/piaggio/piaggio_typhoon%20125%2011.htm','xsr':'https://www.motorcyclespareparts.eu/en/yamaha-parts/2022-xsr125-motorcycles','xsr2':'https://www.bike-parts-yam.com/thumbs/y/pdf/ublae0.pdf'})
 many(qs)
