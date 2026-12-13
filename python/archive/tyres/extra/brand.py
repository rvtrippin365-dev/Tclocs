from refs import *
for j,site in enumerate(['https://vmoto.com/','https://vmoto.co.uk/','https://www.supersoco.co.uk/','https://www.baotian-motorcycles.co.uk/','https://www.baotianuk.com/','https://www.scooterhulp.com/','https://www.scootergrisen.org/','https://www.manualslib.com/brand/baotian/scooter.html','https://scootergrisen.org/scooterhjemmeside/download.php']):
 d=get('b'+str(j)+'.html',site)
 if d is not None:
  for a in d.xpath('//a[@href]'):
   text=' '.join(a.text_content().split())+' '+a.get('href')
   if re.search(r'cpa|cpx|download|manual|BT49|9D|speedy|baotian|dylan|ses125',text,re.I):print(text[:240],flush=True)
