from common import *
P={int(k):{int(n):t for n,t in s.items()} for k,s in json.load(open('preview.json')).items()}
if __name__=='__main__':
 for make in ['BMW','KTM','Ducati','Aprilia']:
  for i,p in P.items():
   if bikes[i]['make']!=make:continue
   print(i,bikes[i]['model'])
   for n,line in p.items():
    m=re.search(r'\b(?:[\d.,]+\s*(?:kPa|psi|bar)\b|tread (?:dep|wear)|wear marks|pneumati|(?:[Tt]ubele\w* )?[Tt][iy]re.+?[: ,](?:front|rear)|(?:checking )?t[yi]re (?:condition|air pressure|[Tt]read|inflation pressure|pressure[s]?(?: when|[: ,]|$))|\b(?:Rims|Wheels|Tubeless) (?:and )?t[yi]re|\b(?:Rims|Wheels), t[yi]re|[Tt][yi]res?\s*(?:\(|\d{2}\.|[Tt][yi]res?))',line,re.I)
    if m and not re.search('pressure (?:control|monitor)|t[yi]re (?:pressure|inflation) (?:warning|sensor|is )|vehicle status|\.{5,}',line,re.I):print(' ',n,line[max(0,m.start()-12):m.start()+85])
