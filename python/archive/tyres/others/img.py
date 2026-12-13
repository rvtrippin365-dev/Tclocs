from fetch import *
from PIL import Image
import io
for x in sys.argv[1:]:
 if not Path(f"pages/{x}").exists():continue
 d=html.fromstring(Path(f'pages/{x}').read_text())
 url=d.xpath('//link[@as="image"]/@href')[0]
 path=Path(f'others/{x}.jpg')
 download(url,path)
 if path.exists():
  im=Image.open(path)
  print(x,im.size,path.stat().st_size,flush=True)
 else:print(x,path.name,Path(str(path)+'.info').read_text(),flush=True)
 time.sleep(.6)
