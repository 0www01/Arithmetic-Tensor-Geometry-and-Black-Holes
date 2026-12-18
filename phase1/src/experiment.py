"""Deterministic checks for the paper. No general spectral-point oracle is used."""
from pathlib import Path
from itertools import combinations, product
from collections import defaultdict
import csv, json, platform
import numpy as np
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import scipy
from scipy.stats import binom, norm
from scipy.integrate import quad
from scipy.optimize import minimize_scalar
from math import log2, sqrt, pi, comb, fsum
ROOT = Path(__file__).resolve().parents[1]
DATA, FIG = ROOT/'data', ROOT/'figures'
DATA.mkdir(exist_ok=True)
FIG.mkdir(exist_ok=True)
BLUE, GOLD, INK, MINT = '#126778','#bd4c28','#162d41','#248575'
mpl.rcParams.update({'font.size':9.2, 'axes.titlesize':10, 'axes.titleweight':'bold',
 'text.color':INK,'axes.labelcolor':INK,'axes.edgecolor':'#92a6ae',
 'axes.spines.top':False,'axes.spines.right':False,'xtick.color':INK,'ytick.color':INK,
 'legend.frameon':False,'pdf.fonttype':42,'axes.axisbelow':True})
def save(fig,name):
    for ext in ['pdf','png']:
        kw = {'metadata':{'CreationDate':None,'ModDate':None}} if ext=='pdf' else {'dpi':420}
        fig.savefig(FIG/(name+'.'+ext), bbox_inches='tight',pad_inches=.08,**kw)
    plt.close(fig)
