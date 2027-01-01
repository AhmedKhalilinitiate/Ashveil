"""Generate an auditable consolidated CI plan from existing legacy workflows.
Does not modify triggers or branch protection. Fails closed for unknown setup semantics.
"""
import argparse,hashlib,json,math,re,subprocess
from pathlib import Path
import yaml
p=argparse.ArgumentParser();p.add_argument('--base-ref',required=True);p.add_argument('--source-ref');p.add_argument('--metrics');p.add_argument('--artifact-counts');p.add_argument('--out',default='research/ci-shadow-plan.json');p.add_argument('--matrix-out');p.add_argument('--shadow-timings');a=p.parse_args()
root=Path.cwd()
def git(*args):return subprocess.check_output(['git',*args],text=True).strip()
source=a.source_ref or git('rev-parse','HEAD');base=a.base_ref
subprocess.run(['git','cat-file','-e',base+'^{commit}'],check=True)
subprocess.run(['git','cat-file','-e',source+'^{commit}'],check=True)
head_delta=git('diff','--name-only',source,'HEAD').splitlines()
if any(not (p.startswith('research/') or p.startswith('.github/workflows/ci-shadow-') or p.startswith('.github/workflows/ci-consolidated')) for p in head_delta):raise ValueError('Shadow execution differs from declared source outside CI research files: '+str(head_delta))
def optional(path,default):return json.loads(Path(path).read_text()) if path else default
metrics=optional(a.metrics,[]);counts=optional(a.artifact_counts,[])
metric_by_name={w['name']:w for w in metrics};count_by_name={x['workflow']:x for x in counts}
strict=bool(a.artifact_counts)
def blob(path):
 raw=Path(path).read_bytes();return hashlib.sha1(b'blob '+str(len(raw)).encode()+bytes([0])+raw).hexdigest()
def sig(o):return json.dumps(o,sort_keys=True,separators=(',',':'))
def setup(step):
 u=step.get('uses','');r=step.get('run','')
 return bool(re.search(r'checkout|setup-node|setup-python',u)) or bool(re.match(r'^(npm install|sudo apt-get|pip install)',r)) or 'CHROME=$(command' in r
def pure(step):
 r=step['run']
 return ('python ' not in r and bool(re.search(r'node (build|mobile)\.mjs',r))) or bool(re.fullmatch(r'\s*node\s+[\w.-]+\.mjs(?:\s*&&\s*node\s+[\w.-]+\.mjs)*\s*',r))
def resolve_env(env):
 out=dict(env or {})
 for k,v in out.items():
  if v=='${{ github.event.pull_request.base.sha }}':out[k]=base
  elif '${{' in v:raise ValueError('Unsupported dynamic scope: '+k)
 return out
NPM='npm install --no-save --package-lock=false esbuild@0.28.2 three@0.178.0'
APT='sudo apt-get update && sudo apt-get install -y imagemagick'
PIP={
 'pip install playwright && python -m playwright install --with-deps chromium':'chromium',
 'pip install playwright pillow && python -m playwright install --with-deps chromium':'chromium-pillow',
 'pip install playwright':'system',
 'pip install playwright pillow':'system-pillow'}
def profile_meta(st):
 runs=[x.get('run') for x in st if 'run'in x];uses=[x.get('uses') for x in st if 'uses'in x]
 assert uses==['actions/checkout@v4','actions/setup-node@v4','actions/setup-python@v5'],uses
 for z in st:
  if z.get('uses')=='actions/setup-node@v4':assert z.get('with',{}).get('node-version')=='22',z
  if z.get('uses')=='actions/setup-python@v5':assert z.get('with',{}).get('python-version')=='3.12',z
  if z.get('uses')=='actions/checkout@v4':
   assert set(z.get('with',{}))<={'ref','fetch-depth'},z
   assert z.get('with',{}).get('ref','${{ github.event.pull_request.head.sha }}')=='${{ github.event.pull_request.head.sha }}',z
 assert NPM in runs
 modes=[PIP[r] for r in runs if r in PIP];assert len(modes)==1,runs
 mode=modes[0];fallback=[r for r in runs if 'CHROME=$(command' in r]
 assert (mode.startswith('system') and len(fallback)==1) or (mode.startswith('chromium') and not fallback),runs
 for r in runs:assert r in [NPM,APT,*PIP] or r in fallback,r
 return {'browserMode':mode,'apt':APT in runs,'fetchDepth':int(next(z for z in st if z.get('uses')=='actions/checkout@v4').get('with',{}).get('fetch-depth','1'))}
