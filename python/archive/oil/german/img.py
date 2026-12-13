from fetch import *
for s in sys.argv[1:]:
 p=Path(s)
 d=html.fromstring((p if p.exists() else Path('../pages')/s).read_bytes())
 urls=d.xpath('//link[@as="image"]/@href')
 for j,u in enumerate(urls[:1]):
  fn=s+Path(u).suffix
  print(s,u,fn)
  download(u,fn)
