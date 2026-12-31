"""Verify all shadow commands and reconstructed legacy artifact counts."""
import argparse,hashlib,json
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--plan',default='research/ci-shadow-plan.json');p.add_argument('--results',default='shadow-results');a=p.parse_args()
plan=json.loads(Path(a.plan).read_text());root=Path(a.results);records={};errors=[];verified_blobs=set()
for receipt in root.rglob('receipts.json'):
 for r in json.loads(receipt.read_text()):
  tid=r['id']
  if tid in records:errors.append('Duplicate receipt '+tid)
  records[tid]=r
  for name,f in r['artifacts'].items():
   pth=receipt.parent/'blobs'/f['sha256']
   if not pth.is_file() or pth.stat().st_size!=f['size']:errors.append('Missing or wrong-size '+tid+':'+name);continue
   k=str(pth.resolve())
   if k not in verified_blobs:
    h=hashlib.sha256()
    with pth.open('rb') as fh:
     for block in iter(lambda:fh.read(1024*1024),b''):h.update(block)
    if h.hexdigest()!=f['sha256']:errors.append('Artifact hash mismatch '+tid+':'+name)
    verified_blobs.add(k)
expected={t['id'] for t in plan['tasks']}
if set(records)!=expected:errors.append('Command coverage missing='+str(sorted(expected-set(records)))+' extra='+str(sorted(set(records)-expected)))
for tid,r in records.items():
 if r['returncode'] or r['error']:errors.append('Command failed '+tid+' '+str(r['error']))
 if r['pageBefore']!=plan['expectedFiles'] or r['pageAfter']!=plan['expectedFiles']:errors.append('Page identity mismatch '+tid)
def matches(path,patterns):
 return any(path==x.rstrip('/') or (x.endswith('/') and path.startswith(x)) for x in patterns)
artifact_report=[]
for w in plan['originalWorkflows']:
 if not w['artifacts']:continue
 files={}
 for tid in w['commandIds']:
  r=records.get(tid)
  if r:files.update(r['artifacts'])
 for spec in w['artifacts']:
  selected={path:f for path,f in files.items() if matches(path,spec['paths'])}
  expected_count=w['baselineArtifactCount']
  result={'workflow':w['name'],'name':spec['name'],'baselineCount':expected_count,'shadowCount':len(selected),'paths':sorted(selected)}
  artifact_report.append(result)
  if expected_count is None or len(selected)!=expected_count:errors.append('Artifact file count mismatch '+w['name']+' expected '+str(expected_count)+' got '+str(len(selected)))
  print('SHADOW_ARTIFACT',w['name'],expected_count,len(selected),flush=True)
report={'sourceCommit':plan['sourceCommit'],'baselinePrHead':plan['baselinePrHead'],'expectedUniqueCommands':len(expected),'executedUniqueCommands':len(records),'originalCommandInvocations':sum(len(w['commandIds']) for w in plan['originalWorkflows']),'verifiedArtifactBlobs':len(verified_blobs),'artifactCounts':artifact_report,'commandSeconds':sum(r['seconds'] for r in records.values()),'errors':errors}
Path('shadow-equivalence-report.json').write_text(json.dumps(report,indent=2))
print('SHADOW_COVERAGE',len(records),'/',len(expected),'commands;',len(artifact_report),'artifact sets;',len(errors),'errors',flush=True)
if errors:
 for e in errors:print('SHADOW_ERROR',e,flush=True)
 raise SystemExit(1)
