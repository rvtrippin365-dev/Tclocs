from lex import *
out={}
def add(i,k,name,f,r):
 url=Path(k+'.url').read_text().strip().split()[1]
 d=html.fromstring(Path(k).read_bytes())
 tyre=[a.text_content().strip() for a in d.xpath('//div[text()="Tyre Size Front" or text()="Tyre Size Rear"]/following-sibling::div[1]')]
 assert len(tyre)==2
 assert all(s.lower().endswith(str(num)+'kpa') for s,num in zip(tyre,[f,r]))
 out[str(i)]={'p':[['Standard',str(f)+' kPa',str(r)+' kPa']],'scope':name,'url':url,'ref':'Manufacturer specification, Tyre Size Front and Tyre Size Rear','reason':'No tread limit was found in the specifications.','note':'From Lexmoto’s specification page. Confirm the cold settings for your load in your handbook.'}
add(393,'vixen','Vixen HT125-8, 3.25-18-4PR front and 100/90-16-4PR rear',225,225)
Path('../../extra/lexmoto.json').write_text(json.dumps(out,indent=2,ensure_ascii=False))
