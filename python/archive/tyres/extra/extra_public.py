from refs import *
sites=['https://www.check-vehicle-recalls.service.gov.uk/documents/RecallsFile.csv','https://vmoto.co.uk/faqs/','https://vmoto.co.uk/warranty/','https://www.gov.uk/plug-in-vehicle-grants/motorcycles-and-mopeds','https://www.vmoto.co.uk/bike/cpx/','https://vmoto.co.uk/dealerships/','https://www.bike-parts-honda.com/honda-motorcycle/125-SCOOTER/DYLAN','https://www.scooterwest.com/','https://www.motorcyclespareparts.eu/en/honda-parts/scooters','https://www.manua.ls/motorcycles/honda']
for j,site in enumerate(sites):
 if j==0:
  subprocess.run(['curl','-fsSL','--max-time','25','--max-filesize','27000000',site,'-o','safety.csv']);continue
 doc=get('public'+str(j)+'.html',site)
 if doc is not None:
  for a in doc.xpath('//a[@href]'):
   s=a.get('href')+' '+' '.join(a.text_content().split())
   if re.search(r'\bcpa\b|ses.?125|dylan|manual|9D',s,re.I):print(s[:235])
