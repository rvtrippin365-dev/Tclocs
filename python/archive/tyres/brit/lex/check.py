from lex import *
for p in Path('.').glob('*.url'):
 k=p.with_suffix('')
 if k.exists() and ' 200 ' in ' '+p.read_text() and 'https://www.lexmoto.com/models/' in p.read_text():
  d=html.fromstring(k.read_bytes())
  fields=d.xpath('//div[text()="Tyre Size Front" or text()="Tyre Size Rear" or contains(text(),"Tyre Pressure")]/following-sibling::div[1]')
  print(str(k),d.xpath('string(//title)')[:48],'|', ' / '.join(a.text_content().strip() for a in fields), [a.strip() for a in d.xpath('//text()[not(ancestor::script) and not(ancestor::style)]') if re.search(r'\d\s*(kpa|psi|bar)|pressure|tread',a,re.I)])
