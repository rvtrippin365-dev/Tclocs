from basics import *
for n in ['9','51','99','180','275','329']:
 for i,p in enumerate(path(n,'.txt').read_text().split('\f'),1):
  if re.search(r'\b(?:kpa|psi|mm \(|kPa|kgf?)\b|(?:tread|huella|desgaste|pinta|kulumi)',p,re.I):
   print(n,i)
   for j in p.splitlines():
    if re.search(r'\b(?:kpa|psi|mm \(|kgf?\/|kPa|bar)\b|(?:tread|huella|desgaste|pinta|kulumi|neum.tico|paine|tyre|rengas|mm )',j,re.I):print(j)
