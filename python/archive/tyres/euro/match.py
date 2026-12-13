from alt import *
matches={
'2b':'https://www.manualslib.com/manual/2191508/Bmw-R-1200gs-2016.html',
'140b':'https://www.manualslib.com/products/Bmw-F-650-Gs-Dakar-2591015.html',
'305b':'https://www.manualslib.com/products/Ducati-Diavel-2018-11059400.html',
'84b':'https://www.manualslib.com/manual/363570/Aprilia-Rs-125-01-2007.html',
'84c':'https://www.manualslib.com/manual/1969715/Aprilia-Rs-125.html'
}
urls.update(matches)
if __name__=='__main__':
 for k in matches:load(k)
