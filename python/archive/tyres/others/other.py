from fetch import *
import urllib.parse as u
urls=['https://www.zontes.co.uk/','https://zontes.co.uk/','https://www.zontes.com/en/','https://www.zontesmotos.es/','https://www.zontesmotos.es/manuales/','https://www.zontes.co.uk/manuals/', 'https://www.zontes.com/EN/Service/Manual.aspx']
for key,url in enumerate(urls):
 path=Path(f'others/z{key}'); download(url,path)
 print(key,url,flush=True)
 if path.exists():
  d=html.fromstring(path.read_text(errors='replace'))
  print(d.findtext('.//title'))
  print(list(dict.fromkeys(u.urljoin(url,x)for x in d.xpath('//a/@href') if re.search('125|manual|ownload|service|libro',x,re.I)))[:20],flush=True)
 time.sleep(.4)
