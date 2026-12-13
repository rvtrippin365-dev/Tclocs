from h import *
for i,b in bikes.items():
 if len(sys.argv)>1 and i not in [int(x) for x in sys.argv[1:]]:continue
 files={f.stem:f for parent in (ty/'pages',Path('../pages'),Path('pages')) for f in parent.glob(f'{i}-*.txt')}
 for k,p in sorted(files.items()):
  s=p.read_text()
  if not re.search(r'10W|JASO|SAE|API|viscosity|\d0W-',s,re.I):continue
  print(k)
  lines=s.splitlines()
  idx=[j for j,l in enumerate(lines) if re.search(r'10W|JASO|SAE|API|viscosity|\d0W-|[S][F-M]|[S][N]|Conserving|equivalent motorcycle oil|Recommended engine oil|engine oil [|]|engine oil *$|standard MA',l)]
  for j in sorted(set(k for j in idx for k in [j-1,j,j+1] if k>=0 and k<len(lines))):print(' ',lines[j])
