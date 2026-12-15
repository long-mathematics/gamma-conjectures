"""Exact checks for the path from Q^5 to OG(2,7) through OFl(1,2;7).

Run python check_og27.py with SymPy and NumPy. No input files are needed.
NumPy only proposes dyadic centres. All acceptance tests use exact arithmetic.
Use --save to export interval discs and --export for restrict_flags.py input.
"""
import sys
from json import dump
from collections import deque
from fractions import Fraction as F
from itertools import product
from functools import cache
from math import isqrt,comb
import numpy as np
import sympy as s
from sympy import Matrix,eye,Rational,kronecker_product as kron



# Type B3 cosets and quantum Chevalley
I=s.eye(3)
simple=[I.elementary_col_op('n<->m', col1=0,col2=1),I.elementary_col_op('n<->m', col1=1,col2=2),s.diag(1,1,-1)]
W={tuple(I):(I,0)}
queue=deque(W)
while queue:
    a,l=W[queue.popleft()]
    for b in simple:
        v=a*b
        if tuple(v) not in W:
            W[tuple(v)]=(v,l+1)
            queue.append(tuple(v))
def ell(x):
    return W[tuple(x)][1]
pos=[]
for i in range(3):
    pos.append(I[:,i])
    for j in range(i+1,3):
        pos.extend([I[:,i]-I[:,j], I[:,i]+I[:,j]])
roots=[]
for r in pos:
    cor=2*r/(r.dot(r))
    roots.append((I-r*cor.T,cor[0],cor[0]+cor[1],sum(cor)/2))

z,y,t=s.symbols('z y t')
@cache
def div(ids=(0,1)):
    def minimal(a):
        while True:
            for j in range(3):
                if j not in ids and ell(a*simple[j])<ell(a):
                    a=a*simple[j];break
            else:return a
    R=[a for a,l in W.values() if minimal(a)==a]
    L=list(map(ell,R))
    N=len(R)
    M=[s.zeros(N) for j in range(3)]
    idx={(0,1):(2,3,0),(0,):(5,0,0),(1,):(0,4,0)}[ids]
    for j,a in enumerate(R):
        for b,*c in roots:
            q=(z**c[0] if 0 in ids else 1)*(y**c[1] if 1 in ids else 1)
            d=sum(u*v for u,v in zip(idx,c))
            i=R.index(minimal(a*b))
            for k in ids:
                if L[i]==L[j]+1:
                    M[k][i,j]+=c[k]
                elif L[i]==L[j]+1-d:
                    M[k][i,j]+=c[k]*q
    return M,idx,L,R
@cache
def poly(ids=(0,1)):
    M,idx,L,R=div(ids)
    A=sum((x*m for x,m in zip(idx,M)),s.zeros(len(R)))
    return A.charpoly(t).as_expr()


# Leading and first-order operators
e,u=s.symbols("e u")
def classical(a):return a.subs({z:0,y:0})
def scaling(i):
    M,idx,degrees,R=div()
    N,J,levels,W=div((i,))
    D=N[i]
    c=J[i]
    n=len(W)
    B=Matrix.hstack(*(eye(24)[:,R.index(g)] for g in W))
    H=M[i]
    assert classical(H)*B==B*classical(D)
    P=classical(M[1-i])-Rational(1,1+i)*classical(H)
    f=24//n
    T=Matrix.hstack(*[P**k*B for k in range(f)])
    Y=s.diag(*([e**k for k in levels]*f))
    U=Y*T.inv()
    V=T*Y.inv()
    q=(z,y)[i]
    subs={q:e**c*u,(z,y)[1-i]:1}
    A=(U*(2*M[0]+3*M[1]).subs(subs)*V).applyfunc(s.cancel)
    B=(U*M[i].subs(subs)*V/e).applyfunc(s.cancel)
    assert all(x.is_polynomial(e,u) for x in list(A)+list(B))
    if i==0:
        C=Matrix([[0,0,2,0],[1,0,0,2],[0,1,0,0],[0,0,1,0]])
        E=eye(4)-C**3/4
    else:
        C=Matrix([[0,1],[1,0]])
        E=(eye(2)-C)/2
    assert A.subs(e,0)==(3-i)*kron(C,eye(n))
    assert B.subs(u,0)==kron(eye(f),classical(D))
    wanted=kron(eye(f)-E,D.subs(q,u))+kron(E,D.subs(q,-u))
    assert B.subs(e,0)==wanted
    F=A.diff(e).subs(e,0)
    E0=kron(E,eye(n))
    Q=eye(24)-E0
    V=kron(C,eye(n))
    if i==0:
        Z=E0*F*E0+(Q*F*Q+(V*F*V**2+V**2*F*V)/4)/3
    else:
        Z=E0*F*E0+Q*F*Q
    assert Z.applyfunc(s.expand)==c*wanted
    print('Base index',c,', rank',n,'verified.')


