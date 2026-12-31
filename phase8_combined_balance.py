"""Strict legacy-control comparison plus enabled-combat main-vs-Godfall parity."""
import ast,os,subprocess,sys,statistics
from pathlib import Path
def sample(script,page,legacy=False):
    env={**os.environ,'ASH_TEST_LEGACY':'1' if legacy else '0'}
    output=subprocess.check_output([sys.executable,script,page],env=env,text=True)
    return ast.literal_eval(output.strip().splitlines()[-1])
def save(name,matrix):
    Path(name).write_text(repr(matrix)+'\n')
a,b,c=sys.argv[1:4]
# Reproduce old balance contracts without a new combat feature changing the experiment.
legacy_before=sample('phase7_balance.py',a,True)
legacy_after=sample('phase7_balance.py','index.html',True)
save('/tmp/phase7-legacy-before.txt',legacy_before);save('/tmp/phase7-legacy-after.txt',legacy_after)
subprocess.run([sys.executable,'phase7_compare.py','/tmp/phase7-legacy-before.txt','/tmp/phase7-legacy-after.txt'],check=True)
rank_before=sample('phase7_rank_sim.py',b,True);rank_after=sample('phase7_rank_sim.py','index.html',True)
echo_before=sample('phase7_echo_sim.py',b,True);echo_after=sample('phase7_echo_sim.py','index.html',True)
for name,m in [('rank-old',rank_before),('rank-new',rank_after),('echo-old',echo_before),('echo-new',echo_after)]:save('/tmp/'+name+'.txt',m)
subprocess.run([sys.executable,'phase7_endgame_compare.py','/tmp/rank-old.txt','/tmp/rank-new.txt','/tmp/echo-old.txt','/tmp/echo-new.txt'],check=True)
# Enabled combat: use the current production combat code as the reference.
rank_main=sample('phase7_rank_sim.py',c);rank_combined=sample('phase7_rank_sim.py','index.html')
echo_main=sample('phase7_echo_sim.py',c);echo_combined=sample('phase7_echo_sim.py','index.html')
assert len(rank_main)==len(rank_combined)==112 and len(echo_main)==len(echo_combined)==84
def equal(rowsA,rowsB):
    for x,y in zip(rowsA,rowsB): assert x[:8]==y[:8] if len(x)==9 else x[:6]==y[:6],(x,y)
equal(rank_main,rank_combined);equal(echo_main,echo_combined)
print('PASS active resonance: exact per-style wins, clean clears, gold, XP and echo payout on current-main vs combined; timings are diagnostic',flush=True)
for rank in ['rank1','rank4','rank5','rank8']:
    def count(rows,kind):return sum(x[4] for x in rows if x[0]==rank and x[2]=='Nightfall' and x[3]==kind)
    print(rank,'active resonance aware/attack',count(rank_combined,'react'),count(rank_combined,'attack'),'of 35; legacy aware/attack',count(rank_after,'react'),count(rank_after,'attack'),flush=True)
# Keep absolute historical acceptance floors. If active resonance lowers them we must
# not quietly loosen the gate; report and investigate the actual combat balance.
assert all(x[4]==2 for x in echo_combined),'Active resonance caused a rematch failure'
assert sum(x[4] for x in rank_combined if x[0]=='rank5' and x[2]=='Nightfall' and x[3]=='react')>=32,'Active rank5 reactive survival below 32/35'
assert sum(x[4] for x in rank_combined if x[0]=='rank8' and x[2]=='Nightfall' and x[3]=='react')>=31,'Active rank8 reactive survival below 31/35'
