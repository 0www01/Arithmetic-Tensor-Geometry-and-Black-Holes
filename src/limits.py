"""Line pricing limits. No third-party dependencies."""
import csv, math
from pathlib import Path
from statistics import NormalDist
root=Path(__file__).resolve().parents[1]
ln2=math.log(2)
def A(u,j):
    h=2.**(-abs(u))
    return h**j/j-h**(j+2)/(j+2)
def cov(u,v):
    if u==v==0:return (math.pi**2/3-11/4)/ln2**2
    return sum(2.**(-abs(v-u)*j)*A(u,j)*A(v,j) for j in range(1,61))/ln2**2
with (root/'data/chain_limits.csv').open('w',newline='') as fp:
    w=csv.writer(fp)
    w.writerow(['offset','deficit','diagonal','full','cov_previous','capacity'])
    deficit=diagonal=full=0.
    for v in range(-32,33):
        deficit+=4.**(-abs(v))/(2*ln2)
        diagonal+=cov(v,v)
        full+=cov(v,v)+2*sum(cov(u,v) for u in range(-32,v))
        w.writerow([v,deficit,diagonal,full,cov(v-1,v),cov(v,v)])
print('deficit, diagonal, full, ratio',deficit,diagonal,full,full/diagonal)
print('wire coefficient, p=.25',2*NormalDist().inv_cdf(2**-.5)*math.sqrt(3/16)*math.log2(3))
with (root/'data/smooth_limits.csv').open('w',newline='') as fp:
    w=csv.writer(fp)
    w.writerow(['fidelity','offset_abs','theta','rank_fraction','price_minus_log_m'])
    for f in [.5,.9,.95,.99]:
        l,r=0.,math.pi
        for _ in range(64):
            t=(l+r)/2
            if t-math.sin(2*t)/2<f*math.pi:l=t
            else:r=t
        for d in range(9):
            s=4.**-d
            def integrand(x):return 2/math.pi*math.sin(x)**2/(1+s+2*math.sqrt(s)*math.cos(x))
            def integrate(n):return sum(integrand(t*i/n)*(4 if i%2 else 2 if 0<i<n else 1) for i in range(n+1))*t/(3*n)
            q=integrate(4096)
            assert abs(q-integrate(2048))<1.e-10
            w.writerow([f,d,t,q,math.log2(q)])
            if d==0 and f==.9:print('balanced 90%',q,math.log2(q))
