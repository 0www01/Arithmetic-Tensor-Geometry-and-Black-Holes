"""Cross-check every phase-I CSV using independent formulas and standard Python."""
from math import dist, sin, pi, fsum, log2, sqrt, isclose, floor, exp, erfc
from pathlib import Path
from collections import defaultdict
import csv,json
root=Path(__file__).resolve().parents[1]
counts={}
def data(name):
    with (root/'phase1/data'/(name+'.csv')).open() as fp:
        a=list(csv.DictReader(fp))
    counts[name]=len(a)
    return a
def eq(a,b):
    assert isclose(float(a),b,abs_tol=4e-10,rel_tol=2e-11),(a,b)
pos=[(0,1),(1,1),(1,0),(0,0)]
def matching(a):return [[(0,2),(1,3)],[(0,3),(1,2)]][int(a['state'])-1]
for a in data('square_curves'):
    k=int(a['k'])
    y=pos[:k]+[(.5,.5)]*(4-k)
    eq(a['entropy'],sum(i<k<=j for i,j in matching(a)))
    eq(a['grouped_price'],sum(dist(y[i],y[j]) for i,j in matching(a)))
for a in data('square_cuts'):
    indices={ord(s)-65 for s in a['subset']}
    t=sum((i in indices)!=(j in indices) for i,j in matching(a))
    eq(a['entropy'],t)
    eq(a['rank'],2**t)
    assert len(a['spectrum'].split())==2**t
    for p in a['spectrum'].split():eq(p,2**-t)
by=defaultdict(lambda:defaultdict(list))
seen=set()
for a in data('matchings'):
    n=int(a['n'])
    E=[tuple(ord(s)-65 for s in w) for w in a['pairs'].split()]
    assert sorted(v for e in E for v in e)==list(range(n))
    key=(n,tuple(sorted(E)))
    assert key not in seen
    seen.add(key)
    s=tuple(sum(i<k<=j for i,j in E) for k in range(n+1))
    assert tuple(map(int,a['profile'].split()))==s
    r=sum(sin(pi*(j-i)/n)/sin(pi/n) for i,j in E)
    eq(a['polygon'],r)
    eq(a['line'],sum(s))
    by[n][s].append(r)
for a in data('matching_summary'):
    b=by[int(a['n'])]
    eq(a['matchings'],sum(map(len,b.values())))
    eq(a['profiles'],len(b))
    dif=[max(y)-min(y) for y in b.values()]
    eq(a['max_spread'],max(dif))
    eq(a['distinct_cost_profiles'],sum(d>1e-10 for d in dif))
for a in data('isospectral_cuts'):
    d=int(a['d'])
    vals=list(map(float,a['eigenvalues'].split()))
    assert len(vals)==2*d+1
    eq(vals[0],1/3)
    for p in vals[1:]:eq(p,1/(3*d))
    eq(a['entropy'],log2(3)+2*log2(d)/3)
def prices(edges,d,flag):
    D=sum(edges)/2
    r=D*(log2(3)+2*log2(d)/3)
    p=D*log2(sum(d**(l/D) for l in edges) if flag else 2*d+1)
    v=(sum((l-2*D/3)**2 for l in edges)/3 if flag else 2*D**2/9)*log2(d)**2
    return p,r,v
for a in data('modular_variance'):
    p,r,v=prices([float(a[i]) for i in ('AB','AC','BC')],int(a['d']),a['state']=='flags')
    for name,val in zip('exact rate variance operator_mean operator_variance'.split(),(p,r,v,r,v)):eq(a[name],val)
for a in data('shapes'):
    for key in ['flag','diagonal']:
        p,r,v=prices([1,1,float(a['r'])],2,key=='flag')
        eq(a[key],p)
        eq(a['rate'],r)
        eq(a[key+'_var'],v)
for a in data('fidelity_bounds'):
    n,t=int(a['n']),float(a['t'])
    M=108**n
    x=1<<((M.bit_length()+2)//3)
    while True:
        y=(2*x+M//(x*x))//3
        if y>=x:break
        x=y
    assert x**3<=M<(x+1)**3
    left=x
    c=1
    total=3**n
    ub=[]
    lo=0
    for j in range(n+1):
        p=(c<<j)/total
        ub.append(p*max(0,1-2**((j-t)/2))**2)
        keep=min(left,c<<(2*j))
        left-=keep
        lo+=keep<<(n-j)
        c=c*(n-j)//(j+1)
    eq(a['fidelity_lower'],lo/(total<<n))
    eq(a['fidelity_upper'],min(1,(sqrt(fsum(ub))+2**(n/3-t/2))**2))
    eq(a['flag_fidelity'],1)
limits={}
for a in data('arithmetic'):
    n,q,s=int(a['n']),int(a['q']),float(a['shift'])
    assert q==floor(n/3+s*sqrt(n))
    if s not in limits:
        x=s*3/sqrt(2)
        h=(x+10)/8192
        def g(z):return exp(-z*z/2)/sqrt(2*pi)*.5*erfc(z*sqrt(1.5))
        limits[s]=fsum((4 if i%2 else 2 if 0<i<8192 else 1)*g(-10+i*h) for i in range(8193))*h/3
    eq(a['limit'],limits[s])
    # B=sum_{j=0}^i binom(N,j), C=binom(N-1,i), N=n-i.
    C=B=F=1
    bad=0
    for i in range(q):
        N=n-i
        bad+=F*((1<<N)-B)
        B=(B+C)//2+C*(N-1-i)//(i+1)
        C=C*(N-1-i)*(N-2-i)//((N-1)*(i+1))
        F=F*N//(i+1)
    eq(a['construction_squared_error'],bad/3**n)
for a in data('dense_arithmetic'):
    n,q,b=(int(a[k]) for k in ('n','q','budget_per_copy_above_flag'))
    from itertools import product
    bad=sum(w.count(2)<q and 2*w.count(0)+4*w.count(1)>n*b for w in product(range(3),repeat=n))
    eq(a['discarded'],bad)
    eq(a['squared_error'],bad/3**n)
assert len(counts)==10
print(counts,sum(counts.values()))
(root/'data/phase1_rows.json').write_text(json.dumps(counts,indent=2))
