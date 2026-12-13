from lib import *
for i in bikes:
 for p in sorted(Path('../pages').glob(f'{i}-*.txt')):
  lines=p.read_text().splitlines()
  matched=[n for n,s in enumerate(lines) if re.search('synthetic|jaso|\\bapi\\b|\\d+\\s*w\\s*[/ -]\\s*\\d+|\\bMA[12]?\\b|multigrade|viscosity|Mobil 1|[Ss]pécification',s,re.I)]
  print(p.stem,len(lines), '\n'.join(lines[n] for n in matched))
