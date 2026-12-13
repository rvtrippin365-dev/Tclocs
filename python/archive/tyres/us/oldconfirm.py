from pages import *
records=[(61,124,'L','L'),(116,134,'L','L'),(242,127,'R','L'),(383,136,'L','L'),(199,149,'L','R'),(63,112,'L','R'),(62,142,'L','R'),(259,120,'R','L')]
result=Image.new('RGB',(890,len(records)*214),'#eeeeee')
for k,(i,n,s,t) in enumerate(records):
 a=Image.open(f'us/k{i}-p{n}.jpg').resize((900,638));b=Image.open(f'us/k{i}-p{n+(2 if i==259 else 1 if t=="L" else 0)}.jpg').resize((900,638))
 y=k*214
 x=0 if s=='L' else 440
 v=0 if t=='L' else 440
 r=409 if i!=259 else 300
 z=374 if t=='R' or i in [242,383] else 10
 a=a.crop((x,r,x+438,632));a.thumbnail((440,210))
 b=b.crop((v,z,v+440,z+245));b.thumbnail((440,211))
 result.paste(a,(0,y));result.paste(b,(447,y));ImageDraw.Draw(result).text((394,y),str(i),fill='red')
result.save('us/recheck.jpg',quality=95)
