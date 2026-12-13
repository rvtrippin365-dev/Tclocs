from sources import *
sources.update({ k: prefix+v for k,v in {
'Beta':'commons/9/95/Logo_Betamotor.svg',
'Benelli':'en/f/f3/Benelli_logo.svg',
'Kymco':'commons/5/55/KYMCO_logo.svg',
'Derbi':'en/f/f7/Derbilogo.png',
'Indian':'commons/c/c3/Indian_Motorcycle_logo.svg',
'Lifan':'en/d/d0/Lifan_Motors_Logo_2019.png',
'Husqvarna':'commons/6/6c/Husqvarna_Logo.png',
'Sur-Ron':'commons/1/1e/Sur-Ron_Logo_1a.svg',
'Taiwan Golden Bee':'commons/3/30/TGB_NEW_LOGO.jpg'}.items()})
more={
'Triumph3':'https://www.triumphmotorcycles.co.uk/media-library/misc/misc-images/logo.svg',
'Triumph4':'https://www.triumphmotorcycles.co.uk/favicon.ico',
'AJS':'https://static.wixstatic.com/media/0b4af1_8c7a55fa284543058256a5cf76b5112c~mv2.png',
'Keeway':'https://www.keeway.com/apple-touch-icon.png',
'Lexmoto':'https://www.lexmoto.com/icon.svg',
'Lexmoto2':'https://www.lexmoto.com/assets/lexmoto/logo-mobile.svg',
'Kawasaki3':'https://www.kawasaki.co.uk/content/dam/kawasaki/global/icons/kawasaki-icon-192x192.png',
'Royal Alloy':'https://royalalloy.co.uk/cdn/shop/files/favicon-02.png',
'Mutt':'https://muttmotorcycles.com/cdn/shop/files/favicon_b6b2d617-8cc1-4c0d-9934-a6aeed8c9729.png',
'Vmoto':'https://vmoto.com/assets/_152x152_crop_center-center_100_none/Favicon-Vmoto.png',
'Sur-Ron2':'https://cdn.sur-ron.com/assets/favicon-196x196.png',
'Zontes':'https://zontes.co.uk/wp-content/uploads/2021/08/favicon.png',
'KTM2':'https://www.ktm.com/icon-180x180.png'}
sources.update(more)
if __name__=='__main__':
 with ThreadPoolExecutor(max_workers=3) as pool: list(pool.map(prepare,more))
 for t,u in sources.items():
  if u.startswith(prefix) and t!='Suzuki2' and not os.path.exists(t+'.clean.png'):prepare(t);sleep(1.6)
 compose([k+'.clean.png' for k in sources],out='all2.png')
