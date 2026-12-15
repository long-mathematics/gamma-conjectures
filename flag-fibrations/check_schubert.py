"""Arithmetic checks of the Schubert pushforward calculation.
Use the bialternant evaluation at roots of x^r = (-1)^(k-1).
No virtual class or transversality assertion is checked by this file.
"""
from itertools import combinations
from collections import Counter

def shifted(part,r,shift):
    k=len(part)
    exps=[p+k-i-1 for i,p in enumerate(part)]
    reduced=[divmod(x+shift,r) for x in exps]
    residues=[x for _,x in reduced]
    assert len(set(residues))==k
    changes=sum(a<b for i,a in enumerate(residues) for b in residues[i+1:])
    assert (changes+(k-1)*sum(q for q,_ in reduced))%2==0
    return tuple(v-k+i+1 for i,v in enumerate(sorted(residues,reverse=True)))

def incidence():
    count=exc=0
    for r in range(2,51):
        for k in range(1,r):
            f=k*(r-k)
            for t in range(r):
                s=min(k,t)
                init=f-r*s+k*t
                assert init>=0
                part=shifted((0,)*k,r,-t)
                assert part==(r-max(k,t),)*s+(0,)*(k-s)
                assert init==f-sum(part)
                for d in range(1,s+2):
                    l=max(0,s-d,k+t-r)
                    bound=f-l*(r-k-t+l)
                    assert init+r*d>bound
                    if l==s-d:
                        assert init+r*d-bound==d*(abs(k-t)+d)
                    exc+=1
                count+=1
    print(f"{count} rectangular classes and {exc} excess-degree estimates passed.")

def schur():
    total=0
    for r in range(2,14):
        for k in range(1,r):
            for seq in combinations(range(r),k):
                part=tuple(x-i for i,x in reversed(list(enumerate(seq))))
                p=part
                for t in range(r):
                    assert shifted(part,r,-t)==p
                    p=shifted(p,r,-1)
                    total+=1
                assert p==part
    print(f"{total} signed determinant shifts on Schubert classes passed.")

def example():
    # Classical limit of four hyperplane classes via single-box Pieri.
    counts=Counter({(0,0):1})
    for j in range(4):
        updated=Counter()
        for (a,b),n in counts.items():
            if a<2:
                updated[a+1,b]+=n
            if b<a:
                updated[a,b+1]+=n
        counts=updated
    assert counts=={(2,2):2}
    print("Four hyperplane conditions on Gr(2,4) in vertical degree zero give 2.")

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    incidence()
    schur()
    example()
