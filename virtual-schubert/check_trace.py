"""Exact tests of the positive Schubert trace and the constructed witness.

The calculation uses the alternating numerator for a Schur function
times an ordinary semistandard-tableau character in the ring
x_i^r = (-1)^(k-1). There are no fusion coefficients in the check.
"""
from collections import Counter
from functools import cache
from itertools import combinations, product
from math import gcd


@cache
def kostka(lam, content):
    # Remove the largest tableau letter as a horizontal strip.
    if not content:
        return int(not lam)
    if not lam or len(lam) > len(content) or lam[0] < content[0]:
        return 0
    if len(lam)==1:
        return int(sum(content)==lam[0])
    target=sum(lam)-content[0]
    choices=(range(b,a+1) for a,b in zip(lam,lam[1:]+(0,)))
    return sum(kostka(tuple(j for j in mu if j),content[1:])
               for mu in product(*choices) if sum(mu)==target)


def shape(columns,k):
    return tuple(sum(h>i for h in columns) for i in range(k))


def witness(lam,r,k):
    d,rem=divmod(sum(lam),r)
    assert rem==0
    x=0
    cols=[]
    for j in range(r-k):
        cols.append(x)
        x=(x+sum(h>j for h in lam)-d)%k
    assert x==0
    return shape(cols,k)


def diag_terms(mu,r,k):
    # Coefficient of x^(mu+rho) in A_(mu+rho)*s_lam mod x_i^r=sign.
    # For any permutation of the alternant, its exponents determine
    # the possible tableau content, since each count <= r-k < r.
    u=[a+k-i-1 for i,a in enumerate(mu)]
    terms=Counter()
    def visit(pos,mask,sign,content):
        if pos==k:
            terms[tuple(sorted(content,reverse=True))]+=sign
            return
        for j,b in enumerate(u):
            if mask>>j & 1:
                continue
            v=(u[pos]-b)%r
            if v>r-k:
                continue
            parity=(mask>>(j+1)).bit_count()+(k-1)*(u[pos]<b)
            visit(pos+1,mask|(1<<j),(-1)**parity*sign,
                  content+(v,) if v else content)
    visit(0,0,1,())
    return {c:m for c,m in terms.items() if m}


def weight(terms,lam):
    shape=tuple(a for a in lam if a)
    return sum(m*kostka(shape,c) for c,m in terms.items() if sum(c)==sum(shape))


def check():
    cases=traces=0
    for r in range(2,15):
        for k in range(1,r):
            parts=[tuple(a-i for i,a in reversed(list(enumerate(I))))
                   for I in combinations(range(r),k)]
            total=Counter()
            if r<=12:
                diag={mu:diag_terms(mu,r,k) for mu in parts}
                for terms in diag.values():
                    total.update(terms)
            for lam in parts:
                if sum(lam)%r!=0:
                    continue
                mu=witness(lam,r,k)
                t=diag[mu] if r<=12 else diag_terms(mu,r,k)
                a=weight(t,lam)
                assert a>0,(r,k,lam,mu,a)
                cases+=1
                if r<=12:
                    t=weight(total,lam)
                    p=r//gcd(k,r)
                    assert t%p==0 and t>=p*a,(r,k,lam,t,a)
                    traces+=1
    print(f"{cases} explicit diagonal witnesses through r=14 passed.")
    print(f"{traces} exact Schubert traces through r=12 passed.")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    check()

