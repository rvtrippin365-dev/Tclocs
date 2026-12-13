from match import *
urls.update({k:'https://www.manualslib.com/manual/'+s for k,s in {
'140c':'3063035/Bmw-F-650-Gs.html',
'140d':'2607279/Bmw-F-650-Gs.html',
'140e':'3204984/Bmw-F-650-Gs-2003.html',
'140f':'2574693/Bmw-F-650-Gs.html',
'84d':'363574/Aprilia-Rs-125-2006.html',
'84e':'2976751/Aprilia-Rs-125-Euro-4.html',
'84f':'451914/Aprilia-Rs-125.html',
}.items()})
if __name__=='__main__':
 for k in ['140c','140d','140e','140f','84d','84e','84f']:load(k)
