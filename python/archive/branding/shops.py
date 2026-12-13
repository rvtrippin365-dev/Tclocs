from additions import *
shops={'cmpo':'https://www.chinesemotorcyclepartsonline.co.uk/','cmpo2':'https://www.chinesemotorcyclepartsonline.co.uk/manufacturers','wemoto':'https://www.wemoto.com/','wemoto2':'https://www.wemoto.com/bikes','motorcycleproducts':'https://www.motorcycleproducts.co.uk/','chineseparts':'https://www.chineseparts.co.uk/','parts':'https://www.chinesemotorcycleparts.co.uk/','bikes':'https://www.bike-parts-hyosung.com/'}
def shop(k):
 data=get(shops[k],k+'.shop.html')
 if not data:return
 d=data.decode(errors='replace')
 print(k,re.findall(r'<title[^>]*>(.*?)</title>',d)[:1],flush=True)
 print(k,[d[x.start()-50:x.end()+60] for x in list(re.finditer(r'(?:qingqi|sukida|pulse|jinlun|huoniao|hyosung)',d,re.I))[:3]],flush=True)
with ThreadPoolExecutor(max_workers=3) as pool:list(pool.map(shop,shops))
