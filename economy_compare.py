"""Deterministic paired release acceptance; no new failures, protected pacing."""
import json,sys
from statistics import median
from pathlib import Path
def read(path):
 rows=json.loads(Path(path).read_text());result={}
 for r in rows:
  key=(r['k'],r['style'],r['level'],r['night'],r['seed'])
  assert key not in result,key
  assert not r['fault'] and r['gold']>=0 and r['xp']>=0,r
  result[key]=r
 return result
old,new=map(read,sys.argv[1:3])
assert len(old)==len(new)==280 and old.keys()==new.keys()
for key,a in old.items():
 z=new[key]
 assert all(a['fixture'][v]==z['fixture'][v] for v in ['talents','gear','worn']),key
 assert not a['alive'] or z['alive'],('new survival regression',key,a,z)
for level in [1,5,10,25]:
 for night in [False,True]:
  a=[v for v in old.values() if v['level']==level and v['night']==night]
  z=[v for v in new.values() if v['level']==level and v['night']==night]
  assert len(a)==len(z)==35
  assert median(v['endLevel']-level for v in z)<=median(v['endLevel']-level for v in a)
  assert median(v['kills'] for v in z)>=.85*median(v['kills'] for v in a)
  if level==25:
   assert median(v['xp'] for v in z)<=.5*median(v['xp'] for v in a)
   assert median(v['gold'] for v in z)<=.7*median(v['gold'] for v in a)
print('CONTROLLED_ECONOMY_GATE',len(old),'paired cases; baseline alive',sum(v['alive'] for v in old.values()),'candidate alive',sum(v['alive'] for v in new.values()),'no new failures; pacing and kill throughput gates passed')
