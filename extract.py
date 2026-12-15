"""Project only numerical cached evidence, without executing arbitrary globals."""
from pathlib import Path
import zipfile,json,hashlib,math
from restricted_data import loads
R=Path(__file__).resolve().parent
A=R.parents[1]/'qa/stanford-census/jeannette-bohg-intake/push_chair_datasets.zip'
assert hashlib.sha256(A.read_bytes()).hexdigest()=='8bbc3a62a98cbdd9f810d5c1f897ffb4f29cffb2985bf52fa8fb626bb34476f1'
z=zipfile.ZipFile(A);prefix='logs/bc/real_eval/0914_push_chair_sim3_dp_ddim_test/0914_results_calib_on_light_1/'
key='pred_horizon_16_sample_size_256_error_fn_kde_kl_all_rev_eig'
stac=loads(z.read(prefix+'temporal_consistency_results.pkl'));vlm=loads(z.read(prefix+'vlm_results.pkl'))
def rows(frame,role):
 output=[]
 for ep,g in frame.groupby('episode',sort=True):
  t=[float(x) for x in g.timestep];assert all(b>a for a,b in zip(t,t[1:]));labels=list(set(bool(x) for x in g.success));assert len(labels)==1
  scores=[float(x) for x in g[key+'_cum_score']];assert all(math.isfinite(x)for x in scores)
  output.append({'id':f'{role}-ep{int(ep):04d}','episode':int(ep),'success':labels[0],'times':t,'cumulative':scores})
 return output
cal=rows(stac['demo_results_frame'],'calibration');test=rows(stac['test_results_frame'],'test');assert len(cal)==10 and len(test)==20 and all(x['success']for x in cal)
vframe=vlm['test_results_frame'];vkey='model_gpt-4o_template_video_qa'
for x in test:
 g=vframe[vframe.episode==x['episode']];assert len(g)>0 and all(bool(v)==x['success']for v in g.success)
 x['vlm_times']=[float(t) for t in g.timestep];x['vlm_predictions']=[bool(v) for v in g[vkey+'_pred']]
original=stac['results_dict'][key+'_quantile_0.95']['ep_iid_cum']['episode']['data']
def convert(x):
 if hasattr(x,'tolist'):return x.tolist()
 return x
baseline={k:convert(original[k])for k in ['calib_scores','test_preds','test_labels','test_detection_times']}
d={'calibration':cal,'test':test,'original_saved_episode_data':baseline,'score_key':key,'vlm_key':vkey,'source_members':[prefix+'temporal_consistency_results.pkl',prefix+'vlm_results.pkl'],'archive_sha256':hashlib.sha256(A.read_bytes()).hexdigest(),'time_to_seconds':3.0,'joint_vlm_calibration':'unrun: no VLM calibration frame in released results','scope':'Complete numerical projection of released single-task cached census. No images or model text, no new robot/model trials.'}
(R/'input.json').write_text(json.dumps(d,indent=2,allow_nan=False)+'\n');print('Numerical input projected; no outcome summary emitted')
