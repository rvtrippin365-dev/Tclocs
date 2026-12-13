from match import *
from jobs import collect
for n in [198,142,143]:load('2b',n)
for n in [80,81]:load('84c',n)
collect({374:[290,291,292],341:[167],214:[11,34],353:[7]})
for n in [372,319,291]:
 d=html.fromstring(Path(f'../pages/374-{n}').read_text())
 u=d.xpath('//link[@as="image" and @rel="preload"]/@href')[0]
 subprocess.run(['curl','-fsSL','--max-time','15',u,'-o',f'374-{n}.jpg'])
