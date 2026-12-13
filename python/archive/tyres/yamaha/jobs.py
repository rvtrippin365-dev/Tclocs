import sys
sys.path.insert(0,'./')
from mlpages import *
plan={3:[60,61],5:[47,48],8:[100,101],10:[61,62],15:[76,77],25:[70,71],34:[108,109],38:[58,59],47:[61,62],73:[55,56],80:[10,12],82:[44,45],83:[90,91],92:[92,93],100:[65,66],106:[86,87],131:[74,75],143:[64,65],144:[75,76],175:[124,125],190:[51,52],209:[66,67],232:[56,57],238:[81,82],244:[69,70,91],258:[86,162],264:[59,60],278:[76,77],284:[86,162],295:[57,58],312:[51,52],328:[53,54],333:[45,46],340:[51,52],346:[55,56],362:[61,62],365:[67,68],367:[50,51],370:[63,64,65,66],394:[112,113],395:[73,74,17],399:[24,25]}
def process(i,n):
 if Path(f'pages/{i}-{n}').exists() and not Path(f'pages/{i}-{n}.txt').exists():print(i,n,'existing, unreadable');return
 s=page(i,n);print(i,n,len(s),flush=True);time.sleep(.63)
if __name__=="__main__":
 todo=[(i,n) for i,nums in plan.items() for n in nums]
 with f.ThreadPoolExecutor(2) as ex: list(ex.map(lambda a:process(*a),todo))
