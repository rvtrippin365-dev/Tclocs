from additions import *
pages={
'Qingqide':'https://de.wikipedia.org/wiki/Qingqi',
'Qingqies':'https://es.wikipedia.org/wiki/Qingqi',
'Qingqipt':'https://pt.wikipedia.org/wiki/Qingqi',
'Qingqifr':'https://fr.wikipedia.org/wiki/Qingqi',
'Qingqiar':'https://www.qingqi.com.ar/',
'Qingqico':'https://www.qingqi.com.co/',
'Qingqipl':'https://www.qingqi.pl/',
'Pulseuk':'https://www.pulsemotorcycles.com/',
'Pulseuk2':'https://www.pulse-motorcycles.com/',
'Jinlunuk':'https://www.jinlun.co.uk/',
'Sukidauk':'https://www.sukida.co.uk/',
'Hubuk':'https://www.hn125.co.uk/',
'Qingqiuk':'https://www.qingqi.co.uk/',
'Skyjetuk':'https://www.skyjetmotorcycles.com/',
}
def trynew(k):
 data=get(pages[k],k+'.res.html')
 if not data:return
 d=data.decode(errors='replace')
 print(k,re.findall(r'<title[^>]*>(.*?)</title>',d)[:1],flush=True)
 print(k,re.findall(r'(?:src|href)="([^"]*(?:logo|icon|hyosung|qingqi)[^"]*)"',d,re.I)[:4],flush=True)
with ThreadPoolExecutor(max_workers=3) as pool:list(pool.map(trynew,pages))
