from fetch import *
urls.update({k:'https://www.manualslib.com/manual/'+s for k,s in {
'389c':'714052/Ducati-Superbike-1098s.html',
'389d':'617307/Ducati-Superbike-1098-Tricolore.html',
'396c':'3245829/Ducati-749s.html',
'398c':'2191499/Ducati-999r-2006.html',
'398d':'964176/Ducati-999.html'}.items()})
if __name__=='__main__':
 items={'389c':[91],'389d':[90],'396c':[75]}
 with ThreadPoolExecutor(2) as pool:list(pool.map(load,[(k,n) for k,ar in items.items() for n in ar]))
