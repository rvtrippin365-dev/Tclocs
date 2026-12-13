from jobs import *
more=[(244,n) for n in (64,65,66)]+[(258,87),(284,87),(258,45),(284,45),(395,26),(395,27),(333,3),(244,4),(244,5)]
while len(Path('yamaha/log').read_text().splitlines())<len(sum(plan.values(),[])):time.sleep(1)
with f.ThreadPoolExecutor(2) as ex: list(ex.map(lambda a:process(*a),more))
