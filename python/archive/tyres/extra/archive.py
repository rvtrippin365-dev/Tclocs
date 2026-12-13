from refs import *
import json
for q in ['(title:(SES125) OR title:(Dylan) AND title:(Honda))','(title:(BT49QT) OR title:(Baotian))','(title:(vmoto) OR title:(super soco))']:
 url='https://archive.org/advancedsearch.php?q='+quote_plus(q)+'&fl%5B%5D=identifier&fl%5B%5D=title&rows=40&page=1&output=json'
 try:
  r=urllib.request.urlopen(url,timeout=8)
  data=json.loads(r.read())['response']
  print(q,data['numFound'],[(a.get('identifier'),a.get('title')) for a in data['docs'][:8]])
 except Exception as e:print(e)
 time.sleep(1)
