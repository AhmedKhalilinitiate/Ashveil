"""Live combat must reproduce the PR base across the entire endgame matrix."""
import ast
import os
import subprocess
import sys

def simulate(script, page):
    data = subprocess.check_output(
        [sys.executable, script, page], text=True,
        env={**os.environ, 'ASH_TEST_LEGACY': '0'})
    return ast.literal_eval(data.strip().splitlines()[-1])

for script, size in [('phase7_balance.py', 56), ('phase7_rank_sim.py', 112),
                     ('phase7_echo_sim.py', 84)]:
    base = simulate(script, sys.argv[1])
    candidate = simulate(script, 'index.html')
    assert len(base) == len(candidate) == size, (script,len(base),len(candidate))
    for before, after in zip(base, candidate):
        assert before == after, (script, before, after)
    if size == 112:
        for rank, floor in [('rank5',32), ('rank8',31)]:
            wins = sum(r[4] for r in candidate if r[0]==rank and r[2:4]==['Nightfall','react'])
            assert wins >= floor, (rank,wins,floor)
    if size == 84:
        assert all(row[4]==2 for row in candidate), 'Rematch loss'
    print(script, size, 'active combat rows matched', flush=True)
