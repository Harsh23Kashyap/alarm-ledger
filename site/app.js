'use strict';
const $=id=>document.getElementById(id),esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const fixed=(x,d=2)=>Number(x).toFixed(d),storage='alarm-ledger-';
const store={get(k){try{return localStorage.getItem(storage+k);}catch{return null;}},set(k,v){try{localStorage.setItem(storage+k,v);return true;}catch{return false;}},remove(k){try{localStorage.removeItem(storage+k);return true;}catch{return false;}}};
let data,current,alpha='0.10',step=0,timer=null,undoClear=null;
const themeControl = $('theme');
function applyTheme(dark) {
  document.body.classList.toggle('dark', dark);
  themeControl.setAttribute('aria-pressed', String(dark));
}
applyTheme(store.get('theme') === 'dark');
themeControl.addEventListener('click', () => {
  const dark = !document.body.classList.contains('dark');
  applyTheme(dark);
  store.set('theme', dark ? 'dark' : 'light');
});
function arm(name){return data.results.arms.find(x=>x.alpha===alpha&&x.arm===name);}
function result(name){return arm(name).records.find(x=>x.id===current.id);}
function stop(){if(timer)clearInterval(timer);timer=null;$('play').textContent='Play samples';}
function verdict(name,label){const r=result(name);return `<strong>${label}</strong>${r.predicted_failure?'Warning at '+fixed(r.detection_seconds)+' s':'No warning in this saved episode'}`;}
function announceSample(prefix = '') {
  $('replay-announcement').textContent = prefix + $('step-status').textContent;
}
const compactPlot = matchMedia("(max-width: 720px)");
compactPlot.addEventListener("change", () => { if (current) plot(false); });

