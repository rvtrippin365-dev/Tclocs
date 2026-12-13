from concurrent.futures import ThreadPoolExecutor
import subprocess, re, json, os
from pathlib import Path

def get(u, fn):
 if not Path(fn).exists():
  r=subprocess.run(['curl','-LfsS','--max-time','13',u,'-o',fn],capture_output=True)
  if r.returncode: print(r.stderr); return
 return open(fn,'rb').read()
def wiki(t):
 u='https://en.wikipedia.org/wiki/'+t
 d=get(u,t+'.html')
 if not d:return t+' failed'
 images=list(dict.fromkeys([re.sub(r'/thumb/(.+?)/[0-9]+px-[^/]+$', r'/\1', x) for x in re.findall(r'<img[^>]+?src="(?:https:)?//(?:upload|thumb).wikimedia.org/([^"#?]+)',d.decode()) if 'icon' not in x.lower() and "commons-logo" not in x.lower()]))
 return t+' '+str(images[:5])
if __name__=='__main__':
 titles='Honda List_of_Honda_motorcycles Honda_Racing_Corporation Yamaha_Motor_Company Triumph_Motorcycles_Ltd Suzuki Piaggio Kawasaki_Motors Kawasaki_Heavy_Industries Peugeot Peugeot_Motocycles Harley-Davidson Ducati_Motor_Holding KTM Aprilia Royal_Enfield_(India) Gilera Keeway_(motorcycle_brand) Sanyang_Motor Baotian_Motorcycle_Company Beta_(motorcycle_manufacturer) Benelli_(motorcycles) AJS Kymco Zontes Qingqi Derbi LML_(company) Indian_Motorcycle Lifan_Group Hyosung_Motors_&_Machinery Husqvarna_Motorcycles Sur-Ron Taiwan_Golden_Bee Jinlun_Group Lexmoto Vmoto Mutt_Motorcycles'.split()
 with ThreadPoolExecutor(max_workers=4) as pool:
  for result in pool.map(wiki,titles): print(result,flush=True)
