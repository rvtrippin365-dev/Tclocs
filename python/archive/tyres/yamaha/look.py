from jobs import *
for page_name in ['scooter','motorcycle']:
 f='yamaha/'+page_name
 download(f'https://www.manualslib.com/brand/yamaha/{page_name}.html',f)
 if Path(f).exists():
  h=html.parse(f)
  for a in h.findall('.//a'):
   link=str(a.get('href'));title=" ".join(a.text_content().split())
   if re.search(r'aerox|yq.?100|ray.?zr|lcg125|fzs600|xc125|yp250r',link+title,re.I):print(link,title)
 time.sleep(1)
