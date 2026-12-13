from proper import *
expno={2:'01408388387',35:'01407107111',42:'01408403467',60:'01405A90A66',95:'01409467187',101:'01409830251',151:'01418533821',279:'01417714427',281:'01401603401',304:'01409446757',308:'01408358171',322:'01418559407',343:'01401603371',350:'01409446871',376:'01477712087'}
origs=json.loads(Path('../german.json').read_text())
verified={}
for i,f in sorted(matchlist.items()):
 p=Path(f+'.txt')
 if not p.exists():
  print('no',i);continue
 s=p.read_text().split('\f')
 pages=[n for n,u in enumerate(s,1)if re.search(r'SAE\s*[0-9]+\s*W',u)]
 ok=expno[i] in re.sub(r'\s+','',p.read_text())
 print(i,len(s)-1,ok,' '.join(s[0].split())[:54],pages)
 for n in pages:
  t=' '.join(s[n-1].split())
  k=t.find('SAE')
  print(' ',n,t[:22],t[k:k+58])
 if ok and pages:verified[i]=f
Path('direct.json').write_text(json.dumps(verified,indent=2))
