import sys,subprocess
from pathlib import Path
for n in (sys.argv[1:] or [f.stem for f in Path('.').glob('*.png') if not f.name.startswith('sh')]):
 if not Path(n+'.jpg').exists():subprocess.run(['convert',n+'.png','-resize','850x880>',n+'.jpg'])
