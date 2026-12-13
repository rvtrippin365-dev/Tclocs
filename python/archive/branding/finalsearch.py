from additions import *
pages={
'Hyosung': 'https://1000logos.net/hyosung-logo/',
'Hyosung2': 'https://www.brandsoftheworld.com/logo/hyosung-0',
'Hyosung3':'https://www.motorcyclespecs.co.za/model/hyosung/hyosung.htm',
'Qingqi3':'https://en.wikipedia.org/wiki/Jinan_Qingqi_Motorcycle',
'Qingqi4':'https://www.qingqimotor.com/',
'Hyosung4':'https://www.hyosung-motors.de/',
'Hyosung5':'https://www.hyosung.com/en/',
'Brands':'https://www.motorcyclespecs.co.za/',
'Hyosung6':'https://www.hyosungparts.asia/',
'Hyosung7':'https://www.hyosungwholesale.com/',
'Hyosung8':'https://www.hyosungsource.com/',
'Hyosung9':'https://hyosungmotorcycles.co.uk/',
'Hyosung10':'https://www.hyosungmotorcycles.co.uk/',
'Hyosung11':'https://www.hyosungmotorcycles.com/',
'Hyosung12':'https://www.hyosungmotors.com.au/',
'Hyosung13':'https://www.hyosungmotors.kr/',
'Hyosung14':'https://www.krmotors.com/',
}
def trynew(k):
 data=get(pages[k],k+'.res.html')
 if not data:return
 d=data.decode(errors='replace')
 print(k,re.findall(r'<title[^>]*>(.*?)</title>',d)[:1],flush=True)
 print(k,re.findall(r'(?:src|href)="([^"]*(?:logo|icon|hyosung|qingqi)[^"]*)"',d,re.I)[:4],flush=True)
with ThreadPoolExecutor(max_workers=3) as pool:list(pool.map(trynew,pages))
