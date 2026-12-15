"""Verify scientific hashes and the complete runtime data projection."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parent
seal=json.loads((R/'SCIENCE_SEAL.json').read_text())['files']
for p,h in seal.items():assert hashlib.sha256((R/p).read_bytes()).hexdigest()==h,p
expected={'input':json.loads((R/'input.json').read_text()),'results':json.loads((R/'results/first-results.json').read_text())}
assert json.loads((R/'site/study.json').read_text())==expected
assert len(expected['input']['test'])==20 and len(expected['input']['calibration'])==10
assert len(expected['results']['arms'])==12
assert hashlib.sha256((R/'site/study.json').read_bytes()).hexdigest()==(R/'site/data-hash.txt').read_text().strip()
print('All',len(seal),'scientific files and complete application projection match')
