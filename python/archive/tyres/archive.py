from get import *
from urllib.parse import urlencode
for i,terms in enumerate([['Lexmoto','Honda Dylan','SES125','AJS Modena','Huoniao','Mutt Mongrel'],['Pulse Adrenaline','Jinlun','Skyjet','Baotian','Sukida','TGB 202','BT49QT'],['Piaggio Zip','Piaggio Skipper','Typhoon 125','Vespa Manual']]):
 q='mediatype:texts AND ('+' OR '.join('title:"'+k+'"' for k in terms)+')'
 url='https://archive.org/advancedsearch.php?'+urlencode({'q':q,'output':'json','rows':100,'fl[]':['identifier','title']},doseq=True)
 path=Path('alt/ia'+str(i))
 download(url,path)
 if path.exists():print(str(json.load(open(path))['response'])[:1100])
