"""Integer arithmetic for n=3, four qubits. Verify all nested S3 sectors."""
import csv
from pathlib import Path
from itertools import permutations,product
from math import prod
root=Path(__file__).resolve().parents[1]
states=list(product(range(16),repeat=3))
a=[3,1,-2,5,2,0,4,-3,4,-1,1,-1,0,5,1,1]
psi=[prod(a[i] for i in w) for w in states]
perm=list(permutations(range(3)))
def sign(p):return (-1)**sum(x>y for j,x in enumerate(p) for y in p[j+1:])
characters=[[1]*6,[sign(p) for p in perm],[sum(i==x for i,x in enumerate(p))-1 for p in perm]]
dims=[1,1,2]
def table(i):
    mask=(16-(1<<(4-i)))
    return [[sum(((w[p[j]]&mask)|(w[j]&(15-mask)))<<(8-4*j) for j in range(3)) for p in perm] for w in states]
T=[table(i) for i in range(1,5)]
def project(v,i,l):
    return [dims[l]*sum(c*v[r] for c,r in zip(characters[l],row)) for row in T[i]]
def norm(v):return sum(x*x for x in v)
def red(v,i):
    # group amplitudes by suffix word, trace prefix by swapping to the smaller shore
    M={}
    for w,x in zip(states,v):
        if not x:continue
        u=tuple(j>>(4-i) for j in w)
        t=tuple(j%2**(4-i) for j in w)
        if i>2:u,t=t,u
        M.setdefault(t,[]).append((u,x))
    R={}
    for col in M.values():
        for u,x in col:
            for v,y in col:R[u,v]=R.get((u,v),0)+x*y
    return norm(R.values())
total=0
with (root/'data/sectors.csv').open('w',newline='') as f:
    out=csv.writer(f)
    out.writerow(['left','middle','right','mass_numerator','denominator','purity1','purity2','purity3'])
    for labels in product(range(3),repeat=3):
        v=psi
        for i in range(3):v=project(v,i,labels[i])
        N=norm(v)
        if not N:continue
        total+=N
        assert all(project(v,i,l)==[6*x for x in v] for i,l in enumerate(labels))
        assert all(v[j]==v[k] for j,p in enumerate(T[-1]) for k in p)
        assert sum(x*y for x,y in zip(psi,v))*216==N
        ps=[red(v,i+1) for i in range(3)]
        assert all(p*dims[l]<=N*N for p,l in zip(ps,labels))
        out.writerow([*labels,N,norm(psi)*216**2,*[p/N**2 for p in ps]])
assert total==norm(psi)*216**2
print('All 27 S3 sector assignments checked, mass and purity tests exact.')
