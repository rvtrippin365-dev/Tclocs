from jobs import *
def read(i,n):
 p=Path('../pages')/(str(i)+'-'+str(n)+'.txt')
 return p.read_text() if p.exists() else ''
if __name__=='__main__':
 for i in map(int,sys.argv[1:]):
  b=bikes[i];print(i,b['edition'])
  for n in jobs[i]:
   d=read(i,n);print('  ',n)
   for line in d.splitlines():
    if re.search(r'tread|worn|heel worn|wear mark|[a-z ]marks|bar[, )]|\bpsi\b|\bbar$|temperature:|\b(?:one|two).up\b|rider|luggage|\bpillion\b|cold|\bminim.{0,12}mm\b|indicators|[12][,\.]\d\s?mm',line,re.I):print(line)
