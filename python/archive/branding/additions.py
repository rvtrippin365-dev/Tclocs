from extend import *
extras={'Hyosung':'https://www.hyosung-motors.de/fileadmin_hyosung/HYOSUNG_Logo/HYOSUNG_Logo_blau.svg','Hyosung2':'https://www.hyosung-motors.de/fileadmin_hyosung/HYOSUNG_Logo/HYOSUNG_Element.svg','ZNEN':'https://www.znen.com/data/image/2023/06/16/25153_ueyl_5217.png','LML':'https://images.squarespace-cdn.com/content/v1/631f031f841f9516b44d8878/e7a079dc-dedd-45dd-ad42-b5d8f055bdf9/favicon.ico?format=100w',
'TGB':'https://www.tgb.com.tw/images/logo.svg',
'TGB2':'https://www.tgb.com.tw/images/favicon/favicon.svg',
'RE':'https://www.royalenfield.com/content/dam/re-platform-images/favicon/favicon-128x128.png',
'Longjia':'https://www.longjia.com.cn/static/images/logo.png',
'Longjia2':'https://www.longjia.com.cn/static/images/favicon.ico',
'Vmoto3':'https://vmoto.com/assets/resources/LOGOTIPO-VMOTO-ORIZZONTALE-NEGATIVO-BICROMATICO-1.png',
'Vmoto2':prefix+'en/0/01/Vmoto_logo.png',
'Surron3':prefix+'commons/1/1e/Sur-Ron_Logo_1a.svg'}
sources.update(extras)
if __name__=='__main__':
 with ThreadPoolExecutor(max_workers=4) as pool:list(pool.map(prepare,extras))
 compose([k+'.clean.png' for k in extras],out='extras.png')
