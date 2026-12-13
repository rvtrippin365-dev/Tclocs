from pathlib import Path
import json
gr='https://scootergrisen.org/scooterhjemmeside/download/piaggio_teknisk_manual.pdf#page='
def gilera(scope,front,rear):
 return dict(scope=scope,p=[['Standard',front+' bar',rear+' bar']],ref='Piaggio Ltd, Gilera Tyres & Wheels, July 2003, PDF p. 80',url=gr+'80',note='Match both model and chassis prefix. Confirm the rear setting for your load in the handbook.',reason='The tyre chart gives no tread depth limit.')
found={
 138:dict(scope='Typhoon 50 two-stroke, Finnish handbook',p=[['Cold','1.3 bar','1.8 bar']],ref='PDF pp. 18, 31 (printed p. 16 for tyre checks)',url='https://archive.org/download/piaggio-typhoon-50-manual-fin/Piaggio%20Typhoon%202005%20suomi.pdf#page=18',wear='Replace tyres when the wear indicators are level with the tread. Check for cuts and uneven wear.',reason='The handbook refers to the local minimum tread depth.'),
 179:gilera('DNA 125, chassis ZAPM26, 2000–2003 chart','2.0','2.2–2.5'),
 390:gilera('Runner VXR 180, chassis ZAPM24, 2000–2003 chart','1.4','1.6–2.2'),
 219:dict(scope='Vespa PX 200 E, VSX1T, Italian handbook 211350 (101149/8403)',p=[['Rider only','1.5 atm','1.75 atm'],['With passenger','1.5 atm','3 atm']],ref='PDF pp. 5, 15 (printed pp. 14–15 and back cover)',url='https://archive.org/download/vespa_px125_150_200e/vespa_px125_150_200e.pdf#page=5',note='Pressures are in atmospheres (atm). Other editions give different values. Verify the exact handbook before use.',reason='No numeric tread limit was found in this handbook.')
}
Path('extra/chart.json').write_text(json.dumps(found,indent=2,ensure_ascii=False))
def chart81(scope,pressures,extra=''):
 return dict(scope=scope,p=pressures,ref='Piaggio & Vespa Tyres & Wheels, March 2003, PDF pp. 80–81',url=gr+'81',note=extra+'Match the model and chassis prefix. The companion table on p. 80 uses bar. Page 81 omits the unit, so confirm the pressure and load in the handbook.',reason='The tyre chart gives no tread depth limit.')
possible={
 173:chart81('Typhoon 125 two-stroke, chassis ZAPM02 only',[['ZAPM02 only','1.3 bar','1.8–2.5 bar']],'These figures do not cover the four-stroke model. '),
 266:chart81('Skipper 125 models in the March 2003 chart',[['Skipper 125 CSM1T','1.3 bar','1.8–2.3 bar'],['Skipper LX 125 ZAPM12','1.4 bar','1.6–1.8 bar'],['Skipper ST 125 4T ZAPM21','1.4 bar','1.6–1.8 bar']]),
 315:chart81('Zip 125 four-stroke, chassis ZAPM25 only',[['ZAPM25 only','1.6 bar','2.0 bar']])
}
Path('extra/chart81.json').write_text(json.dumps(possible,indent=2,ensure_ascii=False))
