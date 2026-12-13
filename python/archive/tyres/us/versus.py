from uk import *
for i,mc in enumerate(['2024/KLE650HRFAN','2024/KLE650HRFNN','2023/KLE650HPFAN','2023/KLE650HPFNN','2022/KLE650HNFAN','2020/KLE650FLF','2015/KLE650FFF','2007/KLE650A7F']):
 p='us/kav'+str(i)
 download('https://www.kawasaki.com/en-us/owner-center/service-manuals/'+mc,p)
 if not Path(p).exists():continue
 d=html.parse(p);a=d.xpath('//a[@id="manualLink"]/@href')
 print(mc,a,[s.text_content().strip() for s in d.xpath('//h4[contains(.,"Manual")]')],flush=True)
 if a and '2024' in mc:break
 time.sleep(.25)
