from mlpages import *
priority=defaultdict(int)
for i,b in mlbikes.items():
 idx={int(a.split()[0]):a for a in Path('index/'+str(i)+'.txt').read_text().lower().splitlines()}
 if not idx:continue
 def add(k,s):
  if k>1 and k<=max(idx):priority[i,k]=max(s,priority[i,k])
 for n,s in idx.items():
  tire=bool(re.search(r't[yi]res?\b|tread',s))
  if re.search(r'(?<!\d)(?:[1-3]\d\d\s*kpa|[1-4]\d\s*p\.?s\.?i|[1-3][\.,]\d\d?\s*bar)',s):add(n,10 if tire or n>max(idx)*.82 else 4)
  if re.search('tread depth|minimum tread|tread wear|tyre wear|tire wear|tread groove|depth of tread',s):add(n,9)
  if re.search(r'\d+ (?:[\w ]{0,28})?(?:t[yi]res?\b|wheels and t[yi]res?)',s) and len(s)<125:
   add(n,8)
   if b['make']=='BMW':add(n+1,9);add(n+2,6)
   if b['make'] in ('Yamaha','Suzuki','Ducati','Piaggio','KTM','Royal Enfield','Aprilia','Triumph'): add(n+1,7)
  if re.search(r't[yi]re (?:air |inflation )?pressure|t[yi]re inflation|inflation pressure|air pressure \(cold\)',s) and not re.search('tpc|monitor|control|warning (?:light|lamp)|sensor|fault|tpms|rdc',s):add(n,8)
  if 'specifications' in s and b['make']=='Honda' and n>max(idx)*.71 and len(s)<100:
   for j in [1,2,0]:add(n+j,8-j)
  if b['make']=='BMW':
   add(max(idx),9)
   if n>max(idx)*.60 and re.search('rear wheel design|rear wheel rim|rear-wheel rim|wheel sizes',s):add(n+1,8);add(n,9)
  if tire and 'pressure' in s and not re.search('tpc|control|tpms|rdc|sensor|monitor',s):add(n,5)
tasks=sorted(priority,key=lambda k:-priority[k])
if __name__ == '__main__':
    print(len(tasks),flush=True)
    def call(k):
     i,n=k
     try:t=page(i,n)
     except Exception as e:print(e,flush=True);return
     print(i,n,len(t),flush=True)
     time.sleep(.38)
    with f.ThreadPoolExecutor(5) as ex:list(ex.map(call,tasks))
