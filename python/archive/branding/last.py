from additions import *
marks={'Hyosung':'https://www.hyosungmotorcycles.com.au/','Hyosung2':'https://hyosung-motors.com/','Hyosung3':'https://www.hyosung-motor.com/','Hyosung4':'https://www.hyosung.co.uk/','Hyosung5':'https://www.hyosungmotors.de/','Qingqi':'https://www.qingqi.com/','Qingqi2':'http://www.qingqi.com.cn/','Pulse':'https://www.pulsemotorcycles.co.uk/','Jinlun':'https://www.jinlun.com/','Sukida':'https://www.sukida.com/'}
def website(k):
 data=get(marks[k],k+'.test.html')
 if not data:return
 d=data.decode(errors='replace')
 print(k,re.findall(r'<title[^>]*>(.*?)</title>',d)[:1],flush=True)
 print(re.findall(r'(?:src|href)="([^"]*(?:logo|icon)[^"]*)"',d)[:4],flush=True)
with ThreadPoolExecutor(max_workers=3) as pool:list(pool.map(website,marks))
