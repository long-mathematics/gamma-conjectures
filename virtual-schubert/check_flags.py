"""Independent finite checks. Python 3.12, standard library only.
Use exterior Pieri offsets, not affine fusion, to check the trace witness.
"""
from itertools import combinations,product
from math import comb,gcd
from functools import cache
from collections import defaultdict
from fractions import Fraction as Q

def gap():
    count=0
    for r in range(2,11):
        for mask in range(1,2**(r-1)):
            ks=[0]+[i for i in range(1,r) if mask>>(i-1)&1]+[r]
            ds=[b-a for a,b in zip(ks,ks[1:])]
            h=[x+y for x,y in zip(ds,ds[1:])]
            def C(a):
                return sum(x*(ds[j]-a[j]) for i,x in enumerate(a) for j in range(i+1,len(ds)))
            for w in product(*(range(a+1) for a in ds)):
                t=sum(w)
                S=[min(k,t) for k in ks]
                p=[b-a for a,b in zip(S,S[1:])]
                assert C(p)==sum(i*j for i,j in zip(h,S[1:]))-ks[-2]*t
                x=[s-sum(w[:i]) for i,s in enumerate(S)]
                gap=C(w)-C(p)+sum(i*j for i,j in zip(h,x[1:]))
                square=sum((i-j)**2 for i,j in zip(p,w))
                assert 2*gap==square+2*sum(x[i+1]*(ds[i]-p[i]+p[i+1]) for i in range(len(h)))
                assert gap>=0 and (gap==0)==(list(w)==p)
                count+=1
    print(count,'flag intersection strata verified.')

def desc():
    # T_{m,d} on P^(r-1) from the divisor recurrence.
    # Independent hypergeometric fingerprint via the unit pairing.
    tests=0
    for r in range(2,10):
        @cache
        def T(m,d,j,i):
            if min(m,d)<0 or not 0<=j<r:return Q(0)
            if m==0:return Q(int(d==0 and i==j))
            if d==0:return Q(0)
            return (T(m-1,d-(i==0),j,(i-1)%r)-T(m-1,d,j+1,i))/d
        for d in range(1,8):
            # string equation with a unit in slot two gives one-point invariants
            A=[Q(1)]+[Q(0)]*(r-1)
            for l in range(1,d+1):
                for _ in range(r):
                    for j in range(r):
                        A[j]=(A[j]-(A[j-1] if j else 0))/l
            for j in range(r):
                assert T(r*d+r-1-j,d,j,r-1)==A[r-1-j]
                tests+=1
        if r==2:
            assert [T(1,1,1,0),T(2,1,0,0),T(3,2,1,0)]==[1,-1,Q(1,2)]
    print(tests,'projective two-point coefficients against inverse factorial series.')

def trace_test():
    total=witness=fixed=0
    for r in range(2,10):
        for k in range(1,r):
            s=r-k
            sets=list(combinations(range(r),k))
            @cache
            def elementary(a,h):
                if h<0 or h>k:return ()
                # Multiply alternant by e_h. Wrapping exponents preserves sign.
                out=[]
                for I in combinations(range(k),h):
                    b=tuple(sorted((x+(j in I))%r for j,x in enumerate(a)))
                    if len(set(b))==k:out.append(b)
                return tuple(out)
            for M in range(r):
                g=gcd(r,M)
                v=sum(tuple(sorted((x+M)%r for x in a))==a for a in sets)
                assert v==(comb(g,k*g//r) if k*M%r==0 else 0)
                fixed+=1
            for A in sets:
                lam=[v-i for i,v in reversed(list(enumerate(A)))]
                if sum(lam)%r: continue
                d=sum(lam)//r
                h=tuple(sum(v>=j for v in lam) for j in range(1,s+1))
                x=[0]
                for c in h:x.append((x[-1]+c-d)%k)
                assert x[-1]==0
                test=tuple(i+sum(v>=k-i for v in x[:-1]) for i in range(k))
                @cache
                def coeff(a,cols):
                    # Dual Jacobi-Trudi expansion along row i
                    if not cols:return {a:1}
                    i=s-len(cols)
                    acc=defaultdict(int)
                    for m,j in enumerate(cols):
                        for b in elementary(a,h[i]-i+j):
                            for out,y in coeff(b,cols[:m]+cols[m+1:]).items():
                                acc[out]+=(-1)**m*y
                    return {z:v for z,v in acc.items() if v}
                diag=[coeff(a,tuple(range(s))).get(a,0) for a in sets]
                assert min(diag)>=0 and diag[sets.index(test)]>=1,(r,k,A,diag,test)
                assert sum(diag)%(r//gcd(r,k))==0
                witness+=1
                total+=len(diag)
    print(fixed,'cyclic counts,',witness,'fusion witnesses and',total,'diagonal entries verified by alternants.')

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Enable assertions.')
    gap()
    desc()
    trace_test()

