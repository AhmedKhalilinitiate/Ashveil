"""Negative fixtures for shadow comparator: no false green."""
import hashlib,json,pathlib,subprocess,sys,tempfile
script=pathlib.Path('research/ci_shadow_compare.py').resolve()
for mode,expected in [('valid',0),('missing',1),('failed',1),('wrong-size',1),('bad-hash',1),('artifact-count',1),('duplicate',1)]:
 with tempfile.TemporaryDirectory() as tmp:
  p=pathlib.Path(tmp);r=p/'results'/'job';(r/'blobs').mkdir(parents=True);data=b'actual-artifact';sha=hashlib.sha256(data).hexdigest()
  (r/'blobs'/sha).write_bytes(b'bad' if mode=='wrong-size' else b'x'*len(data) if mode=='bad-hash' else data)
  pages={'index.html':'a','knight.html':'b'};plan={'sourceCommit':'fixture','baselinePrHead':'fixture','expectedFiles':pages,'tasks':[{'id':'t1'}],'originalWorkflows':[{'name':'fixture','commandIds':['t1'],'artifacts':[{'name':'proof','paths':['output/']}],'baselineArtifactCount':2 if mode=='artifact-count' else 1}]}
  (p/'plan.json').write_text(json.dumps(plan));receipt={'id':'t1','returncode':1 if mode=='failed' else 0,'error':None,'pageBefore':pages,'pageAfter':pages,'artifacts':{'output/proof.txt':{'sha256':sha,'size':len(data)}},'seconds':1}
  if mode!='missing':(r/'receipts.json').write_text(json.dumps([receipt,receipt] if mode=='duplicate' else [receipt]))
  result=subprocess.run([sys.executable,str(script),'--plan','plan.json','--results','results'],cwd=p,capture_output=True,text=True)
  assert result.returncode==expected,(mode,result.returncode,result.stdout,result.stderr)
  if mode=='bad-hash':assert 'Artifact hash mismatch' in result.stdout
  print(mode,'exit',result.returncode)
