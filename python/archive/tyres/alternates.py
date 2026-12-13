from mlpages import *
aurls={i:'https://scootergrisen.org/scooterhjemmeside/download/'+b+'_brugermanual.pdf' for i,b in [(188,'derbi_senda'),(369,'gilera_stalker'),(139,'peugeot_ludix'),(79,'peugeot_vivacity'),(790,'peugeot_vivacity3'),(338,'tgb_city2t_br_bh_ge')]}
aurls.update({i:'https://www.manualslib.com/manual/'+u+'.html' for i,u in [(246,'3847360/Lexmoto-Echo-50-E4'),(299,'3975551/Lexmoto-Lj125t-18a'),(318,'893807/Peugeot-Vivacity'),(1881,'3170322/Derbi-Senda-50-Drd-Racing-X-Treme'),(1391,'1031556/Peugeot-Ludix-4t'),(219,'4177010/Piaggio-Vespa-P125x'),(2191,'808659/Piaggio-Vespa-P125x'),(2192,'998362/Piaggio-Vespa-P125x'),(3691,'2599053/Gilera-Stalker-50'),(3692,'1050227/Gilera-Stalker-50')]})
for i,u in aurls.items():mlbikes[i+10000]={'url':u}
def go(i):
 u=aurls[i];k=i+10000
 p=Path('cache/'+str(k))
 download(u,p)
 if not p.exists():return
 if u.endswith('.pdf'):subprocess.run(['pdftotext','-layout',str(p),str(p)+'.txt'],capture_output=True)
 else:getindex(k)
if __name__=='__main__':
 with f.ThreadPoolExecutor(3) as ex:list(ex.map(go,aurls))
