"""Test the literal direct sum, with no dependence on NumPy."""
import csv
from pathlib import Path
from itertools import product
from math import prod
root=Path(__file__).resolve().parents[1]
sectors=[[(i,i,0,1) for i in range(4)],[(i+4,4,i+1,1) for i in range(4)],[(8,5,5,2)]]
for v in range(3):
    labels=[{entry[v] for entry in block} for block in sectors]
    assert all(not labels[i]&labels[j] for i in range(3) for j in range(i))
ref=list(csv.DictReader((root/'phase1/data/dense_arithmetic.csv').open()))
with (root/'data/dense_fixed.csv').open('w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['n','q','extra','entries','norm2','residual2','discarded','relative_error2'])
    for row in ref:
        n,q,b=[int(row[k]) for k in ('n','q','budget_per_copy_above_flag')]
        size=324**n
        X,Z,G=([0]*size for _ in range(3))
        discarded=weight=0
        for word in product(range(3),repeat=n):
            cost=sum([2,4,0][i] for i in word)
            divisible=word.count(2)>=q
            if not divisible:
                if cost<=n*b:weight+=2**(cost//2)
                else:discarded+=1
            for entries in product(*(sectors[i] for i in word)):
                j=0
                for a,c,d,_ in entries:j=j*324+36*a+6*c+d
                assert X[j]==0
                X[j]=prod(x[-1] for x in entries)
                if divisible:G[j]=X[j]
                elif cost<=n*b:Z[j]=X[j]
        assert weight**2<=9**n*2**(n*b) and all(g%2**q==0 for g in G)
        den=sum(x*x for x in X)
        num=sum((x-z-g)**2 for x,z,g in zip(X,Z,G))
        assert den==12**n and num*3**n==den*discarded
        assert int(row['discarded'])==discarded and abs(num/den-float(row['squared_error']))<1e-14
        w.writerow([n,q,b,size,den,num,discarded,num/den])
print('Verified 20 dense cases in dimension 9 x 6 x 6')
