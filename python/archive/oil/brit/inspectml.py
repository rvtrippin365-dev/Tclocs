from lib import *
from lxml import html
for i in [20,104,107,165,172,193,208,235,293,372]:
 doc=html.fromstring((cache/str(i)).read_text())
 print(i,doc.xpath('//title/text()'))
 s=par(' '.join(doc.xpath('//div[@class="pdf"]//div[@style]/text()')))
 print(s[:140],s[-250:])
 print(re.findall(r'\b(?:[0-9][0-9]\.)?20[012][0-9]\b|\b385[0-9]{4,5}',s)[:8])
