"""Haar emission, prefix modular vectors, escort information and rank budgets."""
import os
for v in ["OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"]:
    os.environ[v]="1"
from pathlib import Path
import csv, math
import numpy as np
from scipy.special import digamma
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parents[1]
for d in ("data","figures"):
    (root/d).mkdir(exist_ok=True)
rng=np.random.default_rng(12182026)
def curve(N,run):
    x=rng.normal(size=2**N)+1j*rng.normal(size=2**N)
    x/=np.linalg.norm(x)
    past=np.zeros_like(x)
    out=[]
    for k in range(N+1):
        m,l=sorted([1<<k,1<<(N-k)])
        a=x.reshape(1<<k,-1)
        u,s,v=np.linalg.svd(a,full_matrices=False)
        p=s*s
        assert p.min()>0 and abs(p.sum()-1)<1e-11
        surprise=-np.log2(p)
        ent=p@surprise
        centered=surprise-ent
        y=((u*(s*centered))@v).ravel()
        cap=p@centered**2
        cov=np.vdot(past,y)
        assert abs(cov.imag)<1.e-10 and abs(np.vdot(y,y)-cap)<1.e-10
        pg=(digamma(m*l+1)-digamma(l+1)-(m-1)/(2*l))/math.log(2)
        rank=np.searchsorted(np.cumsum(p),0.9)+1
        assert rank<=m and p[:rank].sum()>=.9-1e-13
        out.append([N,run,k,ent,pg,np.log2(m),np.log2(rank),cap,cov.real,cap*math.log(2)**2])
        past=y
    return out
names='N draw k entropy page exact smooth90 capacity cov_prev fisher'.split()
runs=[(10,128),(12,64),(14,32),(16,12)]
with (root/'data/haar.csv').open('w',newline='') as fp:
    w=csv.writer(fp)
    w.writerow(names)
    for N,r in runs:
        for j in range(r): w.writerows(curve(N,j))
raw=np.loadtxt(root/'data/haar.csv',skiprows=1,delimiter=',')
navy,sea,rust='#172e4b','#037973','#bd4b25'
fig,axes=plt.subplots(2,2,figsize=(9.1,5.65),layout='constrained')
with (root/'data/haar_summary.csv').open('w',newline='') as fp:
    w=csv.writer(fp)
    w.writerow(['N','k']+[k+s for s in ('_mean','_se') for k in names[3:]])
    for j,(N,r) in enumerate(runs):
        block=raw[raw[:,0]==N,3:].reshape(r,N+1,-1)
        means=block.mean(0)
        se=block.std(0,ddof=1)/math.sqrt(r)
        for k,y in enumerate(means):w.writerow([N,k,*y,*se[k]])
        print(N,'middle',means[N//2],'se',se[N//2])
        for ax,i in zip(axes[1],[4,5]):
            t=np.arange(N+1)-N//2-(.5 if i==5 else 0)
            ax.errorbar(t,means[:,i],yerr=2*se[:,i],c=[rust,'#c59b43',sea,navy][j],
                        label=f'N = {N}',marker='o',ms=3,lw=1.4,capsize=2)
            ax.set(xlim=(-4,4),xlabel='Offset from halfway (qubits)')
    k=np.arange(N+1)
    a,b=axes[0]
    a.plot(k,means[:,2],color=navy,label='Exact price',lw=1.5)
    a.plot(k,means[:,1],color=sea,label='Page mean')
    a.plot(k,means[:,0],'.',color=rust,label='Sample entropy')
    a.plot(k,means[:,3],'--',color=rust,label='90% price')
    a.set(xlabel='Emitted qubits',ylabel='Bits at unit distance')
    a.legend(fontsize=8,frameon=False)
    b.plot(k,means[:,5],'-o',color=sea,label='Covariance with preceding cut',ms=3)
    b.plot(k,means[:,6],'-o',color=rust,label='Escort Fisher information',ms=3)
    b.set(xlabel='Emitted qubits')
    b.legend(fontsize=8,frameon=False)
axes[1,0].legend(fontsize=8,frameon=False)
for ax,t in zip(axes.flat,['A    Entropy and budgets, N = 16','B    Modular statistics, N = 16','C    Capacity (bits squared)','D    Adjacent covariance (bits squared)']):
    ax.set_title(t,loc='left',color=navy,fontsize=11,fontweight='bold')
    ax.grid(axis='y',alpha=.25)
    ax.spines[['right','top']].set_visible(False)
for ext in ['pdf','png']:
    fig.savefig(root/'figures'/('haar.'+ext),dpi=400)
