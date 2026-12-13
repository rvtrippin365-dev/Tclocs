from mine import *
def clean(s):return re.sub(' +',' ',s.strip())
def show(i,pattern,window=0,pages=None):
 p=Path('cache/'+str(i)+'.txt')
 if not p.exists():return
 print('\n====',i,mine[i]['model'] if i in mine else '')
 for n,pg in enumerate(p.read_text().split('\f'),1):
  if pages and n not in pages:continue
  lines=[clean(s) for s in pg.split('\n') if s.strip()]
  selected=set()
  for r,s in enumerate(lines):
   if re.search(pattern,s,re.I):selected.update(range(r-window,r+window+1))
  if selected:print(n,' | '.join(s for r,s in enumerate(lines) if r in selected))
if __name__=='__main__':
 for i in mine:
  if i not in [318]:
   show(i,r'tread|[0-9.,]\s*(bar\b|kg[ /]+cm|psi|kpa\b)|t[yi]re[s]? (air )?pressure|battistrada|pneumati\w+.{0,15}press|dæktryk|dækmønster|profil.{0,8}(mm|dæk)|inflation pressure|pression.{0,12}pneu')
