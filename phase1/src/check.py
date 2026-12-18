"""Regression checks against constants in the manuscript and independent identities."""
from pathlib import Path
import json, csv, math
from collections import defaultdict
root=Path(__file__).resolve().parents[1]
def read(name):
    with (root/'data'/(name+'.csv')).open() as f:
        return list(csv.DictReader(f))
def near(x,y,eps=1.e-9):
    assert math.isclose(float(x),float(y),abs_tol=eps,rel_tol=eps),(x,y)
r=json.loads((root/'data/results.json').read_text())
assert r['max_spectrum_error']<2e-12
assert [a['matchings'] for a in r['matchings']]==[3,15,105,945]
assert [a['profiles'] for a in r['matchings']]==[2,5,14,42]
for v in r['matchings']:
    assert v['distinct_cost_profiles']==v['profiles']-1
c=read('square_curves')
for i in range(2):
    block=c[i*5:(i+1)*5]
    for row,s in zip(block,[0,1,2,1,0]):
        near(row['entropy'],s)
    near(block[-1]['grouped_price'],[2*math.sqrt(2),2][i])
by=defaultdict(dict)
for v in read('modular_variance'):
    by[tuple(v[k] for k in ['d','rotated','AB','AC','BC'])][v['state']]=v
assert len(by)==30
for pair in by.values():
    f,g=pair['flags'],pair['diagonal']
    near(f['rate'],g['rate'])
    assert float(f['exact'])<float(g['exact'])
    assert float(f['variance'])<float(g['variance'])
    near(float(g['exact'])-float(g['rate']),float(g['exact'])-float(f['operator_mean']))
for row,(lo,hi) in zip(r['fidelity'],[(.776510,.872738),(.691880,.779675),(.653618,.732987),(.622507,.690164)]):
    near(row['fidelity_lower'],lo,6e-7)
    near(row['fidelity_upper'],hi,6e-7)
for v in r['arithmetic']:
    near(v['limit'],5/12)
near(r['arithmetic'][-1]['construction_squared_error'],.414666174611,2e-9)
assert len(read('dense_arithmetic'))==20
print('All regression checks passed.')
