"""Re-extract the frozen projection from an explicit official archive path."""
from pathlib import Path
import argparse,tempfile,shutil,subprocess,sys,json,hashlib
R=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('archive',type=Path);args=p.parse_args();a=args.archive.resolve()
assert hashlib.sha256(a.read_bytes()).hexdigest()=='8bbc3a62a98cbdd9f810d5c1f897ffb4f29cffb2985bf52fa8fb626bb34476f1'
with tempfile.TemporaryDirectory(prefix='alarm-projection-')as temp:
 root=Path(temp);work=root/'projects/alarm-ledger';work.mkdir(parents=True);q=root/'qa/stanford-census/jeannette-bohg-intake';q.mkdir(parents=True);(q/'push_chair_datasets.zip').symlink_to(a)
 for name in ['extract.py','restricted_data.py']:shutil.copy2(R/name,work/name)
 subprocess.run([sys.executable,str(work/'extract.py')],check=True)
 fresh=(work/'input.json').read_bytes();assert fresh==(R/'input.json').read_bytes()
 print('Fresh independent archive projection is byte-identical:',hashlib.sha256(fresh).hexdigest())
