from fetch import *
urls['900']='https://www.manualslib.com/manual/1050158/Benelli-Tornado-Tre-Novecento-900.html'
with ThreadPoolExecutor(2) as pool:list(pool.map(load,[('900',n) for n in [34,39,47,1,46]]))
