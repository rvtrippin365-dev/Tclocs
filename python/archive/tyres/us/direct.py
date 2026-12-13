from browse import *
def setup(i,part):
 book(i,part)
 if not Path(f'us/k{i}h').exists():return
 urls=json.loads(Path('us/urls.json').read_text())
 urls[i]=Path(f'us/k{i}h.info').read_text().split()[1]
 Path('us/urls.json').write_text(json.dumps(urls))
 if Path(f'us/k{i}h').stat().st_size>3000:
  for pt,o in [('menu.xml','menu'),('book.xml','book')]:
   download(urljoin(urls[i],pt),f'us/k{i}{o}')
  print(re.findall('.{0,22}Wheel.{1,35}',Path('us/k'+i+'menu').read_text()))
if __name__=='__main__':setup(*sys.argv[1:])
