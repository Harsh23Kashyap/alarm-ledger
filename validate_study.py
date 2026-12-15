"""Independent scalar arithmetic and complete path/count reconstruction."""
from pathlib import Path
from fractions import Fraction
from math import ceil,floor,isclose,inf
import json,hashlib
R=Path(__file__).resolve().parent
for p,h in json.loads((R/'FREEZE.json').read_text())['files'].items():assert hashlib.sha256((R/p).read_bytes()).hexdigest()==h,p
d=json.loads((R/'input.json').read_text());r=json.loads((R/'results/first-results.json').read_text());assert r['complete']and len(r['arms'])==12
checked=0
for arm in r['arms']:
 a=Fraction(arm['alpha']);cal=[(x['cumulative'][-1]if arm['arm']=='rank_terminal'else max(x['cumulative']))for x in d['calibration']];ordered=sorted(cal);n=len(cal)
 if arm['arm'].startswith('rank'):
  k=ceil((n+1)*(1-a));gamma=ordered[k-1]if k<=n else inf;assert arm['rank']==k
 else:
  q=Fraction(n-1)*(1-a);i=floor(q);f=float(q-i);gamma=ordered[i]+f*(ordered[min(i+1,n-1)]-ordered[i])
 assert arm['threshold_is_infinite']==(gamma==inf)
 if gamma!=inf:assert isclose(gamma,arm['threshold'],rel_tol=1e-14)
 counts={'TP':0,'FP':0,'FN':0,'TN':0}
 for x,saved in zip(d['test'],arm['records']):
  assert x['id']==saved['id']and x['success']==saved['success'];j=None
  for idx,v in enumerate(x['cumulative']):
   if (v>gamma if arm['arm'].startswith('rank')else v>=gamma):j=idx;break
  assert saved['first_index']==j and saved['predicted_failure']==(j is not None)
  assert saved['detection_seconds']==(None if j is None else x['times'][j]/3)
  counts[('T'if (j is not None)==(not x['success'])else'F')+('P'if j is not None else'N')]+=1;checked+=1
 assert counts==arm['counts']
assert all(x['max_minus_terminal']==0 and x['negative_increments']==0 for x in r['score_diagnostics'].values())
report={'passed':True,'arm_risk_combinations':12,'episode_decisions_reconstructed':checked,'calibration':10,'test':20,'checks':'Scalar rational quantile interpolation, corrected rank/infinity, everyfirstalarm/time/label/count; frozen hashes. Same frozen numericalprojection trusted; not a fresh robot/model run.'}
(R/'results/independent-validation.json').write_text(json.dumps(report,indent=2)+'\n');print(report)
