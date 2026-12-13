from basics import *
def ip(n):return Path('../index/'+str(n)+'.txt')
def ix(n,p):return next((s for s in ip(n).read_text().splitlines() if s.startswith(str(p)+' ')),'')
def pg(n,p):
 f=Path(f'../pages/{n}-{p}.txt')
 return f.read_text() if f.exists() else ''
def show(n):
 print('==',n,bikes[str(n)]['model'],bikes[str(n)]['edition'])
 for f in sorted(Path('../pages').glob(str(n)+'-*.txt')):
  print(f.stem,end=' ')
  s=f.read_text()
  print('\n'.join(a for a in s.splitlines() if re.search(r'kpa|psi|tread|minimum |wear indica|driver|passenger|rider|cold|fr.o|pasajero|presi.n|kgf|/cm|\b[12][0-9]{2} (?:\||\()|Depth|delantero|trasero|140|165|pressure',a,re.I)) or s[:130])
if __name__=='__main__':
 for n in (sys.argv[1:] or list(bikes)):show(n)
