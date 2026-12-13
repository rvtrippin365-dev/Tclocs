from fetch import *
base=Path('baseZX600J3.html.info').read_text().split()[1]
def one(n):
 p=download(urljoin(base,f'files/page/{n}.jpg'),f'k53-{n}.jpg')
 txt=ocr(p)
 print(n,txt[:45],[s for s in txt.splitlines() if re.search('SAE|JASO|Engine Oil|Wheels|Tire |SPECIFI',s,re.I)][:7],flush=True)
with ThreadPoolExecutor(3) as ex:list(ex.map(one,map(int,sys.argv[1:])))
