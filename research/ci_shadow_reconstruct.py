"""Reconstruct one historical-name artifact from downloaded shadow proof files."""
import argparse,hashlib,json,shutil
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--plan',default='research/ci-shadow-plan.json');p.add_argument('--results',required=True);p.add_argument('--workflow',required=True);p.add_argument('--output',required=True);a=p.parse_args()
plan=json.loads(Path(a.plan).read_text());w=[x for x in plan['originalWorkflows'] if x['name']==a.workflow or x['path']==a.workflow]
if len(w)!=1:raise SystemExit('Supply exact unique workflow name/path')
w=w[0];out=Path(a.output);out.mkdir(parents=True,exist_ok=False);records={};locations={}
for receipt in Path(a.results).rglob('receipts.json'):
 for r in json.loads(receipt.read_text()):
  if r['id'] in records:raise SystemExit('Duplicate command receipt')
  if r['returncode'] or r['error']:raise SystemExit('Failed command receipt '+r['id'])
  records[r['id']]=r;locations[r['id']]=receipt.parent
files={}
for tid in w['commandIds']:
 if tid not in records:raise SystemExit('Missing receipt '+tid)
 for name,f in records[tid]['artifacts'].items():files[name]=(f,locations[tid])
def matches(path,patterns):
 return any(path==x.rstrip('/') or (x.endswith('/') and path.startswith(x)) for x in patterns)
for spec in w['artifacts']:
 target=out/spec['name'];target.mkdir()
 for name,(f,loc) in files.items():
  if not matches(name,spec['paths']):continue
  dest=target/name
  if not dest.resolve().is_relative_to(target.resolve()):raise SystemExit('Unsafe artifact path')
  source=loc/'blobs'/f['sha256'];h=hashlib.sha256()
  with source.open('rb') as fh:
   for b in iter(lambda:fh.read(1024*1024),b''):h.update(b)
  if h.hexdigest()!=f['sha256'] or source.stat().st_size!=f['size']:raise SystemExit('Artifact verification failed '+name)
  dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(source,dest)
 print(spec['name'],sum(1 for x in target.rglob('*') if x.is_file()),'verified files')
