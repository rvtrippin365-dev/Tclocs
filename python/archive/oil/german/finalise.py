from pathlib import Path
p=Path('build.py')
s=p.read_text()
s=s.replace('results={}m','results={}m').replace('results={}\n',"""replaceurl.update({int(k):v for k,v in json.loads(Path('direct.json').read_text()).items()})
replaceurl[279]='K_0509_RM_0509_K1300S_07.pdf'
results={}
""")
s=s.replace(" row={'grade':grade", """ if i in replaceurl and not ref:
  printed=p-(6 if i in [35,60,101] else 2)
  ref=f'PDF p. {p} (printed p. {printed})'
 row={'grade':grade""")
s=s.replace("ref='ManualsLib pp. 201, 258'", "ref='PDF pp. 201, 258 (printed pp. 199, 256)'")
s=s.replace("if i==247:note='Do not use oil additives.'","""if i==247:
  note='Do not use oil additives.'
  kw['scope']='K 1600 GT · US, September 2014 edition'
 if i==66:kw['scope']='R 1300 GS · US, February 2023 edition'
 if i==185:kw['scope']='R 1250 RT · US, August 2019 edition'""")
s=s.replace("F 900 XR · 2019 handbook","F 900 XR · November 2019 edition")
s=s.replace("if i==350:", "if i==2:kw['scope']='R 1200 GS · US, June 2016 edition'\n if i==350:")
k=s.index('save(279,144')
end=s.index('\n',k)
s=s[:k]+"""save(279,142,'SAE 5W-40 or SAE 10W-50','API SJ or higher · JASO MA or higher','Both grades apply from −20 °C in this edition. BMW corrected the original oil table. Check your edition for earlier bikes.',scope='K 1300 S · US, May 2009 edition')
evidence.append('  BMW K_0509_RM_0908_K1300S_07.pdf p. 175 corrects the earlier p. 140 with API SJ+ and JASO MA+ and these two viscosities but a printed limit of ≥20 °C. May 2009 UK and US editions not assumed interchangeable. US May 2009 p. 140 explicitly gives ≥−4 °F / ≥−20 °C, used for this scoped entry.')"""+s[end:]
p.write_text(s)
