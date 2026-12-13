import sys
sys.path.insert(0,'..')
from mlpages import *
pages = {7:[243,244],11:[43,44],13:[35,36],20:[85,107,108,118,105],24:[36],48:[63,64,65],52:[32,367,368,369,359,360],57:[99,100],58:[53,54],68:[117,118],85:[32],104:[95,113],107:[18,19,20,21],111:[2,25],122:[42,43],152:[39],156:[82],158:[4],165:[104,128],167:[64,65],172:[87,108],186:[26,27,179,199,244,248],189:[21,61,62],193:[169,221],195:[369,370],196:[102,103],208:[81,103],215:[12,13,14],217:[36,37,280,281,282,295,296],228:[132,177,178],235:[87,110,111,112],248:[46,47],255:[35,36,10,11],287:[67,68],290:[99,100],293:[100,124],301:[177,178,132],320:[84,85],372:[145,199],388:[43]}
def fetch(k):
 i,n=k
 if Path(f'pages/{i}-{n}').exists() or Path(f'pages/{i}-{n}.info').exists() or Path(f'pages/{i}-{n}.part').exists():return
 try:
  txt=page(i,n)
  print(i,n,len(txt),flush=True)
 except Exception as e:print(e)
 time.sleep(.85)
def run(tasks):
 with f.ThreadPoolExecutor(2) as ex:list(ex.map(fetch,tasks))
if __name__=='__main__':
 if len(sys.argv)>1:run([tuple(map(int,v.split('-'))) for v in sys.argv[1:]])
 else:run([(i,n) for i,l in pages.items() for n in l])
