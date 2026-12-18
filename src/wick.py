"""Cross-check joint spectral law by explicit enumeration of ALL Gaussian matchings."""
from fractions import Fraction as F
from itertools import permutations
from math import log, sqrt
from pathlib import Path
import csv
root=Path(__file__).resolve().parents[1]/'data'
root.mkdir(exist_ok=True,parents=True)
def groups(n,pairs):
    p=list(range(n))
    for i,j in pairs:
        x,y=p[i],p[j]
        p=[x if a==y else a for a in p]
    return len(set(p))
def counts(i,j):
    # word (XX*)^i X (X*X)^j X* . Each pair of neighboring factors
    # in the powers has a common color. Two external colors coincide.
    d=i+j+1
    col=[k for k in range(i) for _ in range(2)]+[i]+[k for k in range(i+1,d) for _ in range(2)]+[i]
    for perm in permutations(range(d)):
        a=groups(d,[(k,(h+1)%d) for k,h in enumerate(perm)])
        c=groups(d,list(enumerate(perm)))
        b=groups(d,[(col[2*k],col[2*h+1]) for k,h in enumerate(perm)])
        assert a+c<=d+1
        if a+c==d+1: yield a,b
def paths(i,s):
    # monomial in monic shifted second-kind polynomials
    coeff=[F(1)]
    for _ in range(i):
        v=[F(0)]*(len(coeff)+1)
        for j,x in enumerate(coeff):
            v[j+1]+=x
            v[j]+=(1+s)*x
            if j:v[j-1]+=s*x
        coeff=v
    return coeff
def theory(i,j,r,b):
    L,R=paths(i,r/b),paths(j,1/(r*b))
    return sum(x*y*F(1,b**(2*n)) for n,(x,y) in enumerate(zip(L,R)))
def cov(b,r,n=40):
    def h(s):return sqrt(min(s,1/s))
    def coef(x,k):return x**k/k-x**(k+2)/(k+2)
    return sum(coef(h(r/b),k)*coef(h(1/(b*r)),k)/b**k for k in range(1,n+1))/log(2)**2
with (root/'wick.csv').open('w',newline='') as out:
    w=csv.writer(out)
    w.writerow(['i','j','r','b','surviving','pairings_value','coupling_value'])
    for i in range(8):
        for j in range(8-i):
            P=list(counts(i,j))
            for r in [F(1,2),F(1),F(5,2)]:
                for b in [1,2,3]:
                    ans=sum(r**(a-1-j)*F(b)**(n-i-j-1) for a,n in P)
                    test=theory(i,j,r,b)
                    assert ans==test,(i,j,r,b,ans,test)
                    w.writerow([i,j,r,b,len(P),ans,test])
print('324 exact moment tests passed')
print('Page-adjacent',cov(2,.5))
with (root/'predictions.csv').open('w',newline='') as out:
    w=csv.writer(out)
    w.writerow(['gap','late_cut_offset','limiting_covariance_bits2'])
    for gap in range(1,7):
        for d in range(-6,7):
            w.writerow([gap,d,cov(2**gap,2**(2*d-gap))])