groups=[];group_map={};tasks=[];task_map={};original=[]
for f in sorted(Path('.github/workflows').glob('*.y*ml')):
 if f.name.startswith(('ci-shadow','ci-consolidated')):continue
 d=yaml.load(f.read_text(),Loader=yaml.BaseLoader)
 if not isinstance(d.get('on'),dict) or 'pull_request' not in d['on']:continue
 assert len(d.get('jobs',{}))==1,('review multi-job workflow before consolidation',str(f))
 j=next(iter(d['jobs'].values()));assert j.get('runs-on')=='ubuntu-latest' and not j.get('env') and not j.get('needs'),str(f)
 steps=j['steps']
 for z in steps:
  if z.get('uses') and not setup(z) and 'upload-artifact' not in z['uses']:raise ValueError('Unknown action '+str(z))
 for z in steps:
  if setup(z):
   assert not any(k in z for k in ('if','shell','working-directory','continue-on-error','timeout-minutes','env')),('review setup semantics',str(f),z)
 st=[{k:z[k] for k in ('uses','with','run','env') if k in z} for z in steps if setup(z)]
 meta=profile_meta(st);gkey=sig([j['runs-on'],j.get('env',{}),st])
 if gkey not in group_map:group_map[gkey]=len(groups);groups.append({'id':len(groups),'runner':j['runs-on'],'env':j.get('env',{}),'setup':st,'meta':meta,'ids':[],'workflows':[]})
 gi=group_map[gkey];g=groups[gi];g['workflows'].append(str(f))
 arts=[{'name':z['with']['name'],'paths':[v.strip() for v in z['with']['path'].splitlines() if v.strip()],'if':z.get('if'),'noFiles':z['with'].get('if-no-files-found','warn')} for z in steps if 'upload-artifact' in z.get('uses','')]
 patterns=[v for q in arts for v in q['paths']];ids=[]
 for z in steps:
  if setup(z) or 'run' not in z:continue
  assert not z.get('if') and not z.get('continue-on-error') and not z.get('timeout-minutes') and z.get('shell','bash')=='bash' and z.get('working-directory','.')=='.',('review command semantics',str(f),z)
  scope='build' if pure(z) else 'profile-'+str(gi)
  env=resolve_env(z.get('env'));key=sig([scope,z['run'],env,z.get('shell',''),z.get('working-directory',''),z.get('if','')])
  if key not in task_map:
   tid='t'+str(len(tasks)+1).zfill(3);task_map[key]=tid
   tasks.append({'id':tid,'scope':scope,'profile':gi,'run':z['run'],'env':env,'shell':z.get('shell','bash'),'workingDirectory':z.get('working-directory','.'),'name':z.get('name',z['run'].splitlines()[0]),'origins':[],'patterns':[],'durations':[]})
   if scope!='build':g['ids'].append(tid)
  tid=task_map[key];t=tasks[int(tid[1:])-1];ids.append(tid)
  t['origins'].append({'workflow':str(f),'stepName':z.get('name',z['run'].splitlines()[0]),'env':z.get('env',{}),'baselineRefs':re.findall(r'git show ([0-9a-f]{40}):([^\s]+)',z['run'])})
  t['patterns']=sorted(set(t['patterns']+patterns))
  old=metric_by_name.get(d.get('name'),{}).get('jobs',[{}])[0].get('steps',[])
  n=z.get('name','Run '+z['run'].splitlines()[0])
  t0=next((x for x in old if x['name']==n or x['name'].startswith(n[:80])),None)
  if t0 and t0.get('start') and t0.get('end'):
   from datetime import datetime
   t['durations'].append((datetime.fromisoformat(t0['end'].replace('Z','+00:00'))-datetime.fromisoformat(t0['start'].replace('Z','+00:00'))).total_seconds())
 if strict and d.get('name') not in metric_by_name:raise ValueError('Missing baseline job metrics '+str(f))
 count=count_by_name.get(d.get('name'),{}).get('count')
 if strict and arts and count is None:raise ValueError('Missing baseline artifact count '+str(f))
 original.append({'path':str(f),'name':d.get('name',str(f)),'profile':gi,'commandIds':ids,'artifacts':arts,'baselineArtifactCount':count,'baselineArtifactRun':count_by_name.get(d.get('name'),{}).get('run')})
