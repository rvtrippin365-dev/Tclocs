from common import *
jobs={
2:[172,122,78],35:[257,206,205],42:[190,138],60:[231,177,176],95:[188,144,145],101:[173,126,127],140:[138,104,105],151:[141,103,104],164:[56,57],247:[195,132],274:[40,41,42],279:[149,111],281:[169,226],304:[220,167],308:[130,183],321:[121,173],322:[98,139],330:[95,131,132],343:[169,220],350:[265,211],373:[129,82],376:[144,106],381:[123,77],
40:[162,164],65:[112,113,114],141:[177,178,179],142:[131,132],162:[81,82],178:[111,112,113],198:[111,112,113],243:[88,89],335:[102,103,104],351:[119,120],378:[251,253],386:[124,125],
130:[317,319],249:[306,307,332],305:[219,220],389:[35,36],396:[175,176],398:[167,168],
55:[66,67,68],84:[141,142,96],214:[21,22],261:[33,34,70],341:[169,170,220,221],353:[62,63,139],374:[318,319,372]
}
def collect(jobs):
 cwd=os.getcwd()
 sys.path.insert(0,os.path.abspath('..'))
 from mlpages import page
 os.chdir('/workspace/work/tyres')
 import time,concurrent.futures
 def go(k):
  i,n=k
  p=Path(f'pages/{i}-{n}.txt')
  if p.exists():return
  try: print(i,n,len(page(i,n)),flush=True)
  except Exception as e: print('ERROR',i,n,e,flush=True)
  time.sleep(.7)
 with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:list(pool.map(go,[(i,n) for i,seq in jobs.items() for n in seq]))
 os.chdir(cwd)
if __name__=='__main__':collect(jobs)
