from uk import *
p='us/ka23'
download(root+'/kawasaki-motorcycle/650-MOTOS/2023/VERSYS%20650',p)
d=html.parse(p)
links=list(dict.fromkeys(d.xpath('//a[contains(@href,"KLE650")]/@href')))
print(links[:4],flush=True)
for j,href in enumerate(links[:2]):
 bike('v'+str(j),href.replace(' ','%20'))