byid={t['id']:t for t in tasks}
shadow_timing=optional(a.shadow_timings,{})
if shadow_timing:
 assert shadow_timing['sourceCommit']==source, 'Shadow measurements require same exact source'
 assert shadow_timing['baselinePullBase']==base, 'Shadow measurements require same base'
 measured=shadow_timing['seconds']
 assert all(isinstance(x,(int,float)) and math.isfinite(x) and x>0 for x in measured.values()),'Invalid measured duration'
else:measured={}
def weight(t):
 if t['id'] in measured:return measured[t['id']]
 return sum(t['durations'])/len(t['durations']) if t['durations'] else 55
jobs=[{'id':'build','profile':None,'ids':[t['id'] for t in tasks if t['scope']=='build'],'mode':'build'}]
for g in groups:
 ids=g['ids'];gi=g['id']
 if not ids:continue
 # Only split the reviewed independent visual/Godfall profiles. Keep other sequences ordered.
 reviewed=len(g['workflows'])>=6 and all(Path(f).name.startswith(('phase7-','phase8-godfall')) for f in g['workflows'])
 if reviewed:
  if measured:assert set(measured)==set(ids), 'Exact measured coverage required for reviewed profile'
  n=max(2,min(6,math.ceil(sum(weight(byid[i]) for i in ids)/390)))
  shards=[{'id':f'p{gi}_{i+1}','profile':gi,'ids':[],'mode':'worktree','weight':0} for i in range(n)]
  for tid in sorted(ids,key=lambda i:-weight(byid[i])):
   sh=min(shards,key=lambda s:s['weight']);sh['ids'].append(tid);sh['weight']+=weight(byid[tid])
  for sh in shards:sh['ids'].sort(key=ids.index);jobs.append(sh)
 else:jobs.append({'id':f'p{gi}','profile':gi,'ids':ids,'mode':'worktree'})
assert len({i for j in jobs for i in j['ids']})==len(tasks)==sum(len(j['ids']) for j in jobs)
plan={'schema':'ashveil.ci.shadow.v1','sourceCommit':source,'baselinePrHead':source,'baselinePullBase':base,'expectedFiles':{name:blob(name) for name in ['index.html','knight.html']},'groups':groups,'tasks':tasks,'jobs':jobs,'originalWorkflows':original,'strictArtifactCounts':strict,'sourceToHeadDelta':head_delta,'normalizations':['PR base expression resolves to supplied exact base; checkout to current exact source.','Shared build/Node-only commands once with pinned setup superset; browser dedup within identical setup profiles.','Only previously reviewed visual/Godfall body group split; other sequences preserved. When supplied, same-source measured shadow seconds determine shard weights.']}
Path(a.out).parent.mkdir(parents=True,exist_ok=True);Path(a.out).write_text(json.dumps(plan,indent=2))
matrix={'include':[{'id':j['id'],**groups[j['profile']]['meta']} for j in jobs if j['mode']=='worktree']}
if a.matrix_out:Path(a.matrix_out).write_text(json.dumps(matrix,separators=(',',':')))
print('CI_PLAN',len(original),'legacy workflows',sum(len(w['commandIds']) for w in original),'invocations',len(tasks),'unique bodies',len(jobs),'jobs before coverage','strict artifacts',strict)
