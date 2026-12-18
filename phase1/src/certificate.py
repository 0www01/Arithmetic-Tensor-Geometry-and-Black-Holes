"""Integer-only upper bound for the n=64 diagonal example in the paper."""
from fractions import Fraction as Q
from math import comb,isqrt

def upper_bound(n=64,t=48,precision=10**14):
    # tau = 3^(-n/2) 2^(-t/2). Round down the subtracted powers.
    def floorroot(x):
        return Q(isqrt((x.numerator*precision**2)//x.denominator),precision)
    square=sum(Q(comb(n,k)*2**k,3**n)*(1-floorroot(Q(2)**(k-t)))**2
               for k in range(min(n+1,t)))
    # k >= t gives zero. Round both summands of the dual bound up.
    first=floorroot(square)+Q(1,precision)
    # second = 2^((2n-3t)/6)
    x=Q(2)**(2*n-3*t)
    lo,hi=0,precision*max(1,x.numerator)+1
    while hi>lo+1:
        mid=(hi+lo)//2
        if mid**6*x.denominator<=precision**6*x.numerator:
            lo=mid
        else:
            hi=mid
    return (first+Q(hi,precision))**2

if __name__=='__main__':
    u=upper_bound()
    print('Rational upper bound:',u)
    print('Decimal approximation:',float(u))
    assert u<Q(874,1000)
