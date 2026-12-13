from additions import *
we={'w'+name:url.replace(' ','%20') for url,name in re.findall('<img src="([^"]+)" alt="([^"]+)">',open('wemoto2.shop.html').read()) if name in ['Easy Rider','Huoniao','Hyosung','Jinlun','Pulse','Qingqi','Skyjet','Sukida','Triumph','Longjia','Derbi','Kawasaki','Indian','Vmoto','Keeway']}
sources.update(we)
if __name__=='__main__':
 with ThreadPoolExecutor(max_workers=3) as pool:list(pool.map(prepare,we))
 compose([k+'.clean.png' for k in we],out='shoplogos.png')
