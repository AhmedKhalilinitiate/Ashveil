"""Compare the exact same seed/loadout/controller matrix before and after tuning."""
import ast,sys
from pathlib import Path
before,after=[ast.literal_eval(Path(name).read_text().strip().splitlines()[-1]) for name in sys.argv[1:]]
assert len(before)==len(after)==56
old={tuple(x[:4]):x[4:] for x in before}
new={tuple(x[:4]):x[4:] for x in after}
assert old.keys()==new.keys()
for key in old:
 if key[0]=='rank1-level8':
  assert new[key][:4]==old[key][:4],(key,old[key],new[key])
def count(data,controller):
 return sum(row[4] for row in data if row[0]=='rank8-level20' and row[2]=='Nightfall' and row[3]==controller)
print('rank8 Nightfall aware clears',count(before,'react'),'->',count(after,'react'),'out of 35')
print('rank8 Nightfall attack-only clears',count(before,'attack'),'->',count(after,'attack'),'out of 35')
assert count(after,'react')>=31,'Reactive survival fell below 31/35'
assert count(after,'attack')<count(before,'attack'),'Rank8 pressure failed to reduce attack-only clears'
print('PASS rank1 equivalent and high-rank challenge separates response strategies')
