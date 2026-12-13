from pages import *
i=sys.argv[1]
ns=[int(k) for k in sys.argv[2:]]
if len(ns)==0: ns=[1,starts[i],starts[i]+1,starts[i]+2]
items=[(i,n)for n in ns]
batch([schedule(i,n)for i,n in items]);rows(items,i,530,375,2)
