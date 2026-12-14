import hashlib,json,subprocess,tempfile,sys
from pathlib import Path
root=Path(__file__).resolve().parent
for name,h in json.loads((root/'FROZEN.json').read_text()).items():assert hashlib.sha256((root/name).read_bytes()).hexdigest()==h,name
with tempfile.TemporaryDirectory() as tmp:
 subprocess.run([sys.executable,str(root/'study.py'),tmp],check=True)
 assert (Path(tmp)/'results.json').read_bytes()==(root/'results/results.json').read_bytes()
subprocess.run([sys.executable,'check.py'],cwd=root,check=True)
assert (root/'site/results.json').read_bytes()==(root/'results/results.json').read_bytes()
for name,h in json.loads((root/'WEBSITE_RELEASE.json').read_text()).items():assert hashlib.sha256((root/name).read_bytes()).hexdigest()==h,name
print('Frozen analysis, fresh output,1056finite-set checks and site projection passed.')
