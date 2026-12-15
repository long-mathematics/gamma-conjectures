"""Type C_n unshifted endpoint V(0) and SVK to Kuznetsov comparison.

Run python flag.py N for one rank N, or python flag.py for ranks 2 through 6.
Append --kernels to double-check all restrictions by direct nullspaces.
Python 3.10+, SymPy, assertions enabled. No input data files.
Global Weyl labels are zero-based in graded lexicographic order.
Other indices are one-based. A positive mutation means right, negative left.
Only lattice claims are verified. The geometric inputs are SVK's parabolic
subcollection, the projective bundle formula and Kuznetsov's exceptional
collection. The script makes no prediction for untested ranks.
"""
import sympy as S
from itertools import combinations
from functools import cache
from math import prod
import sys

def data(n=4,m=0):
    def weyl(a):
        return prod(a)*prod(i*i-j*j for i,j in combinations(a,2))
    N=2*n
    rho=list(range(n,0,-1))
    den=weyl(rho)
    @cache
    def chi(i,j):
        z,r=divmod(weyl([n+i,n-1+j]+rho[2:]),den)
        assert not r
        return z
    def window(d):
        return [0]+[j for l in range(1,d//2+1) for j in (l,-l) if j>-d//2]
    flags=[(m+i,j) for j in window(N-2) for i in window(N)]
    # A projective bundle basis in the order of V(m)
    G=S.Matrix([[chi(i-k,j-l) for i,j in flags] for k,l in flags])
    base=[(s,d) for s in range(1-n,n) for d in range(n if s<0 else n-1)]
    ig=[[(s+i,s+d-i) for i in range(d+1)] for s,d in base]
    T=S.Matrix([[sum(chi(i-k,j-l) for i,j in B) for B in ig] for k,l in flags])
    D=G.inv()*T
    assert all(a.is_Integer for a in D)
    H=D.T*T
    assert H.is_upper and all(a==1 for a in H.diagonal())
    # H unitriangular certifies that D spans the IG lattice, since it descends
    # by symmetry and has full rank N(N-2)/2 by projective bundle formula.
    return flags,base,G,H,D

def check(n=4,m=0,display=True):
    flags,base,G,H,D=data(n,m)
    # Integral elimination, starting at the last ambient row. Right column
    # operations give a basis with increasing final nonzero row numbers.
    V=S.eye(D.cols)
    P=D.copy()
    piv=[]
    h=D.cols
    for i in reversed(range(D.rows)):
        k=next((j for j in range(h) if P[i,j]),None)
        if k is None: continue
        h-=1
        piv.append(i+1)
        V.col_swap(k,h)
        P.col_swap(k,h)
        for j in range(h):
            a,b=P[i,j],P[i,h]
            if not a: continue
            s,t,g=S.gcdex(a,b)
            for M in (P,V):
                u,v=M[:,j],M[:,h]
                M[:,j]=(b//g)*u-(a//g)*v
                M[:,h]=s*u+t*v
        assert not any(P[i,:h])
    assert not h and D*V==P and abs(V.det())==1
    piv=piv[::-1]
    A=V.T*H*V
    dets=[A[:k,:k].det() for k in range(1,A.rows+1)]
    if display: print('n,m',n,m,'pivots',piv,'dets',dets,flush=True)
    return V,dets


from collections import Counter,deque
from itertools import product

def signed_key(x):
    return (x<0,x)
def desc(w):
    return tuple([int(signed_key(x)>signed_key(y)) for x,y in zip(w,w[1:])]+[int(w[-1]<0)])
def inverse(w):
    v=[None]*len(w)
    for j,x in enumerate(w,1):v[abs(x)-1]=j if x>0 else -j
    return tuple(v)
def right(w,i):
    if i==len(w)-1:return w[:-1]+(-w[-1],)
    return w[:i]+(w[i+1],w[i])+w[i+2:]
def first(w):
    v=inverse(w)
    word=[]
    while any(d:=desc(v)):
        i=d.index(1)
        v=right(v,i)
        word.append(i)
    return word

def chosen(n):
    letters=[i for i in range(-n,n+1) if i]
    select=[]
    for a,b in product(letters,repeat=2):
        if abs(a)==abs(b):continue
        w=(a,b)+tuple(i for i in range(1,n+1) if i not in (abs(a),abs(b)))
        select.append(w)
    return sorted(select,key=lambda w:(len(first(w)),first(w)))

def full_labels(n):
    # Indexing only. No full-flag matrix is computed.
    initial=tuple(range(1,n+1))
    labels={initial:0};queue=deque(labels)
    while queue:
        w=queue.popleft()
        for i in range(n):
            u=right(w,i)
            if u in labels:continue
            labels[u]=len(labels);queue.append(u)
    return labels

def pairings(n,w,mon):
    # Dominant weight for left descents. Coordinates here are orthogonal.
    ld=desc(inverse(w))
    dominant=tuple(sum(ld[i:]) for i in range(n))
    E=Counter({dominant:1})
    for j in reversed(first(tuple(-x for x in inverse(w)))):
        E=dem(E,j)
    for j in range(2,n):assert dem(E,j)==E
    # T_w is dual to E. In chi(T_w,mon) its weight sign switches back.
    return [sum(c*weyl(tuple(a+b for a,b in zip(y,x))) for x,c in E.items()) for y in mon]

def dem(E,j):
    F=Counter()
    n=len(next(iter(E)))
    for x,c in E.items():
        d=x[j]-(x[j+1] if j+1<n else 0)
        for k in range(d+1) if d>=0 else range(d+1,0):
            y=list(x)
            if j+1<n:
                y[j]-=k;y[j+1]+=k
            else:y[j]-=2*k
            F[tuple(y)]+=c if d>=0 else -c
    return Counter({a:b for a,b in F.items() if b})
@cache
def denominator(n):
    return vdm(tuple(reversed(range(1,n+1))))
def vdm(x):
    return prod(x)*prod(a*a-b*b for j,a in enumerate(x)for b in x[j+1:])
@cache
def weyl(x):
    n=len(x)
    z,r=divmod(vdm(tuple(v+n-j for j,v in enumerate(x))),denominator(n))
    assert not r;return z

def normalized(H,V):
    V=V.copy()
    G=V.T*H*V
    for i in range(V.cols):
        assert G[i,i]==1
        Z=G[i+1:,i]
        V[:,i+1:]-=V[:,i]*Z.T
        G[i+1:,i+1:]-=Z*G[i,i+1:]
    B=V.T*H*V
    assert B.is_upper and all(a==1 for a in B.diagonal())
    return V

def triangular(V):
    cols=[]; rows=[]
    for _ in range(V.cols):
        for i in range(V.cols):
            if i in cols:continue
            support=[j for j in range(V.rows) if j not in rows and V[j,i]]
            if len(support)==1 and abs(V[support[0],i])==1:
                rows.extend(support);cols.append(i);break
        else:break
    if len(rows)==V.cols:assert V[rows,cols].is_upper
    return rows,cols

def word(n,p):
    order=list(range(n))
    out=[]
    for i,a in enumerate(p):
        j=order.index(a)
        while j>i:
            order[j],order[j-1]=order[j-1],order[j];out.append(j);j-=1
    assert order==p
    return out

def check_prefix(M,indices,G,tests):
    ids=sorted(indices)
    for other in tests:
        Y=M[other,ids].nullspace()
        if not Y: continue
        T=S.Matrix.hstack(*Y)
        # Identity rows ensure a saturated basis for every induced intersection.
        assert all(a.is_Integer for a in T)
        assert set(map(tuple,S.eye(T.cols).tolist()))<=set(map(tuple,T.tolist()))
        assert (T.T*G[ids,ids]*T).det()==1

def mutate(V,H,j):
    k=abs(j)-1
    a,b=V[:,k],V[:,k+1]; c=(a.T*H*b)[0]
    if j>0:V[:,k],V[:,k+1]=b,a-c*b
    else:V[:,k],V[:,k+1]=b-c*a,a

def tracking(L,K,sel):
    n=len(sel[0])
    p,q=triangular(L)
    r=L.rows
    assert len(p)==r
    X=L.inv()
    for name,good in [('two-plane',0),('line',1),('ambient',None)]:
        J=[i for i,w in enumerate(sel[::-1]) if good is None or not desc(w)[good]]
        H=K[J,J]
        T=S.eye(len(J))
        for j in word(len(J),[J.index(u) for u in p if u in J]):
            mutate(T,H,j)
        A=X[:,J]*T
        E=A.T*L.T*K*L
        assert (E*A).is_upper and all(z==1 for z in (E*A).diagonal())
        order=q.copy()
        pos=[j if u in J else None for j,u in enumerate(p)]
        k=0
        for i,v in enumerate(pos):
            if v is not None:
                assert A[q[i],k] and not any(A[q[i+1:],k])
                pos[i]=(list(A[:,k]),list(E[k,:]))
                k+=1
        changes=left=right=0
        def add(a,t,b):
            return tuple([u+t*v for u,v in zip(x,y)] for x,y in zip(a,b))
        for j in reversed(word(r,q)):
            a,b=pos[j-1:j+1]
            s,t=order[j-1:j+1]
            order[j-1],order[j]=t,s
            if b is None or b[0][s]==0:
                if b is None or a is None:
                    pos[j],pos[j-1]=a,b
                    continue
            if a is None:continue
            assert a[0][s] and b[0][t] and not a[0][t]
            c=sum(u*v for u,v in zip(a[1],b[0]))
            changes+=1
            if not b[0][s]:
                pos[j-1],pos[j]=b,add(a,-c,b)
                right+=1
            elif b[0][s]==a[0][s]*c:
                pos[j-1],pos[j]=add(b,-c,a),a
                left+=1
            else:
                raise AssertionError(('more than a single mutation',n,name,j))
        assert order==list(range(r))
        print(n,name,'changing steps',changes,'all single',flush=True)
        assert changes==left+right
        B=S.Matrix.hstack(*[S.Matrix(a[0]) for a in pos if a])
        for k,a in enumerate(pos):
            if a is not None:assert a[0][k] and not any(a[0][k+1:])
        assert abs((L*B)[J,:].det())==1
        F=B.T*L.T*K*L*B
        assert F.is_upper and all(z==1 for z in F.diagonal())


def common(H,M,tests,labels):
    assert M.rows==M.cols and abs(M.det())==1 and all(a.is_Integer for a in M)
    assert H.is_upper and all(a==1 for a in H.diagonal())
    V=normalized(H,M)
    G=M.T*H*M
    m=M.cols
    print("Pivots found in normalized matrix",len(triangular(V)[0]),"of",m)
    p,q=triangular(M)
    assert len(q)==m
    order=list(range(m))
    pos=word(m,q)
    if '--kernels' in sys.argv:
        for k in range(1,m+1):check_prefix(M,range(k),G,tests)
    U=V.copy();signed=[]
    for j in pos:
        order[j-1],order[j]=order[j],order[j-1]
        if '--kernels' in sys.argv:check_prefix(M,order[:j],G,tests)
        # Express the new raw first member in the current normalized pair.
        # Its coefficient on the old second member is +1 by unitriangularity.
        a,b=U[:,j-1],U[:,j]
        c=(a.T*H*b)[0]
        y=M[:,order[j-1]]
        assert (b.T*H*y)[0]==1
        offset=(a.T*H*y)[0]-c
        assert offset in (0,-c)
        signed.append(j if offset==0 else -j)
        mutate(U,H,signed[-1])
    T=S.eye(m)
    initial=word(m,p)
    for j in initial: mutate(T,H,j)
    assert all(T[:,i]==U[:,i] or T[:,i]==-U[:,i] for i in range(m))
    restore=[-j for j in reversed(signed)]
    for j in restore: mutate(T,H,j)
    assert all(T[:,i]==V[:,i] or T[:,i]==-V[:,i] for i in range(m))
    print("Coordinate order",*[labels[i] for i in p])
    print("Raw column order (one-based)",*[i+1 for i in q])
    print("Initial internal sort",len(initial),"restoring moves",len(restore),
          "R",sum(j>0 for j in restore),"L",sum(j<0 for j in restore))
    print("Restoring word",*restore)
    return p,q,restore


def compare(H,B,labels,name):
    # Verify a common order for two semiorthonormal bases. Check each
    # mutation as well as the signed triangular coordinate comparison.
    u,v=triangular(B)
    assert len(u)==B.cols and H.rows==B.rows==B.cols
    R=S.eye(H.rows)
    Q=B.copy()
    a,b=word(H.rows,u),word(H.rows,v)
    for j in a:mutate(R,H,j)
    for j in b:mutate(Q,H,j)
    assert all(R[:,i]==Q[:,i] or R[:,i]==-Q[:,i] for i in range(B.cols))
    for j in reversed(b):mutate(R,H,-j)
    assert all(R[:,i]==B[:,i] or R[:,i]==-B[:,i] for i in range(B.cols))
    print(name,'sorting lengths',len(a),len(b))
    print('Row order',*[labels[i] for i in u])
    print('Column order',*[i+1 for i in v],flush=True)

def selected_case(n):
    sel=chosen(n)
    labels=full_labels(n)
    assert [labels[w] for w in sel]==sorted(labels[w] for w in sel)
    flags,base,G,H,D=data(n)
    mon=[(i,j)+(0,)*(n-2) for i,j in flags]
    # T_w descends for selected w, since omitted roots give Demazure
    # invariance (also checked in pairings). Hence X_w-T_w belongs to the
    # intersection of the previous and selected SVK spans, which is exactly
    # the previous selected span. Orthogonalize selected columns alone.
    E=(S.Matrix([pairings(n,w,mon)for w in sel])*G.inv()).T
    assert all(a.is_Integer for a in E)
    X=normalized(G.T,E)[:,::-1]
    K=X.T*G*X
    L=X.inv()
    assert X.T*G==K*L
    names=[labels[w] for w in sel[::-1]]
    tests=[[i for i,w in enumerate(sel[::-1]) if desc(w)[j]]for j in [0,1]]
    assert not any((L*D)[tests[0],:]) and not any(L[tests[1],:2*n])
    J=[i for i,w in enumerate(sel[::-1]) if not desc(w)[0]]
    B=(L*D)[J,:]
    assert B.T*K[J,J]*B==H
    print('Rank',n,'IG twist',1-n)
    compare(K[J,J],B,[names[i] for i in J],'SVK to Kuznetsov')
    print('Initial stable extraction',sum(len(labels)-1-k-v for k,v in enumerate(names)))
    p,q,r=common(K,L,tests,names)
    tracking(L,K,sel)
    if n>=4:
        a,b=triangular(B)
        planes={J[u]:v for u,v in zip(a,b)}
        ray=dict(zip(p,q))
        def conflicts():
            for i in planes:
                for j in planes:
                    if i!=j and B[J.index(j),planes[i]] and L[i,ray[j]]:
                        yield (names[i],names[j],planes[i]+1,ray[j]+1)
        print('Opposite constraints (row A, row B, plane column, raw column)',next(conflicts()))
    V,dets=check(n)
    assert all(a==1 for a in dets)
    Z=normalized(H,V)
    compare(H,Z,list(range(1,H.rows+1)),'Kuznetsov to induced endpoint')

if __name__=="__main__":
    import sys
    if not __debug__:raise RuntimeError("Enable assertions")
    ranks=[int(s) for s in sys.argv[1:] if s!='--kernels'] or range(2,7)
    for n in ranks:selected_case(n)