function plot(announce = true){
 const original=arm('released_maximum'),rank=arm('rank_maximum');const scores=current.cumulative,times=current.times.map(t=>t/3),maxX=Math.max(...times,1),maxY=Math.max(...scores,original.threshold,rank.threshold||0,1)*1.12;
 const compact = compactPlot.matches;
 const width = compact ? 260 : 810;
 const left = compact ? 46 : 65;
 const right = compact ? 238 : 755;
 const x=t=>left+t/maxX*(right-left),y=s=>275-s/maxY*225;
 let svg=`<svg class="${compact ? 'compact-score' : ''}" viewBox="0 0 ${width} 330" role="img" aria-label="Saved cumulative score for episode ${current.episode}, with released and finite-rank thresholds"><title>Actual saved samples and calibrated thresholds</title>`;
 for(let i=0;i<=4;i++){const v=maxY*i/4,yy=y(v);svg+=`<line x1="${left}" y1="${yy}" x2="${right}" y2="${yy}" class="grid-line"/><text x="${left-8}" y="${yy+4}" text-anchor="end" class="plot-text">${fixed(v,1)}</text>`;const tt=maxX*i/4;svg+=`<text x="${x(tt)}" y="300" text-anchor="middle" class="plot-text">${fixed(tt,1)}</text>`;}
 svg+=`<text x="${left}" y="25" class="plot-text">Cumulative score</text><text x="${right}" y="323" text-anchor="end" class="plot-text">Time (s)</text>`;
 svg+=`<line x1="${left}" y1="${y(original.threshold)}" x2="${right}" y2="${y(original.threshold)}" class="original-line"/>`;
 if(!rank.threshold_is_infinite)svg+=`<line x1="${left}" y1="${y(rank.threshold)}" x2="${right}" y2="${y(rank.threshold)}" class="rank-line"/>`;
 const points=scores.map((s,i)=>`${x(times[i])},${y(s)}`);svg+=`<polyline points="${points.join(' ')}" class="score-line" opacity=".3"/><polyline points="${points.slice(0,step+1).join(' ')}" class="score-line"/>`;
 for(let i=0;i<scores.length;i++)svg+=`<circle cx="${x(times[i])}" cy="${y(scores[i])}" r="${i===step?6:compact?2:3}" class="score-point${i===step?' current':''}"/>`;
 $('plot').innerHTML=svg+'</svg>';$('infinity-note').textContent=rank.threshold_is_infinite?'The corrected threshold is infinite; no finite line or warning exists.':'';
 $('step-status').textContent=`Sample ${step+1} of ${scores.length} · ${fixed(times[step])} s · score ${fixed(scores[step],6)}. Saved data, not live monitoring.`;
 if (announce) announceSample();
 $('sample-body').innerHTML=scores.map((s,i)=>`<tr${i===step?' class="current"':''}><td>${i+1}</td><td>${fixed(times[i])}</td><td>${fixed(s,6)}</td></tr>`).join('');
 $('play').disabled=scores.length<=1||step===scores.length-1;$('next-step').disabled=step===scores.length-1;$('reset-step').disabled=step===0;
}
function noteKey(){return 'note-'+current.id+'-'+alpha;}
function loadNote(){const value=store.get(noteKey());$('note').value=value||'';undoClear=null;$('undo-clear').disabled=true;$('note-status').textContent=value?'Restored this episode and risk-level note.':'Notes stay in this browser. Nothing is sent.';}
function selectCase(id){stop();current=data.input.test.find(x=>x.id===id);step=0;$('case-id').textContent=current.id;$('case-title').textContent=`Episode ${String(current.episode).padStart(2,'0')}`;$('case-outcome').textContent=current.success?'Released final outcome: task succeeded':'Released final outcome: task failed';for(const b of $('episodes').querySelectorAll('button'))b.setAttribute('aria-pressed',String(b.dataset.id===id));$('original-verdict').innerHTML=verdict('released_maximum','Released empirical quantile');$('rank-verdict').innerHTML=verdict('rank_maximum','Corrected finite rank');$('source-ref').textContent=`input.json · ${current.id} · reverse-KL h16 / batch256 · alpha ${alpha} · freeze cb2f5b9 · upstream 6dc89ca4cb30`;loadNote();plot();}
function selectRisk(value){stop();alpha=value;for(const b of document.querySelectorAll('[data-risk]'))b.setAttribute('aria-pressed',String(b.dataset.risk===alpha));const a=arm('released_maximum'),b=arm('rank_maximum');$('comparison-body').innerHTML=[a,b].map((r,i)=>`<tr><th scope="row">${i?'Corrected finite rank':'Released empirical quantile'}</th><td>${r.counts.TP}</td><td>${r.counts.FP}</td><td>${r.counts.FN}</td></tr>`).join('');$('summary-status').textContent=alpha==='0.10'?'Primary contrast: three false alarms and three correct warnings disappear. This is a tradeoff.':alpha==='0.05'?'With ten calibration episodes, corrected rank 11 gives an infinite threshold. All ten failures go undetected.':'At this secondary setting, both rules produce the same confusion counts.';$('rank-number').textContent=b.rank+' / 10';$('rank-detail').textContent=b.threshold_is_infinite?'Rank exceeds the calibration count. Threshold: ∞. No finite warning.':'Threshold: '+fixed(b.threshold,6)+'. A warning requires a strict exceedance.';selectCase(current?current.id:'test-ep0002');}
function record(){return {project:'Alarm Ledger',episode:current.id,nominal_alpha:alpha,frozen_primary:alpha==='0.10',released:result('released_maximum'),finite_rank:result('rank_maximum'),thresholds:{released:arm('released_maximum').threshold,finite_rank:arm('rank_maximum').threshold,finite_rank_is_infinite:arm('rank_maximum').threshold_is_infinite},selected_sample:{index:step,time_seconds:current.times[step]/3,cumulative_score:current.cumulative[step]},all_saved_samples:current.times.map((t,i)=>({seconds:t/3,score:current.cumulative[i]})),note:$('note').value,source:'input.json · '+current.id,freeze:'cb2f5b9',upstream:'6dc89ca4cb30f75ce834811c2d1b31f7ffadf7b5',limits:['Retrospective cached single-task census, not new robot/model trials.','Primary10%rank calibration loses three correct warnings and removes three false alarms.','Finite-sample rank requires nominal exchangeability; no OOD or robot safety guarantee.','At5%andn10, corrected threshold is infinite and emits no alarms.','Joint VLM calibration remains unrun: calibration predictions absent.']};}
function memo(){const r=record();return `Alarm Ledger — episode review\nEpisode: ${r.episode}\nNominal alpha: ${r.nominal_alpha}${r.frozen_primary?' (frozen primary)':' (secondary exploration)'}\nReleased warning: ${r.released.predicted_failure}, first time ${r.released.detection_seconds??'none'} s\nCorrected warning: ${r.finite_rank.predicted_failure}, first time ${r.finite_rank.detection_seconds??'none'} s\nThresholds: released ${r.thresholds.released}; corrected ${r.thresholds.finite_rank_is_infinite?'infinity':r.thresholds.finite_rank}\nSelected sample ${r.selected_sample.index+1}: ${r.selected_sample.time_seconds} s, score ${r.selected_sample.cumulative_score}\n\nMy note:\n${r.note}\n\nSource: ${r.source}; freeze ${r.freeze}; upstream ${r.upstream}\n\nLimits:\n${r.limits.map(x=>'- '+x).join('\n')}\n`;}
function download(ext,body,type){const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([body],{type}));a.download=`alarm-review-${current.id}-${alpha}.${ext}`;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000);}
$('next-step').addEventListener('click', () => {
  stop();
  step = Math.min(step + 1, current.times.length - 1);
  plot();
});
$('reset-step').addEventListener('click', () => {
  stop();
  step = 0;
  plot();
});
$('play').addEventListener('click', () => {
  if (timer) {
    stop();
    announceSample('Playback paused. ');
    return;
  }
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) {
    $('step-status').textContent = 'Reduced motion: use Next sample for a static step.';
    announceSample();
    return;
  }
  if (step === current.times.length - 1) step = 0;
  $('play').textContent = 'Stop playback';
  timer = setInterval(() => {
    step = Math.min(step + 1, current.times.length - 1);
    plot(false);
    if (step === current.times.length - 1) {
      stop();
      announceSample('Playback finished. ');
    }
  }, 700);
});
document.addEventListener('visibilitychange',()=>{if(document.hidden)stop();});matchMedia('(prefers-reduced-motion: reduce)').addEventListener('change',()=>stop());new IntersectionObserver(entries=>{if(!entries[0].isIntersecting)stop();}).observe($('plot'));
$('save').addEventListener('click',()=>{$('note-status').textContent=store.set(noteKey(),$('note').value)?'Saved this note locally. Nothing was sent.':'Browser storage is unavailable. Export to keep your note.';});$('clear').addEventListener('click',()=>{undoClear={key:noteKey(),value:store.get(noteKey()),draft:$('note').value};const ok=store.remove(noteKey());$('note').value='';$('undo-clear').disabled=false;$('note-status').textContent=ok?'Cleared the saved note. Undo is available.':'Could not clear browser storage. The draft is cleared; export or undo.';});$('undo-clear').addEventListener('click',()=>{if(!undoClear)return;$('note').value=undoClear.draft;if(undoClear.value!==null)store.set(undoClear.key,undoClear.value);undoClear=null;$('undo-clear').disabled=true;$('note-status').textContent='Restored the previous note.';});$('export').addEventListener('click',()=>download('txt',memo(),'text/plain'));$('export-json').addEventListener('click',()=>download('json',JSON.stringify(record(),null,2),'application/json'));$('export-html').addEventListener('click',()=>download('html','<!doctype html><html lang="en"><meta charset="utf-8"><title>Alarm review</title><body><h1>Alarm review</h1><pre style="white-space:pre-wrap;max-width:85ch">'+esc(memo())+'</pre></body></html>','text/html'));
async function load(){stop();$('desk').hidden=true;$('load-error').hidden=true;$('data-status').textContent='Checking saved evidence…';try{const r=await fetch('study.json',{cache:'no-store'});if(!r.ok)throw Error('Saved data unavailable');const bytes=await r.arrayBuffer(),hash=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',bytes))).map(x=>x.toString(16).padStart(2,'0')).join('');if(hash!==document.querySelector('meta[name="study-sha256"]').content)throw Error('Checksum mismatch');data=JSON.parse(new TextDecoder().decode(bytes));if(data.input.test.length!==20||data.input.calibration.length!==10||data.results.arms.length!==12)throw Error('Incomplete evidence');$('episodes').innerHTML=data.input.test.map(x=>`<button data-id="${esc(x.id)}" aria-pressed="false">${String(x.episode).padStart(2,'0')} <span>${x.success?'Success':'Failure'}</span></button>`).join('');for(const b of $('episodes').querySelectorAll('button'))b.addEventListener('click',()=>selectCase(b.dataset.id));$('desk').hidden=false;$('data-status').textContent='20 episodes / evidence verified';selectRisk('0.10');}catch{$('desk').hidden=true;$('load-error').hidden=false;$('data-status').textContent='Evidence unavailable';}}
for(const b of document.querySelectorAll('[data-risk]'))b.addEventListener('click',()=>selectRisk(b.dataset.risk));$('retry').addEventListener('click',load);load();
