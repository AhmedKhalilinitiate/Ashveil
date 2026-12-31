"""Shadow-only CI command executor. Never changes production workflows or user data."""
import argparse,glob,hashlib,json,os,shutil,subprocess,tempfile,time
from pathlib import Path
parser=argparse.ArgumentParser();parser.add_argument('--plan',default='research/ci-shadow-plan.json');parser.add_argument('--job',required=True);args=parser.parse_args()
root=Path.cwd().resolve();plan=json.loads((root/args.plan).read_text());job=next(j for j in plan['jobs'] if j['id']==args.job);tasks={t['id']:t for t in plan['tasks']}
proof=root/'shadow-proof'/args.job;blobs=proof/'blobs';blobs.mkdir(parents=True,exist_ok=True);receipts=[]
def git_blob(path):
 data=path.read_bytes();return hashlib.sha1(b'blob '+str(len(data)).encode()+bytes([0])+data).hexdigest()
def verify_pages(wt):
 return {name:git_blob(wt/name) for name,expected in plan['expectedFiles'].items() if (wt/name).is_file()}
def capture(wt,patterns):
 files={}
 for pattern in patterns:
  p=Path(pattern)
  if p.is_absolute() or '..' in p.parts:raise ValueError('Unexpected artifact path '+pattern)
  for found in wt.glob(pattern):
   candidates=[found] if found.is_file() else list(found.rglob('*')) if found.is_dir() else []
   for f in candidates:
    if not f.is_file() or f.is_symlink():continue
    rel=f.relative_to(wt).as_posix()
    if job['mode']!='build' and rel in plan['expectedFiles']:continue
    # All paths are public repository test artifacts, never private saves.
    h=hashlib.sha256()
    with f.open('rb') as fh:
     for block in iter(lambda:fh.read(1024*1024),b''):h.update(block)
    digest=h.hexdigest();dest=blobs/digest
    if not dest.exists():shutil.copyfile(f,dest)
    files[rel]={'sha256':digest,'size':f.stat().st_size}
 return files
for taskid in job['ids']:
 t=tasks[taskid];temp=None;wt=root;rc=1;started=time.monotonic();files={};before={};after={};err=None
 print('::group::'+taskid+' '+t['name'],flush=True);print(t['run'],flush=True)
 try:
  if job['mode']!='build':
   temp=Path(tempfile.mkdtemp(prefix='ashveil-shadow-',dir=os.getenv('RUNNER_TEMP')));wt=temp/'checkout'
   subprocess.run(['git','-C',str(root),'worktree','add','--detach',str(wt),'HEAD'],check=True)
   if (root/'node_modules').exists() and not (wt/'node_modules').exists():(wt/'node_modules').symlink_to(root/'node_modules',target_is_directory=True)
  before=verify_pages(wt);assert before==plan['expectedFiles'],('source page mismatch',taskid,before)
  cwd=(wt/t['workingDirectory']).resolve();assert cwd.is_relative_to(wt)
  env=os.environ.copy();env.update({k:str(v) for k,v in t['env'].items()})
  rc=subprocess.run(['bash','--noprofile','--norc','-e','-o','pipefail','-c',t['run']],cwd=cwd,env=env).returncode
  after=verify_pages(wt)
  if after!=plan['expectedFiles']:raise AssertionError(('post-command generated page mismatch',taskid,after))
  files=capture(wt,t['patterns'])
 except Exception as exc:
  rc=rc or 1;err=str(exc);print('SHADOW_EXCEPTION',taskid,err,flush=True)
 finally:
  if temp:
   subprocess.run(['git','-C',str(root),'worktree','remove','--force',str(wt)],check=False)
   shutil.rmtree(temp,ignore_errors=True)
 record={'id':taskid,'job':args.job,'returncode':rc,'seconds':round(time.monotonic()-started,3),'pageBefore':before,'pageAfter':after,'artifacts':files,'error':err}
 receipts.append(record);(proof/'receipts.json').write_text(json.dumps(receipts,indent=2))
 print('SHADOW_RECORD',taskid,'rc',rc,'seconds',record['seconds'],'files',len(files),flush=True);print('::endgroup::',flush=True)
if any(r['returncode'] or r['error'] for r in receipts):raise SystemExit(1)
