"""Assemble an allowlisted runtime after verifying frozen numerical evidence."""
from pathlib import Path
import json,hashlib,shutil
from html.parser import HTMLParser
R=Path(__file__).resolve().parents[1];site=R/'site'
for p,h in json.loads((R/'SCIENCE_SEAL.json').read_text())['files'].items():assert hashlib.sha256((R/p).read_bytes()).hexdigest()==h,p
expected={'input':json.loads((R/'input.json').read_text()),'results':json.loads((R/'results/first-results.json').read_text())}
blob=(json.dumps(expected,separators=(',',':'),allow_nan=False)+'\n').encode();(site/'study.json').write_bytes(blob);sha=hashlib.sha256(blob).hexdigest();(site/'data-hash.txt').write_text(sha+'\n')
html='<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="Review the measured warning tradeoff in a frozen robot-monitoring calibration audit."><meta name="study-sha256" content="'+sha+'"><title>Alarm Ledger — fewer alarms, more missed failures</title><style id="app-style">'+(site/'screen.css').read_text()+'</style></head><body>'+(site/'body.html').read_text()+'</body></html>'
for asset in ['app.js','presentation.js']:html=html.replace('src="'+asset+'"','src="'+asset+'?v='+hashlib.sha256((site/asset).read_bytes()).hexdigest()[:16]+'"')
(site/'index.html').write_text(html)
class Check(HTMLParser):
 def __init__(self):super().__init__();self.ids=[]
 def handle_starttag(self,t,attrs):
  if 'id'in dict(attrs):self.ids.append(dict(attrs)['id'])
c=Check();c.feed(html);assert len(c.ids)==len(set(c.ids))
files=['index.html','app.js','presentation.js','study.json','data-hash.txt']+[str(p.relative_to(site))for p in sorted((site/'fonts').iterdir())]
out=R/'_site'
if out.exists():shutil.rmtree(out)
out.mkdir();manifest={}
for name in files:
 p=out/name;p.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(site/name,p);manifest[name]=hashlib.sha256(p.read_bytes()).hexdigest()
(R/'SITE_MANIFEST.json').write_text(json.dumps(manifest,indent=2)+'\n');print('Scientific seals match; built',len(files),'allowlisted runtime files')
