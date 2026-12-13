from common import *
preview={}
for i,b in bikes.items():
 if b['source']!='ManualsLib':continue
 p=c/str(i)
 if not p.exists():continue
 doc=html.fromstring(p.read_bytes())
 data={}
 for node in doc.xpath('//li[h3/a[contains(@href,"?page=")]]'):
  num=int(re.search('[?]page=(\\d+)',node.xpath('h3/a/@href')[0])[1])
  data[num]=' '.join(node.text_content().split())
 print(i, b['edition'],len(data), data.get(1, '')[:120])
 for num,line in data.items():
  if re.search(r't[yi]re (?:pressure|inflation|tread)|\b[\d.]+\s*(?:kPa|psi|bar)\b|tread (?:dep|wear)|wear marks|pneumati|t[yi]res?\b(?:.*(?:pressure|inflation))|\bpressure[s]? (?:of )?(?:the )?t[yi]res?|\b(?:Rims|Wheels|Tubeless) (?:and )?t[yi]re|\b(?:Rims|Wheels), t[yi]re',line,re.I):
   if re.search('pressure (?:control|monitor)|t[yi]re (?:pressure|inflation) (?:warning|sensor|is )',line,re.I):continue
   print(' ',num,line[:165])
 preview[i]=data
json.dump(preview,open('preview.json','w'),ensure_ascii=False)
