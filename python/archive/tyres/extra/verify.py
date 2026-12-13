from refs import *
urls=['https://vmoto.co.uk/bike/cpx/','https://vmoto.co.uk/bike/cpx-pro/','https://vmoto.co.uk/bike/cpx-fleet/','https://vmoto.co.uk/wp-sitemap.xml','https://www.vmoto.com/','https://scootergrisen.org/scooterhjemmeside/baotian.php','https://scootergrisen.org/scooterhjemmeside/honda.php','https://www.hondabikes.fi/ohjekirjat-ja-huoltokortit/mopot','https://www.manualslib.com/brand/baotian/motorcycle.html','https://www.manualslib.com/manual/638999/Baotian-Bt49qt-9.html','https://www.manualslib.com/manual/1586610/Baotian-Bt49qt-9.html','https://www.manualslib.com/manual/638996/Baotian-Bt49qt-9o3.html']
for i,url in enumerate(urls):
 d=get('other'+str(i)+'.html',url)
 if d is None:continue
 for a in d.xpath('//a[@href]'):
  line=' '.join(a.text_content().split())+' '+a.get('href')
  if re.search('CPA|bt.?49|9D|\.pdf|ses125|dylan|EC certificate|manual|safety|aftercare',line,re.I):print(line[:170],flush=True)
