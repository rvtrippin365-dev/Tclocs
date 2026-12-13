from basics import *
for n,b in bikes.items():
 if not path(n).exists() or b['source']!='ManualsLib':continue
 doc=html.parse(str(path(n)))
 print('***',n,b['model'],doc.find('.//title').text)
 for li in doc.xpath('//li'):
  text=' '.join(li.text_content().split())
  if len(text)>850:continue
  if re.search('kpa|psi|tread|tire pressure|tyre pressure|air pressure|profun|presión|pressão|pressione|pression |druck|usura|battistrada|indicador de desgaste|hendidura|indicador de uso|banda de rod|frío|Kg\/cm',text,re.I):print(text)
