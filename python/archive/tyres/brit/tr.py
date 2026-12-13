from lib import *
for i,pg,pres in [(4,176,[201,205,209]),(26,170,[198]),(45,136,[163,167,171,175,179,183,187]),(50,156,[187,193]),(98,129,[154]),(114,157,[182]),(119,196,[225]),(127,104,[128,132]),(205,87,[107]),(212,146,[169]),(252,115,[140]),(268,101,[123]),(289,144,[169]),(360,96,[120])]:
 pages=pdf(i)
 print('\n*',i,pg,'\n','\n'.join(x for x in pages[pg-1].splitlines() if re.search(r'mph|k[pm]|mm|rear|front|depth|[0-9][/.]',x,re.I)))
 for pp in pres:
  print(pp,' '.join(pages[pp-1][:200].split()))
  ls=pages[pp-1].splitlines()
  for k,x in enumerate(ls):
   if 'bar (' in x and 'Front' in x or 'psi (' in x and 'Front' in x or 'lbs/in' in x and 'Front' in x:
    print('\n'.join(ls[k-3:k+5]))
