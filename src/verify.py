"""Exact checks on parity constructions, active support, and the phase-I certificate."""
from itertools import product
from math import comb, log2, sqrt
from pathlib import Path
from collections import Counter
import csv
import json
from hashlib import sha256
from fractions import Fraction
root=Path(__file__).resolve().parents[1]
(root/'data').mkdir(exist_ok=True)
def parity(m,epsilon):
    for b in product(range(2),repeat=m):
        if sum(b)%2==epsilon:
            yield tuple(sum(x for i,x in enumerate(b) if i%3!=v) for v in range(3))
def audit(m):
    h=[list(parity(m,e)) for e in [0,1]]
    assert all(Counter(x[v] for x in h[0])==Counter(x[v] for x in h[1]) for v in range(3))
    nm=0
    for i,j,k in product(range(m),repeat=3):
        if i+j+k<m:
            assert sum(a**i*b**j*c**k for a,b,c in h[0])==sum(a**i*b**j*c**k for a,b,c in h[1])
            nm+=1
    a=2**(2/3)
    P=[]
    for e,rows in enumerate(h):
        z=sum(a**(sum(x)//2) for x in rows)
        assert abs(z-((1+a)**m+(-1)**e*(1-a)**m)/2)<1e-10*z
        P.append(1.5*log2(z))
    return [m,nm,*P,P[0]-P[1]]
def check64():
    n=64
    lo,hi=0,5**n
    while hi-lo>1:
        t=(hi+lo)//2
        if t**3<=108**n:lo=t
        else:hi=t
    mass=Fraction()
    for i in range(65):
        take=min(lo,comb(n,i)*4**i)
        mass+=Fraction(take,3**n*2**i)
        lo-=take
    rows=list(csv.DictReader((root/'phase1/data/fidelity_bounds.csv').open()))
    row=rows[63]
    def dual(t):
        return (sqrt(sum(comb(n,j)*2**j/3**n*max(0,1-2**((j-t)/2))**2 for j in range(n+1)))+2**(n/3-t/2))**2
    assert abs(float(mass)-float(row['fidelity_lower']))<1e-12
    assert abs(dual(float(row['t']))-float(row['fidelity_upper']))<1e-12
    return dict(lower=str(mass),lower_float=float(mass),upper_t48=dual(48),upper=dual(float(row['t'])))
if __name__=='__main__':
    with (root/'data/parity.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['bits','monomials','even','odd','gap'])
        for m in range(3,12):w.writerow(audit(m))
    old=root/'phase1'
    if (old/'SHA256SUMS').exists():
        hashes=(old/'SHA256SUMS').read_text().splitlines()
        for line in hashes:
            assert sha256((old/line[66:]).read_bytes()).hexdigest()==line[:64],line[66:]
        results=dict(checked=len(hashes),bounds=check64())
        for row in csv.DictReader((old/'data/arithmetic.csv').open()):
            n,q=int(row['n']),int(row['q'])
            if n<=300:
                count=sum(comb(n,i)*comb(n-i,j) for i in range(q) for j in range(i+1,n-i+1))
                assert abs(count/3**n-float(row['construction_squared_error']))<1e-11
        print(results)
        (root/'data/verification.json').write_text(json.dumps(results,indent=2))
