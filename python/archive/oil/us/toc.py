from fetch import *
from PIL import Image
def one(inp):
 i,n,p=inp
 out=Path(f'toc{i}-{n}.jpg')
 if not out.exists():shutil.copy(p,out)
 t=ocr(out)
 m=[s for s in t.splitlines() if re.search(r'Engine [Oo]|oil |Engine 0|Specifications|Maintenance and Adjust|Lubrication|10W|SAE|[Tt]able of contents',s,re.I)]
 print(i,n,';'.join(m[:7])[:250],flush=True)
ids='46 61 62 63 74 116 166 199 242 383 zg8'.split()
batchs=[(i,n,us/f'k{i}-p{n}.jpg') for n in [11,10,9,12,7,8,13,14,15,16,17,18,19] for i in ids if (us/f'k{i}-p{n}.jpg').exists()]
with ThreadPoolExecutor(3) as ex:list(ex.map(one,batchs))
