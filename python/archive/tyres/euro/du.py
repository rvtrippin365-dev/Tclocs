from q202 import *
urls.update({k:'https://www.manualslib.com/manual/'+s for k,s in {
'389c':'714052/Ducati-Superbike-1098s.html',
'389d':'617307/Ducati-Superbike-1098-Tricolore.html',
'396c':'3245829/Ducati-749s.html',
'398c':'2191499/Ducati-999r-2006.html',
'398d':'964176/Ducati-999.html'
}.items()})
if __name__=='__main__':
 for k in ['389c','389d','396c','398c','398d']:load(k)
