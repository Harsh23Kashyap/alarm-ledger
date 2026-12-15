"""First prespecified cached-data calibration audit, preserving all tradeoffs."""
from pathlib import Path
from fractions import Fraction
import ast,json,hashlib,math,numpy as np
from calibrate import threshold,alarm
R=Path(__file__).resolve().parent
for p,h in json.loads((R/'FREEZE.json').read_text())['files'].items():assert hashlib.sha256((R/p).read_bytes()).hexdigest()==h,p
source=(R/'source/detectors.py').read_text();tree=ast.parse(source);node=next(x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name=='quantile_detector');env={'np':np};exec(compile(ast.Module(body=[node],type_ignores=[]),'released-detector','exec'),env);released=env['quantile_detector']
d=json.loads((R/'input.json').read_text());cal=d['calibration'];test=d['test'];out=[]
for alpha in ['0.05','0.10','0.20']:
 maxima=[max(x['cumulative'])for x in cal];terminal=[x['cumulative'][-1]for x in cal]
 for arm in ['released_maximum','ordinary_maximum_quantile','rank_terminal','rank_maximum']:
  gamma=float(np.quantile(maxima,1-float(alpha)))if 'quantile' in arm or arm=='released_maximum'else threshold(terminal if arm=='rank_terminal'else maxima,alpha)['threshold']
  records=[]
  for x in test:
   if arm=='released_maximum':
    pred=np.asarray(released(np.asarray(maxima),np.asarray(x['cumulative']),quantile=1-float(alpha)));indices=np.flatnonzero(pred);idx=int(indices[0])if len(indices)else None
   else:idx=alarm(x['cumulative'],gamma,strict=arm.startswith('rank'))
   records.append({'id':x['id'],'predicted_failure':idx is not None,'success':x['success'],'first_index':idx,'detection_seconds':x['times'][idx]/3 if idx is not None else None})
  tp=sum(not x['success'] and x['predicted_failure']for x in records);fp=sum(x['success']and x['predicted_failure']for x in records);p=sum(not x['success']for x in records);n=len(records)-p
  out.append({'alpha':alpha,'arm':arm,'threshold':gamma if math.isfinite(gamma)else None,'threshold_is_infinite':not math.isfinite(gamma),'rank':threshold(maxima,alpha)['rank']if arm.startswith('rank')else None,'counts':{'TP':tp,'FP':fp,'FN':p-tp,'TN':n-fp},'records':records})
for alpha in ['0.05','0.10','0.20']:
 a=next(x for x in out if x['alpha']==alpha and x['arm']=='released_maximum');b=next(x for x in out if x['alpha']==alpha and x['arm']=='ordinary_maximum_quantile');assert a['records']==b['records']
source95=next(x for x in out if x['alpha']=='0.05'and x['arm']=='released_maximum');saved=d['original_saved_episode_data'];assert [x['predicted_failure']for x in source95['records']]==saved['test_preds'];assert [x['success']for x in source95['records']]==saved['test_labels'];assert np.allclose([max(x['cumulative'])for x in cal],saved['calib_scores'])
primary={a['id']:{'released':a['predicted_failure'],'rank_maximum':b['predicted_failure'],'success':a['success']}for a,b in zip(next(x['records']for x in out if x['alpha']=='0.10'and x['arm']=='released_maximum'),next(x['records']for x in out if x['alpha']=='0.10'and x['arm']=='rank_maximum'))}
report={'complete':True,'cases':20,'calibration':10,'arms':out,'primary':primary,'input_sha256':hashlib.sha256((R/'input.json').read_bytes()).hexdigest(),'score_diagnostics':{x['id']:{'max_minus_terminal':max(x['cumulative'])-x['cumulative'][-1],'negative_increments':sum(b<a for a,b in zip(x['cumulative'],x['cumulative'][1:]))}for x in cal+test},'joint_calibration':'unrun; missing calibration VLM predictions','scope':'Retrospective cached single-task census; no new model, robot, safety or OOD guarantee.'}
folder=R/'results';folder.mkdir(exist_ok=True);dest=folder/'first-results.json';assert not dest.exists(),'First results already exist; never overwrite';dest.write_text(json.dumps(report,indent=2,allow_nan=False)+'\n');print('First audit complete',len(out),'arm/risk combinations')
