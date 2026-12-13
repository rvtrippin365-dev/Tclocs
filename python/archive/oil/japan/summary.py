from common import *
import sys
def pages(i):
 files={k.name:k for folder in [Path('../pages'),Path('.')] for k in folder.glob(f'{i}-*.txt')}
 return [(name[:-4],k.read_text()) for name,k in sorted(files.items(),key=lambda kv:int(kv[0].split('-')[-1][:-4]))]
if __name__=='__main__':
 for i,d in bikes.items():
  if len(sys.argv)>1 and not any(k in [str(i),d['make']] for k in sys.argv[1:]): continue
  print(i,d['model'],end=' ')
  for k,s in pages(i):
   if len(s)<100:print(k+'?',end=' ')
   m=[l.strip() for l in s.splitlines() if re.search(r'\bJASO|API |SE type|SAE ?\d+W|[012]?\dW[\- –]?\d\d|energy conser|resource conser|diesel|Chemica\w? addit|[\s|]standard MA|[\s|]SG type',l,re.I)]
   if m:print(k, (' '.join(m))[:490],end='\n')
  print()
