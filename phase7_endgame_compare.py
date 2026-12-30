"""Compare fixed-seed rank and echo runs; gate rank5 and immutable ranks."""
import ast,sys,statistics
from pathlib import Path
def load(name):return ast.literal_eval(Path(name).read_text().strip().splitlines()[-1])
old,new,oe,ne=map(load,sys.argv[1:5])
assert len(old)==len(new)==112 and len(oe)==len(ne)==84
o={tuple(x[:4]):x[4:] for x in old};n={tuple(x[:4]):x[4:] for x in new}
assert o.keys()==n.keys()
for k in o:
 if k[0] in ('rank1','rank4','rank8'):
  assert o[k][:4]==n[k][:4],(k,o[k],n[k])
def count(rows,rank,kind):return sum(x[4] for x in rows if x[0]==rank and x[2]=='Nightfall' and x[3]==kind)
print('Rank5 reactive clears',count(old,'rank5','react'),'->',count(new,'rank5','react'))
print('Rank5 attack-only clears',count(old,'rank5','attack'),'->',count(new,'rank5','attack'))
assert count(new,'rank5','react')>=32
assert count(new,'rank5','attack')<count(old,'rank5','attack')
for a,b in zip(oe,ne):
 assert a[:4]==b[:4] and b[4]==2==a[4],(a,b)
 if a[3]==1:assert a[5]==b[5]
 else:assert b[5]>a[5]
for rank in [4,8]:
 for diff in ['Hunt','Nightfall']:
  camp=[x for x in old if x[0]=='rank'+str(rank) and x[2]==diff and x[3]=='react']
  cg=statistics.mean(x[6] for x in camp);ct=statistics.mean(x[8] for x in camp)
  def rates(rows):return [round((cg+statistics.mean(x[5] for x in rows if x[:1]==[rank] and x[2]==diff and x[3]==i))/(ct+statistics.mean(x[6] for x in rows if x[:1]==[rank] and x[2]==diff and x[3]==i)),2) for i in [1,2,3]]
  print(rank,diff,'estimated full-loop gold/sec before',rates(oe),'after',rates(ne))
print('PASS fixed payouts, all 168 rematches cleared per build, unchanged rank1/4/8 and rank5 strategy separation')
