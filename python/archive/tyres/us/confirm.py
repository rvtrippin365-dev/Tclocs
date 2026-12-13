from pages import *
for group in [list(starts)]:
 result=Image.new('RGB',(900,len(group)*206),'#f6f6f6')
 for index,i in enumerate(group):
  n=starts[i]
  if i=='259':n=120
  a,b=[Image.open(f'us/k{i}-p{j}.jpg') for j in (n,n+1+int(i=='259'))]
  a=a.resize((900,638)); b=b.resize((900,638))
  y=index*206
  if i=='132': a=a.crop((0,141,434,330))
  elif i=='259': a=a.crop((445,303,877,618));a.thumbnail((435,196))
  else:a=a.crop((429,305,870,492))
  b=b.crop((0 if i=='259' else 429,42,436 if i=='259' else 871,243))
  result.paste(a,(8,y));result.paste(b,(450,y))
  ImageDraw.Draw(result).text((4,y+5),str(i),fill='red')
 result.save('us/allnew.jpg',quality=95)
