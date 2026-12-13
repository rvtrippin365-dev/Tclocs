import re
for section in open('summary').read().split('*** ')[1:]:
 print( section.split(' HONDA')[0].strip()[:42],end=' ')
 for row in section.splitlines():
  if row.startswith('Page '):
   m=re.search('kpa|psi|tread|presión|pressão|pressione|pression |druck|usura|battistrada|indicador de desgaste|indicador de uso|banda de rod|frío|kgf',row,re.I)
   if m and not re.search('relief pressure|compression |valve |radiator|engine oil|Recommended oil|compression ratio|pressure tester|oil pressure',row,re.I):
    print(row.split()[1].strip(':'), '/'.join(re.findall(r'(?:\d{1,3}(?:[.,]\d+)? ?(?:kpa|psi|mm)|\d+(?= \(\d[,.]))',row,re.I)) or '-',end='; ')
 print()
