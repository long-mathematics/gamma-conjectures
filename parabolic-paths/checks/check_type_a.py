"""Independent finite tests for the type A theorem (Python 3.10+).
Schubert polynomials from divided differences, Euler pairing by BWB,
Levi factors by alternation in each block. No CAS or files required.
These are tests of characters, not a substitute for the Ext argument.
"""
import itertools,math,functools
@functools.cache
def sch(w):
    n=len(w)
    # Partial divided difference on an ascent, from the larger permutation.
    for i in range(n-1):
        if w[i]<w[i+1]:
            out={}
            for a,b in sch(w[:i]+(w[i+1],w[i])+w[i+2:]).items():
                l,r=a[i:i+2]
                for j in range(min(l,r),max(l,r)):
                    x=a[:i]+(j,l+r-1-j)+a[i+2:]
                    out[x]=out.get(x,0)+b*(1 if l>r else -1)
            return {a:b for a,b in out.items() if b}
    return {tuple(reversed(range(n))):1}
@functools.cache
def chi(z):
    n=len(z)
    return math.prod(z[i]-z[j]+j-i for i in range(n) for j in range(i+1,n))//math.prod(math.factorial(i) for i in range(n))
def eu(u,v):
    return sum(a*b*chi(tuple(y-x for x,y in zip(i,j))) for i,a in sch(u).items()for j,b in sch(v).items())

def code(w):
    return tuple(sum(y<x for y in w[i+1:]) for i,x in enumerate(w))
def inverse(w):
    return tuple(w.index(i) for i in range(len(w)))
def desc(w):
    return {i+1 for i in range(len(w)-1) if w[i]>w[i+1]}
def irreducibles(P,J,n):
    # Highest-weight decomposition. Divide the alternating character
    # into orbits after adding each Levi rho. Return LOWEST weights.
    cuts=(0,)+tuple(sorted(J))+(n,)
    result={}
    for a,m in P.items():
        v=()
        for l,r in zip(cuts,cuts[1:]):
            shifted=[a[j]+r-1-j for j in range(l,r)]
            if len(set(shifted))!=len(shifted):break
            if sum(i<j for i,j in itertools.combinations(shifted,2))%2:m=-m
            v+=tuple(x-i for i,x in enumerate(sorted(shifted)))
        else:
            result[v]=result.get(v,0)+m
    return {v:m for v,m in result.items() if m}

def verify(n):
    W=sorted(itertools.permutations(range(n)),key=lambda w:(sum(code(w)),inverse(w)))
    assert len(set(map(code,W)))==math.factorial(n)
    # Only equal lengths need Weyl sums. For lower lengths the shifted
    # vector is nonnegative with sum smaller than 0+...+(n-1).
    checks=0
    for i,w in enumerate(W):
        a=code(w)
        assert desc(w)==desc(a)
        assert sch(w)[a]==1
        for b,m in sch(w).items():
            assert m>0 and b[::-1]<=a[::-1] and sum(a)==sum(b)
            assert all(0<=e<n-k for k,e in enumerate(b))
        for j in range(i,-1,-1):
            v=W[j]
            if sum(code(v))<sum(a):break
            assert eu(w,v)==int(i==j)
            checks+=1
    total=0
    for mask in range(1<<(n-1)):
        J={j for j in range(1,n) if (mask>>(j-1))&1}
        S=[w for w in W if desc(w)<=J]
        valid={code(w) for w in S}
        cuts=[0]+sorted(J)+[n]
        assert len(S)*math.prod(math.factorial(j-i) for i,j in zip(cuts,cuts[1:]))==len(W)
        # Every allowed permutation has symmetric character in each Levi block.
        for w in S:
            P=sch(w)
            for a,m in P.items():
                for j in range(1,n):
                    if j not in J:
                        assert P[a[:j-1]+(a[j],a[j-1])+a[j+1:]]==m
            L=irreducibles(P,J,n)
            c=code(w)
            assert L[c]==1 and all(v in valid and v[::-1]<=c[::-1] and m>0 for v,m in L.items())
            if len(J)==1:assert L=={c:1}
            total+=1
    print(f'n={n}: {len(W)} permutations, {1<<(n-1)} flag types, {checks} Euler entries, {total} Levi decompositions.')
if __name__=='__main__':
    if not __debug__:raise RuntimeError("Run with assertions enabled")
    for n in range(2,7):verify(n)