def write(name, rows):
    with (DATA/(name+'.csv')).open('w',newline='',encoding='utf8') as f:
        w=csv.DictWriter(f, fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
def spectrum(x,A):
    B=tuple(i for i in range(x.ndim) if i not in A)
    mat=x.transpose(tuple(A)+B).reshape(int(np.prod([x.shape[i] for i in A])),-1)
    p=np.linalg.svd(mat,compute_uv=False)**2
    assert abs(p.sum()-1)<2e-12
    return p[p>1.e-13]
def entropy(p):
    return float(-p @ np.log2(p))
def cuts(n):
    for k in range(1,n):
        yield from combinations(range(n),k)
def checkclose(x,y):
    np.testing.assert_allclose(x,y,rtol=2e-11,atol=2e-12)
def pairs(n):
    if not n:
        yield ()
        return
    for j in n[1:]:
        for rest in pairs(tuple(k for k in n[1:] if k!=j)):
            yield ((n[0],j),)+rest
def cross(M,k):
    return sum(i<k<=j for i,j in M)
def tag(A):
    return ''.join('ABCDEFGHIJKLMNOPQRSTUVWXYZ'[i] for i in A)
def matching_checks():
    xs=np.array([[0,1],[1,1],[1,0],[0,0]],float)
    mats=(((0,2),(1,3)),((0,3),(1,2)))
    curves=[]; records=[]
    fig,ax=plt.subplots(1,4,figsize=(9.15,2.35),gridspec_kw={'width_ratios':[1,1,1.68,1.68]},layout='constrained')
    for a,(M,color) in enumerate(zip(mats,[BLUE,GOLD])):
        u=np.zeros((2,)*4,complex)
        for bits in product([0,1],repeat=4):
            if all(bits[i]==bits[j] for i,j in M):
                u[bits]=.5
        for A in cuts(4):
            p=spectrum(u,A)
            e=entropy(p)
            checkclose(e,sum((i in A) != (j in A) for i,j in M))
            records.append(dict(state=a+1,subset=tag(A),rank=len(p),entropy=e,spectrum=' '.join(map(str,p))))
        s=[entropy(spectrum(u,tuple(range(k)))) for k in range(5)]
        checkclose(s,[0,1,2,1,0])
        cost=[]
        for k in range(5):
            y=xs.copy()
            y[k:]=.5
            cost.append(sum(np.linalg.norm(y[i]-y[j]) for i,j in M))
            curves.append(dict(state=a+1,k=k,entropy=s[k],grouped_price=cost[-1]))
        checkclose(cost[-1],[2*sqrt(2),2][a])
        A=ax[a]
        A.plot(*np.vstack((xs,xs[0])).T,ls=':',lw=1,color='#93a8b4')
        for i,j in M:
            A.plot(*xs[[i,j]].T,color=color,lw=2.5)
        for i,(x,y) in enumerate(xs):
            A.scatter(x,y,s=50,color=color,zorder=3)
            A.text(x,1.13 if y else -.13,tag((i,)),ha='center',va='center',weight='bold')
        A.set(xlim=(-.22,1.22),ylim=(-.27,1.27),aspect='equal')
        A.axis('off')
        A.set_title(['I   Opposite','II   Adjacent'][a],color=color)
        for j,vals in enumerate([s,cost]):
            ax[j+2].plot(range(5),vals,'o-' if a==0 else 's--',color=color,
                         ms=5 if a==0 else 3.8,lw=1.7,label=['I','II'][a],
                         markerfacecolor=color if a==0 else 'white')
    for j,t in enumerate(['Prefix entropy (bits)','Grouped price']):
        A=ax[j+2]; A.set_title(t)
        A.set(xticks=range(5),xlabel='Released modes',ylim=(-.12,3.05),yticks=[0,1,2,3])
        A.grid(axis='y',alpha=.25);A.legend(loc='upper left',ncol=2,handlelength=1.3,columnspacing=.8)
    save(fig,'square')
    write('square_curves',curves);write('square_cuts',records)
    match=[]; summary=[]
    for n in [4,6,8,10]:
        by=defaultdict(list)
        for M in pairs(tuple(range(n))):
            curve=tuple(cross(M,k) for k in range(n+1))
            line=sum(j-i for i,j in M)
            assert line==sum(curve)
            ring=sum(np.sin(pi*(j-i)/n)/np.sin(pi/n) for i,j in M)
            by[curve].append(ring)
            match.append(dict(n=n,pairs=' '.join(tag(e) for e in M),profile=' '.join(map(str,curve)),line=line,polygon=ring))
        spreads=[max(v)-min(v) for v in by.values()]
        summary.append(dict(n=n,matchings=sum(map(len,by.values())),profiles=len(by),
                distinct_cost_profiles=int(sum(v>1e-10 for v in spreads)),max_spread=float(max(spreads))))
    write('matchings',match);write('matching_summary',summary)
    return summary

def states(d):
    # Orthonormal direct-sum sectors at all three parties, including spectators.
    f=np.zeros((2*d+1,)*3,complex)
    for i in range(1,d+1):
        f[i,i,0]=1; f[d+i,0,i]=1; f[0,d+i,d+i]=1
    g=np.zeros_like(f); diag=np.arange(2*d+1)
    g[diag,diag,diag]=1;g[0,0,0]=np.sqrt(d)
    return f/np.sqrt(3*d),g/np.sqrt(3*d)
def modular(x,ab,ac,bc):
    # Three cut weights solve weight_i + weight_j = edge_ij.
    r=np.array([ab+ac-bc,ab+bc-ac,ac+bc-ab])/2
    u=np.zeros_like(x)
    for i in range(3):
        X=np.moveaxis(x,i,0)
        A=X.reshape(len(X),-1)
        eig,U=np.linalg.eigh(A @ A.conj().T)
        assert eig.min()>0
        K=(U*(-np.log2(eig)))@U.conj().T
        u+=r[i]*np.moveaxis((K@A).reshape(X.shape),0,i)
    mean=np.vdot(x,u).real
    return mean,float(np.linalg.norm(u-mean*x)**2)
def local_change(x,rng):
    for i,d in enumerate(x.shape):
        z=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
        U=np.linalg.qr(z)[0]
        x=np.moveaxis(np.tensordot(U,x,axes=(1,i)),0,i)
    return x
def iso_checks():
    rng=np.random.default_rng(82643)
    rows=[];spec=[]; errors=[]
    for d in [2,3,4,8,16]:
        f,g=states(d)
        for kind,X in [('flags',f),('diagonal',g)]:
            for altered in [False,True]:
                x=local_change(X,rng) if altered else X
                for A in cuts(3):
                    p=spectrum(x,A)
                    target=np.array([1/3]+[1/(3*d)]*(2*d))
                    checkclose(p,target)
                    errors.append(float(abs(p-target).max()))
                    spec.append(dict(d=d,state=kind,rotated=int(altered),cut=tag(A),entropy=entropy(p),eigenvalues=' '.join(map(str,p))))
                for edges in [(1.,1.,1.),(1.,1.,2.),(1.1,1.5,1.8)]:
                    D=sum(edges)/2; w=np.array(edges)*log2(d)
                    exact=D*(log2(sum(2**(w/D))) if kind=='flags' else log2(2*d+1))
                    rate=D*(log2(3)+(2/3)*log2(d))
                    var=np.var(w) if kind=='flags' else 2/9*(D*log2(d))**2
                    m,v=modular(x,*edges)
                    checkclose((m,v),(rate,var))
                    rows.append(dict(d=d,state=kind,rotated=int(altered),AB=edges[0],AC=edges[1],BC=edges[2],
                                     exact=exact,rate=rate,variance=var,operator_mean=m,operator_variance=v))
    write('isospectral_cuts',spec);write('modular_variance',rows)
    return max(errors)
def finite_checks():
    # d=2. Weighted diagonal tiers have multiplicity C(n,k)*4^k.
    rows=[];D=1.5;R=D*log2(3)+1
    for n in range(1,1025):
        k=np.arange(n+1); mass=binom.pmf(k,n,2/3)
        # Full flag state has exact price nR. Test the diagonal at that price.
        low=np.r_[0.,np.cumsum(mass)]
        # Dual norm bound with tau=2^(-t/2)*3^(-n/2), including the tau=0 option.
        def upper(t):
            factor=1.-2.**(np.minimum(0.,k-t)*.5)
            return np.sqrt(mass@(factor**2))+2.**((2*n/3-t)/2)
        opt=minimize_scalar(upper,bounds=(2*n/3,n+2),method="bounded")
        split=float(opt.x)
        ub=float(min(1.,upper(split)**2))
        # Achievable by selecting the most probable diagonal strings up to the budget.
        # Exact integer cube root for floor(3^n 2^(2n/3)).
        t=27**n*4**n
        a=0;b=1<<((t.bit_length()+2)//3)
        while b-a>1:
            mid=(a+b)//2
            if mid**3<=t:a=mid
            else:b=mid
        left=a
        count=1
        for j in range(n+1):
            if j:count=count*4*(n-j+1)//j
            if left<count:break
            left-=count
        lb=float(low[j]+mass[j]*(left/count))
        assert lb<=ub+2e-12
        rows.append(dict(n=n,t=split,fidelity_lower=lb,fidelity_upper=ub,flag_fidelity=1.))
    write('fidelity_bounds',rows)
    return [rows[i-1] for i in [64,256,512,1024]]
def dense_arithmetic():
    # Integer example AB(4), AC(4), 2*product, coordinates 0,1,2.
    u=np.zeros((9,5,5),dtype=np.int64)
    for i in range(4):
        u[i,i,0]=1;u[i+4,4,i+1]=1
    u[8,4,0]=2
    rr=[]
    for n in [1,2]:
        x=u if n==1 else np.kron(u,u)
        for q in range(1,n+2):
            for budget in [0,2,3,4]:
                g=np.zeros_like(x); z=np.zeros_like(x)
                weight=0; bad=0
                for word in product([0,1,2],repeat=n):
                    v=np.ones((1,1,1),dtype=np.int64)
                    w=0
                    for i in word:
                        sector=u.copy()
                        sector[:4*i]=0;sector[4*i+4:]=0
                        v=np.kron(v,sector)
                        w+=[2,4,0][i]
                    if word.count(2)>=q:g+=v
                    elif w<=n*budget:
                        z+=v
                        weight+=2**(w/2)
                    else:bad+=1
                assert (g%2**q==0).all() and weight<=3**n*2**(n*budget/2)+1.e-9
                err=np.sum((x-z-g)**2)/np.sum(x*x)
                checkclose(err,bad/3**n)
                rr.append(dict(n=n,q=q,budget_per_copy_above_flag=budget,squared_error=err,discarded=bad))
    write('dense_arithmetic',rr)
def arithmetic():
    # L=count of third letters, J-nR=2*(count of AC letters-L).
    # Conditional on L=l, the number of AC letters is Bin(n-l,1/2).
    rows=[]
    limits={}
    for n in list(range(3,301,3))+[360,480,600,720,960,1200,1500,1920,3000,6000,12000,24000]:
        for shift in [-.25,0,.25]:
            q=int(np.floor(n/3+shift*sqrt(n)))
            if q<1:continue
            l=np.arange(q)
            prob=binom.pmf(l,n,1/3)*binom.sf(l,n-l,.5)
            err=fsum(prob)
            if n<=60:
                direct=sum(comb(n,i)*comb(n-i,j) for i in range(q) for j in range(i+1,n-i+1))/3**n
                checkclose(err,direct)
            # corr = -sqrt(3)/2. Gaussian integral at shifted modulus.
            if shift not in limits:
                limits[shift]=quad(lambda z:norm.pdf(z)*norm.cdf(-sqrt(3)*z),-np.inf,shift*3/sqrt(2),epsabs=2e-13)[0]
            limit=limits[shift]
            if shift==0:checkclose(limit,5/12)
            rows.append(dict(n=n,q=q,shift=shift,construction_squared_error=err,limit=limit))
    write('arithmetic',rows)
    # Primitive orthogonally equivalent integer matrices and the q=1 rounding residual.
    U=np.array([[3,4],[-4,3]])
    assert np.array_equal(U@U.T,25*np.eye(2))
    x=np.eye(1,dtype=int)
    for n in range(1,8):
        x=np.kron(x,U)
        checkclose(np.linalg.norm(x%2)/np.linalg.norm(x),5.**(-n))
    return [r for r in rows if r['shift']==0 and r['n'] in (60,240,960,1920,24000)]
def figures():
    def read(name):
        return np.genfromtxt(DATA/(name+'.csv'),delimiter=',',names=True)
    fig,ax=plt.subplots(1,2,figsize=(8.5,3.18),layout='constrained')
    a=read('fidelity_bounds');b=read('arithmetic')
    L=ax[0]
    L.fill_between(a['n'],a['fidelity_lower'],a['fidelity_upper'],color=BLUE,alpha=.12)
    L.plot(a['n'],a['fidelity_upper'],color=BLUE,label='Converse bound')
    L.plot(a['n'],a['fidelity_lower'],color=GOLD,label='Diagonal truncation')
    L.axhline(1.,color=INK,lw=1.15,ls='--',label='Flag state')
    L.axhline(.5,color=INK,lw=.85,ls=':')
    L.set(xlim=(10,1024),ylim=(.45,1.05),xlabel='Copies',ylabel='Squared fidelity',title='A   Matched spectra at the common rate')
    L.legend(loc='upper right',bbox_to_anchor=(1,.93),fontsize=8)
    R=ax[1]
    for s,c in zip([.25,0,-.25],[BLUE,MINT,GOLD]):
        z=b[(b['shift']==s)&(b['n']>=18)]
        R.semilogx(z['n'],z['construction_squared_error'],lw=1.25,c=c,label=f's = {s:g}')
        R.axhline(z['limit'][0],color=c,lw=1.1,ls='--')
    R.set(xlabel='Copies (log scale)',ylabel='Relative squared error',title='B   Modular truncation at three precisions',ylim=(.08,.55))
    R.legend(loc='lower right',fontsize=8,ncol=3,columnspacing=.85,handlelength=1.4)
    for v in ax:v.grid(axis='y',alpha=.22)
    save(fig,'limits')
    fig,ax=plt.subplots(1,2,figsize=(8.5,2.88),layout='constrained')
    # d=2 isospectral pair on triangles of lengths (1,1,r)
    r=np.linspace(.001,2,501)
    D=1+r/2
    R=D*log2(3)+(2/3)*D
    flag=D*np.log2(2*2**(1/D)+2**(r/D)); diagonal=D*log2(5)
    vf=2*(1-r)**2/9;vg=2*D**2/9
    write('shapes',[dict(r=x,flag=f,diagonal=g,rate=t,flag_var=i,diagonal_var=j)
                    for x,f,g,t,i,j in zip(r,flag,diagonal,R,vf,vg)])
    for A,y,z,title in zip(ax,[flag-R,vf],[diagonal-R,vg],['Exact price minus smooth rate','Price variance']):
        A.plot(r,z,c=GOLD,label='Diagonal',lw=1.9)
        A.plot(r,y,c=BLUE,label='Flagged wires',lw=1.9)
        A.axvline(1,color=INK,ls=':',lw=.9)
        A.grid(axis='y',alpha=.25); A.set(xlim=(0,2),xlabel='Third side length',title=title)
    ax[1].legend(loc='upper left',fontsize=8)
    save(fig,'shapes')
if __name__=='__main__':
    report={'python':platform.python_version(),'numpy':np.__version__,'scipy':scipy.__version__,
            'matplotlib':mpl.__version__,'seed':82643,'matchings':matching_checks(),
            'max_spectrum_error':iso_checks(),'fidelity':finite_checks(),'arithmetic':arithmetic()}
    dense_arithmetic()
    figures()
    s=json.dumps(report,indent=2)
    (DATA/'results.json').write_text(s+'\n',encoding='utf8')
    print(s)
