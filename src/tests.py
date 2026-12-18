"""Run all Python checks from a clean checkout with no optional dependencies."""
import sys, subprocess, csv
from pathlib import Path
root=Path(__file__).resolve().parents[1]
for script in ['phase1/src/check','phase1/src/certificate','src/verify','src/rows','src/dense_fixed','src/sectors','src/limits','src/wick']:
    subprocess.run([sys.executable,str(root/(script+'.py'))],check=True)
def read(name):
    with (root/'data'/(name+'.csv')).open() as f:return list(csv.DictReader(f))
assert len(read('line'))==3904 and len(read('all_cov'))==20496
assert len(read('haar_node'))==2608 and len(read('wick'))==324
for a in read('line_summary'):
    if a['ensemble']=='haar' and a['N']==a['k']=='14':
        assert abs(float(a['chain_variance'])-5.43014345)<1e-7
        assert abs(float(a['chain_rate'])-47.80023793)<1e-7
print('All Python checks passed.')
