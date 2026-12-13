from pathlib import Path
p=Path('build.py')
s=p.read_text().replace('from fetch import *','from bmwpdf import *\nreplaceurl={140:"F_0175_ST_1003_F650GS_01.pdf",164:"R_0441_ST_1002_R1150GS_R1150Adv_01.pdf",274:"R_0417_WA_0902_R850-1150RT_01.pdf"}')
s=s.replace("link=base(alt or i)","link=urlroot+'PDF/'+replaceurl[i] if i in replaceurl else base(alt or i)").replace("path=tc/f'cache/{i}.txt'","path=Path(replaceurl[i]+'.txt') if i in replaceurl else tc/f'cache/{i}.txt'")
s=s.replace("API SF, SG or SH · or CCMC G4 or G5","API SF, SG or SH / CCMC G4 or G5").replace("alt='140E',",'').replace('ManualsLib p. 70 (printed p. 68)','PDF p. 70 (printed p. 68)')
s=s.replace('save(279,144',"""for i,p,sc in [(164,76,'R 1150 GS and GS Adventure · October 2002 GB maintenance instructions'),(274,71,'R 1150 RT · April 2003 GB maintenance instructions')]:
 save(i,p,'SAE 20W-50 or SAE 15W-50','API SF, SG or SH / CCMC G4 or G5','Use HD oil without additives. 20W-50 from −10 °C or 15W-50 from −15 °C. See the temperature chart for other grades.',scope=sc,ref=f'PDF p. {p} (printed p. {p-2})')
save(279,144""")
p.write_text(s)