# Taylor coordinates at the two ends
r,w,l=s.symbols('r w l')
L=sorted([f for f,m in s.factor_list(poly())[1] for _ in range(m)],key=lambda f:s.degree(f,t))
assert [s.degree(f,t) for f in L]==[8,16]
def endpoint(F,p):
    if p==1:
        A=F.subs({t:l+r*t,z:r**5*w**8,y:1})
        A=s.rem(A,l**3-108,l)
    elif p==0:
        A=F.subs({t:r*t,z:r**5*w**8,y:1})
    else:
        A=F.subs({t:2*w**4*(p//2)+r*t,z:w**8,y:r**4})
    B=s.Poly(A,r)
    o=min(j[0] for j,c in B.terms())
    return s.expand(B.as_expr()/r**o),o,s.factor(B.nth(o),extension=s.I)


# Euler pairings and initial triangularization
# S1, S2 weights doubled
sp1=[(-1,b,c) for b,c in product([-1,1],repeat=2)]
sp2=[(-1,-1,c) for c in [-1,1]]
none=[(0,0,0)]
h=[(2,0,0)]
H=[(2,2,0)]
U=h+[(0,2,0)]
def times(U,V):
    return [tuple(a+b for a,b in zip(u,v)) for u in U for v in V]
def twist(U,x,y):
    return times(U,[(2*x+2*y,2*y,0)])
@cache
def euler(x,y,z):
    a,b,c=x+5,y+3,z+1
    den=5*3*(25-9)*(25-1)*(9-1)
    return F(a*b*c*(a*a-b*b)*(a*a-c*c)*(b*b-c*c),den)
def pair(U,V):
    return sum(euler(*[x-y for x,y in zip(v,u)]) for u in U for v in V)
def gram(A,B):
    return Matrix([[pair(u,v) for v in B] for u in A])
def bases():
    P=[]
    for j in [0,None,1,-1]:
        for i in ([0,1,-1,None,2,-2] if j is not None else [1,0,None,2,-1,3]):
            v=sp1 if i is None else twist(none,i,0)
            P.append(times(v,sp2) if j is None else twist(v,-j,j))
    S=[twist(v,0,j) for j in range(4) for v in [none,U,twist(sp2,0,1)]]
    T=S+[twist(v,1,0) for v in S]
    A=gram(T,P)
    C=gram(T,T).inv()*A
    GG=gram(T,T)
    for i in range(24):
        for j in range(i):
            c=(C[:,i].T*GG*C[:,j])[0]
            C[:,i]-=c*C[:,j]
    assert all(x.is_Integer for x in C) and abs(C.det())==1
    return C,GG


# Gaussian integer disc tests and braid of centres

def add(A,B):return (A[0]+B[0],A[1]+B[1])
def mul(A,B):return (A[0]*B[0]-A[1]*B[1],A[0]*B[1]+A[1]*B[0])
def scale(A,t):return (A[0]*t,A[1]*t)
def norm(A):return isqrt(A[0]**2+A[1]**2)
def dist(A,B):return (A[0]-B[0])**2+(A[1]-B[1])**2
def cpow(A,n):
    V=[(1,0)]
    for _ in range(n):V.append(mul(V[-1],A))
    return V
def height(A):return 10*A[0]-A[1]
def imag(A):return A[0]+10*A[1]
den=2**38
omega=cpow((32,1),8)[-1]
omega0=complex(*omega)/2**40
@cache
def raw(side,index):
    F=s.Poly(L[index],t,z,y)
    assert all(k<=8 and a.is_Integer for (j,k,h),a in F.terms())
    f=[(j,k if side==0 else h,scale(cpow(omega,k)[-1],int(a)<<(40*(8-k)))) for (j,k,h),a in F.terms()]
    return f
def shift_s(side,index,N,dn):
    f=raw(side,index)
    d=max(p for a,p,u in f)
    n=max(a for a,p,u in f)
    M=[[(0,0)]*(n+1) for i in range(d+1)]
    for a,p,u in f:
        v=scale(u,dn**(d-p)*den**(n-a))
        for k in range(p+1):
            M[k][a]=add(M[k][a],scale(v,comb(p,k)*N**(p-k)))
    return M
def shift_t(M,A):
    # return |Taylor coefficients| upper rounded and derivative lower
    P=[]
    for r in M:
        b=r.copy()
        for k in range(len(b)-1):
            for j in range(len(b)-2,k-1,-1):
                b[j]=add(b[j],mul(A,b[j+1]))
        P.append([norm(v)+1 for v in b])
    return [sum(t) for t in zip(*P)],P[0][1]-1
def checkdisk(P,D,r):
    return sum(a*r**j for j,a in enumerate(P)) < 2*D*r
def disk(M,A):
    P,D=shift_t(M,A)
    if D==0:return None
    r=2+(2*P[0]//D)
    if checkdisk(P,D,r):return r
    return None
M,idx,lev,R=div()
@cache
def level(side):
    def H(a):
        while True:
            for j in (1-side,2):
                if ell(a*simple[j])<ell(a):
                    a=a*simple[j];break
            else:return ell(a)
    return np.array([H(a) for a in R])
def approx(side,s0):
    u=s0**(1/(5-side))
    V=level(side)
    a=omega0*(s0 if side==0 else 1)
    b=s0 if side==1 else 1
    mat=fun(a,b)*u**(V[:,None]-V[None,:])
    E=np.linalg.eigvals(mat)
    return sorted([(round(e.real*den),round(e.imag*den)) for e in E],key=height,reverse=True)
fun=s.lambdify((z,y),2*M[0]+3*M[1],'numpy')
def segment(side,n,d):
    # p=(2n+1+x)/2d, x in [-1,1]
    V=approx(side,(n+.5)/d)
    F=[shift_s(side,i,2*n+1,2*d) for i in range(2)]
    count=[0,0]
    W=[]
    for A in V:
        hits=[]
        for i in (0,1):
            r=disk(F[i],A)
            if r is not None:
                hits.append((r,i))
        if not hits:return None
        r,i=min(hits);count[i]+=1;W.append((*A,r))
    if count!=[8,16]:return None
    if any(dist(a,b)<=(a[2]+b[2])**2 for i,a in enumerate(W) for b in W[:i]):return None
    if any(height(a)==height(b) for a,b in zip(W,W[1:])):return None
    return W
def safe(X):return all((height(a)-height(b))**2>101*(a[2]+b[2])**2 for a,b in zip(X,X[1:]))
def intervals(side,kmax,j):
    N=2**j
    for k in (range(kmax,0,-1) if side==0 else range(1,kmax+1)):
        for n in (range(N,2*N) if side==0 else range(2*N-1,N-1,-1)):
            yield n,2**(k+j)
def braid(A,B):
    # centers sorted by decreasing projected height
    p=[]
    for a in A:
        cand=[i for i,b in enumerate(B) if dist(a,b)<=(a[2]+b[2])**2]
        if len(cand)!=1:return None
        p.append(cand[0])
    if len(set(p))!=len(p):return None
    moves=[]
    for i,a in enumerate(A):
        for j,b in enumerate(A[:i]):
            if p[j]<p[i]:continue
            u=height(b)-height(a);v=height(B[p[i]])-height(B[p[j]])
            diff=v*(imag(b)-imag(a))+u*(imag(B[p[j]])-imag(B[p[i]]))
            assert diff!=0
            moves.append((F(u,u+v),i,j,1 if diff>0 else -1))
    order=list(range(24));word=[]
    for k,(q,i,j,d) in enumerate(moves):
        assert all(q!=v or len({i,j,a,b})==4 for v,a,b,_ in moves[:k])
    for _,i,j,d in sorted(moves):
        assert order.index(i)==order.index(j)+1
        z=order.index(i)
        order[z-1:z+1]=i,j
        word.append(d*z)
    assert [p[i] for i in order]==list(range(24))
    return word
def resolve(j=2):
    leaves=[(side,n,d) for side,kmax in [(0,60),(1,48)] for n,d in intervals(side,kmax,j)]
    by={}
    for _ in range(22):
        print('leaves',len(leaves),flush=True)
        prev=None
        failing=set()
        traces=[]
        for k,p in enumerate(leaves):
            if p not in by:by[p]=segment(*p)
            X=by[p]
            if X is None:failing.add(k)
            elif (k==0 or k==len(leaves)-1) and not safe(X):failing.add(k)
            elif prev:
                b=braid(prev,X)
                if b is None:failing.update([k-1,k])
                else:traces+=b
            prev=X
        if not failing:
            return traces,leaves,by

        leaves=[node for k,(side,n,d) in enumerate(leaves) for node in ([(side,2*n+q,2*d) for q in (side,1-side)] if k in failing else [(side,n,d)])]
    assert False


# Omitted tails, including the first-order limits
def asympt(side):
    # Disks in shifted eigenvalues V=(t-lambda)/u. Evaluate via integer Gaussian pairs.
    D=4096
    # q1=w^8*s^5 and q2=1 or q1=w^8, q2=s^4
    centers=[]
    for i,F0 in enumerate(L):
        P,o,lead=endpoint(F0,side)
        pol=s.Poly(P,r,l,t,w)
        tables={}
        for (j,m,k,n),a in pol.terms():
            assert m<=2 and n<=64 and j<=48 and k<=16 and a.is_Integer
            v=scale(cpow((32,1),n)[-1],int(a)*32**(64-n)*D**(48-j)*den**(16-k))
            t0=tables.setdefault((j,m),[(0,0)]*17)
            t0[k]=add(t0[k],v)
        L0=[m for j,m in tables if j==0]
        assert len(L0)==1
        d=L0[0]
        matrix=[tables[(0,d)]]+[list(map(lambda v:scale(v,5**m),val)) for (j,m),val in tables.items() if j]
        # Gaussian generator estimates only
        lead0=s.Poly(lead.subs({l:1,w:1+s.I/32}),t)
        raw=np.roots([complex(x) for x in lead0.all_coeffs()])
        assert len(raw)==o
        for c in raw:
            a=round(c.real*den),round(c.imag*den)
            P0,T=shift_t(matrix,a)
            radius=den//25
            if not checkdisk(P0,T,radius):
                print("bad",i,side,c,sum(a*radius**j for j,a in enumerate(P0))/(2*T*radius))
                return False
            centers.append((*a,radius))
    centers.sort(key=height,reverse=True)
    assert safe(centers) and all(norm(v)+1+v[2]<12*den for v in centers)
    assert len(centers)==(6 if side in (0,1) else 12)
    print("Verified tail",side,len(centers),"roots per cluster")
    return True


# Direct verification of actual crossings
def overlap(A):
    return [(j,i) for i,a in enumerate(A) for j,b in enumerate(A[:i])
            if (height(a)-height(b))**2<=101*(a[2]+b[2])**2]
def tauderivative(M,A):
    # P(x,v) centred on A. The root satisfies v'=-P_x/P_v.
    # Use Euclidean disc errors on both derivatives around the origin.
    Z=[]
    for row in M:
        b=row.copy()
        for k in range(len(b)-1):
            for j in range(len(b)-2,k-1,-1):
                b[j]=add(b[j],mul(A,b[j+1]))
        Z.append(b)
    a=Z[1][0]
    b=Z[0][1]
    R=A[2]
    u=v=0
    for j,row in enumerate(Z):
        for k,c in enumerate(row):
            if j and (j,k)!=(1,0):
                u+=j*(norm(c)+1)*R**k
            if k and (j,k)!=(0,1):
                v+=k*(norm(c)+1)*R**(k-1)
    if norm(b)<=v:return None
    val=F(-height(mul(a,(b[0],-b[1]))),b[0]**2+b[1]**2)
    err=11*F(u*norm(b)+(norm(a)+1)*v,norm(b)*(norm(b)-v))
    return val-err,val+err
def onedisc(polys,a,parent,i):
    for M in polys:
        r=disk(M,a)
        if r is None:continue
        if [j for j,b in enumerate(parent) if dist(a,b)<=(r+b[2])**2]==[i]:
            return (*a,r),M
    raise ArithmeticError("No unique child disc")
def certify_actual(leaves,by):
    def recurse(side,n,d,root,active,depth):
        nonlocal count
        assert depth<32
        count+=1
        selected=sorted({i for pair in active for i in pair})
        P=[shift_s(side,k,2*n+1,2*d) for k in range(2)]
        X=approx(side,(n+.5)/d)
        discs=list(root)
        matrices={}
        for i in selected:
            a=min(X,key=lambda a:dist(a,root[i]))
            discs[i],matrices[i]=onedisc(P,a,root,i)
        active=[(i,j) for i,j in active if overlap([discs[i],discs[j]])]
        if not active:return []
        if len(active)==1:
            i,j=active[0]
            a,b=discs[i],discs[j]
            d1=tauderivative(matrices[i],a)
            d2=tauderivative(matrices[j],b)
            if (d1 and d2 and (d1[0]>d2[1] or d2[0]>d1[1])
                and (imag(a)-imag(b))**2>101*(a[2]+b[2])**2):
                diff=[]
                for off in (side,1-side):
                    # Check the actual endpoint by a point interval.
                    T=approx(side,(n+off)/d)
                    V=[shift_s(side,k,n+off,d)[:1] for k in range(2)]
                    local=[onedisc(V,min(T,key=lambda a:dist(a,root[k])),root,k)[0] for k in (i,j)]
                    assert not overlap(local)
                    diff.append(height(local[0])-height(local[1]))
                if diff[0]*diff[1]>0:return []
                # Position among all roots. All other projected orderings
                # separate on this leaf, either here or on an ancestor.
                X0=approx(side,(n+side)/d)
                top=i if diff[0]>0 else j
                sc=min(X0,key=lambda x:dist(x,root[top]))
                p=X0.index(sc)+1
                V0=[shift_s(side,k,n+side,d)[:1] for k in range(2)]
                Y0=[onedisc(V0,min(X0,key=lambda a:dist(a,b)),root,k)[0] for k,b in enumerate(root)]
                assert not overlap(Y0)
                assert 1+sum(height(b)>height(Y0[top]) for b in Y0)==p
                return [p if diff[0]*(imag(a)-imag(b))>0 else -p]
        out=[]
        for k in (side,1-side):
            out+=recurse(side,2*n+k,2*d,root,active,depth+1)
        return out
    count=0
    word=[]
    for k,node in enumerate(leaves):
        P=by[node]
        ov=overlap(P)
        if ov:word+=recurse(*node,P,ov,0)
        if k%100==0:print("subdivision",k,count,len(word),flush=True)
    print("Transversality verified with",count,"local nodes")
    return word


# Endpoint and collection tests

def verify():
    if not __debug__:raise RuntimeError("Run with assertions enabled.")
    assert s.expand(poly((0,))-t*(t**5-12500*z))==0
    assert s.expand(poly((1,))-(t**4+1024*y)*(t**8-11264*t**4*y-1048576*y**2))==0
    scaling(0)
    scaling(1)
    for side in (0,1,2,-2):
        assert asympt(side)
    word,leaves,by=resolve()
    assert certify_actual(leaves,by)==word
    C,G=bases()
    C0=C.copy()
    assert G.is_upper and G.diagonal()==s.ones(1,24)
    assert (C.T*G*C).is_upper and (C.T*G*C).diagonal()==s.ones(1,24)
    nz=0
    for j in word:
        i=abs(j)-1
        a,b=C[:,i],C[:,i+1]
        c=(a.T*G*b)[0]
        if c:nz+=1
        if j>0:
            C[:,i]=b;C[:,i+1]=a-c*b
        else:
            C[:,i]=b-c*a;C[:,i+1]=a
    assert len(word)==116 and nz==35
    print("braid",word,'nonzero',nz)
    assert C[12:,:12]==C[:12,12:]==s.zeros(12)
    print("both endpoint blocks, 12 pullbacks and 12 twisted pullbacks")
    fam=[none,U,twist(sp2,0,1)]
    T=[twist(v,0,j) for j in range(4) for v in fam]
    order=[(0,0),(0,2),(-1,2),(0,1),(-1,1),(1,0),(-1,0),(1,1),(-2,1),(1,2),(-2,2),(2,0)]
    R=[twist(fam[v],0,k) for k,v in order]
    M=gram(T,T).inv()*gram(T,R)
    D=C[:12,:12].inv()*M
    assert all(v.is_Integer for v in D)
    assert D.is_upper and all(abs(x)==1 for x in D.diagonal())
    print("Kuznetsov sorted collection verified.")
    def data(V):
        assert all(x.is_Integer for x in V)
        return [[int(x) for x in y] for y in V.tolist()]
    restriction(C,G,word,C0,M)
    if '--export' in sys.argv:
      with open('og2-input.json','w') as f:
        dump({'gram':data(C0.T*G*C0),'word':word,'sublattices':{'OG(2,7)':data(C0.inv()[:,:12])}},f)
    if '--save' in sys.argv:
        with open('disks.json','w') as f:
            dump([(p,by[p]) for p in leaves],f)

def inverse_step(V,G,j):
    i=abs(j)-1
    a,b=V[:,i],V[:,i+1]
    c=(a.T*G*b)[0]
    V[:,i],V[:,i+1]=(b-c*a,a) if j>0 else (b,a-c*b)

def restriction(C,G,word,C0,M):
    """Start at the known endpoint, undo the proposed restricted moves.
    Strictly increasing last nonzero rows prove exact equality of induced flags.
    """
    moves={6:[7],10:[6,6],16:[-5],18:[8],34:[7],36:[-9],57:[-8],88:[-7]}
    V=C[:,:12].copy()
    for k in range(len(word),-1,-1):
        assert V[12:,:]==s.zeros(12)
        J=V.T*G*V
        assert J.is_upper and J.diagonal()==s.ones(1,12)
        Ci=C.inv()
        E=Ci*C0[:,:6]
        p=[max(i+1 for i,x in enumerate(E[:,j]) if x) for j in range(6)]
        assert all(a<b for a,b in zip(p,p[1:]))
        if k==len(word):assert p==[1,13,14,15,18,19]
        D=Ci*V
        piv=[max(i+1 for i,x in enumerate(D[:,j]) if x) for j in range(12)]
        assert all(a<b for a,b in zip(piv,piv[1:]))
        if k==0:break
        inverse_step(C,G,word[k-1])
        for m in reversed(moves.get(k,[])):
            inverse_step(V,G,m)
    assert all(C[:,j] in (C0[:,j],-C0[:,j]) for j in range(24))
    assert piv==[1,7,8,13,14,15,16,19,20,21,22,23]
    print("Q5 restriction constant, OG(2,7) moves",moves)
    # Independent categorical starting order on Y.
    H=M.T*G[:12,:12]*M
    assert H[8,10]==0
    assert H.extract([8,6,4],[8,6,4])==Matrix([[1,7,48],[0,1,7],[0,0,1]])
    Z=M.copy()
    Z[:,4]=M[:,4]-7*M[:,6]+M[:,8]
    Z[:,8]=M[:,8]-7*M[:,6]
    D=V[:12,:].inv()*Z[:,[0,1,2,3,5,4,9,8,7,6,10,11]]
    assert all(x.is_Integer for x in D)
    assert D.is_upper and all(abs(x)==1 for x in D.diagonal())
    print("Independent starting collection verified.")

if __name__=='__main__':
    verify()
