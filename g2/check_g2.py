"""Exact verification for the G2/P_long braid. Python 3 + Sympy.
All disk centers are rationals. No root in the complex plane is
approximated in the verification, and no floating point input is used.
Run with ordinary assertions enabled.
"""
from collections import deque
from functools import cache
from math import comb
import sympy as S

t,x,y,w = S.symbols("t x y w")
def chevall():
    # Simple roots as columns. The first simple root is short.
    I=S.eye(2)
    A=S.Matrix([[2,-3],[-1,2]])
    simples=[I-I[:,i]*A[i,:] for i in range(2)]
    group={tuple(I):(I,0)}
    queue=deque(group)
    while queue:
        a,l=group[queue.popleft()]
        for b in simples:
            c=a*b
            if tuple(c) not in group:
                group[tuple(c)]=(c,l+1)
                queue.append(tuple(c))
    roots={}
    for a,l in group.values():
        for i,b in enumerate(simples):
            u,v=a[:,i]
            if u>=0 and v>=0:
                roots[u,v]=(a*b*a.inv(),u/(1+2*i),3*v/(1+2*i))
    assert len(group)==12 and len(roots)==6
    M=S.zeros(12)
    for j,(a,l) in enumerate(group.values()):
        for b,m,n in roots.values():
            c=tuple(a*b)
            i=list(group).index(c)
            L=group[c][1]
            if L==l+1:
                M[i,j]+=m+n
            if L==l+1-2*(m+n):
                M[i,j]+=(m+n)*t**m
    # Quotient by the short reflection. Rows in order of length.
    def lev(m):
        return min(group[tuple(m)][1],group[tuple(m*simples[0])][1])
    U=S.zeros(6)
    for a,l in group.values():
        if lev(a)!=l:
            continue
        for b,m,n in roots.values():
            L=lev(a*b)
            if L==l+1 or L==l+1-3*n:
                U[L,l]+=n
    assert U.charpoly(x).as_expr()==x**6-18*x**3-27
    F=M.charpoly(x).as_expr()
    P=S.Poly(S.expand(F.subs(x,S.sqrt(y))),y)
    assert P.as_expr().subs(y,x**2)==F
    assert all(S.degree(co,t)<=j for j,co in enumerate(P.all_coeffs()))
    return F,P

F,P = chevall()
q=t**3+57*t**2-289*t-1
r=531441*t**4+5117580*t**3+32101758*t**2-1145262500*t+9765625
def endpoint_and_discriminant():
    a=S.Poly(S.expand(F.subs({t:w**5,x:1+w*y})),w)
    b=S.Poly(S.expand((F/t**6).subs({x:(1+w**2*y)/w**3,t:w**-6})),w)
    assert min(k[0] for k in a.monoms())==6
    assert min(k[0] for k in b.monoms())==12
    assert a.nth(6)==64*y**6-25000*y
    assert b.nth(12)==64*y**6-3888*y**3-19683
    assert S.expand(P.nth(0)-q**2)==0
    assert S.expand(S.discriminant(P.as_expr(),y)-
          4096*t**6*(19683*t**2+16524*t+3125)**3*r**2)==0
    assert S.gcd(q,r)==1 and S.Poly(r,t).is_irreducible
    # Penultimate subresultant modulo r determines the unique double root.
    b=S.subresultants(P.as_expr(),P.as_expr().diff(y),y)[-2]
    u,v=S.Poly(b,y).all_coeffs()
    assert S.gcd(u,r)==1
    m=S.rem(v*S.invert(u,r,t),r,t)
    assert all(a>0 for a in S.Poly(m,t).all_coeffs())
    assert len(S.Poly(q,t).intervals(inf=0))==1
    print("Chevalley matrix, endpoint polynomials and discriminants verified.")

def complementary_norm(p):
    # Given y^6+a*y^5+...+f form the determinant over unordered pairs.
    a,b,c,d,e,f=p.all_coeffs()[1:]
    M=S.zeros(6)
    for i in range(5):
        M[i+1,i]=1
    M[:,5]=-S.Matrix([f,e,d,c,b,a])
    J=[(i,j) for i in range(6) for j in range(i+1,6)]
    def wedge(prod):
        def term(i,j,m,n):
            if prod:
                return M[i,m]*M[j,n]
            return (M[i,m] if j==n else 0)+(M[j,n] if i==m else 0)
        return S.Matrix([[term(i,j,m,n)-term(j,i,m,n)
                          for m,n in J] for i,j in J])
    U=wedge(False)
    V=wedge(True)
    I=S.eye(15)
    A=a*I+U
    B=b*I+A*U-V
    C=c*I+B*U-A*V
    D=d*I+C*U-B*V
    L=A**2-4*B
    return (L*L-64*D).det(method='domain-ge')

def resultant():
    # Degree <=60 from the elementary symmetric degree in the six y's.
    vals=[complementary_norm(S.Poly(P.as_expr().subs(t,n),y))
          for n in range(61)]
    first=[]
    while vals:
        first.append(vals[0])
        vals=[b-a for a,b in zip(vals,vals[1:])]
    p=0
    for i in range(60,-1,-1):
        p=S.expand(p*(t-i)+first[i]/S.factorial(i))
    Q,rem=S.div(p,-2**24*t**9,t)
    assert not rem
    p=S.Poly(Q,t,domain=S.ZZ)
    assert p.degree()==36 and p.primitive()[0]==1
    assert S.gcd(p.as_expr(),r*q)==1
    return p

def positive_intervals(p,ns):
    boxes=p.intervals(eps=S.Rational(1,10**16),inf=0)
    assert len(boxes)==len(ns)
    for ((a,b),k),n in zip(boxes,ns):
        assert k==1 and a>0 and n<10**5*a<=10**5*b<n+1
        yield a,b

def disk(a,b,p,q):
    # Show F(t,x) has one root in the radius-1/1000 disk centered
    # at (p+i*q)/1000 for every t in [a,b], by a Rouche inequality.
    u=(a+b)/2; v=(b-a)/2
    z=(p+q*S.I)/1000
    radius=S.Rational(1,1000)
    Ftx=S.Poly(F,t,x)
    coeff={}
    for (m,n),c in Ftx.terms():
        for j in range(m+1):
            for k in range(n+1):
                term=c*comb(m,j)*comb(n,k)*u**(m-j)*z**(n-k)
                coeff[j,k]=coeff.get((j,k),0)+term
    def norm(cf,lower):
        m,n=(abs(h) for h in S.expand(cf).as_real_imag())
        return max(m,n) if lower else m+n
    lhs=radius*norm(coeff.pop((0,1)),True)
    rhs=sum(v**j*radius**k*norm(cf,False) for (j,k),cf in coeff.items())
    assert lhs>rhs and min(p,q)>1

def height_test():
    R=resultant()
    centers=[((398,415),(1204,739)),((785,1099),(1373,2255)),
             ((1310,1332),(1310,2842)),((4239,2138),(23,4894)),
             ((12772,3240),(6389,7629))]
    intervals=list(positive_intervals(R,[63,15466,50222,941270,11952178]))
    for (a,b),(lo,hi) in zip(intervals,centers):
        assert hi[1]-lo[1]>2
        disk(a,b,*lo); disk(a,b,*hi)
    coll=list(positive_intervals(S.Poly(r,t),[852,920722]))
    for (a,b),c in zip(coll,[(1303,1254),(4200,2130)]):
        disk(a,b,*c)
    print("Degree-36 factor, 5 positive roots and 12 exact Rouche bounds verified.")

def euler(a,b):
    return S.Rational((a+1)*(b+1)*(a+3*b+4)*(2*a+3*b+5)*
                       (a+b+2)*(a+2*b+3),120)
test=[(i,j) for j in range(2) for i in range(6)]
G=S.Matrix([[euler(i-a,j-b) for i,j in test] for a,b in test])
Gi=G.inv()
@cache
def line(i,j):
    return Gi*S.Matrix([euler(i-a,j-b) for a,b in test])
def spin(b):
    D=S.Matrix.hstack(*(line(i+1,j) for i,j in test))
    return (S.eye(12)+D).inv()*(8*line(0,b))
def pair(a,b):
    return (a.T*G*b)[0]
def gram(B):
    T=S.Matrix.hstack(*B)
    return T.T*G*T
def mut():
    B=[]
    for j,seq in enumerate([[0,1,-1,None,2,-2],[-1,-2,None,0,-3,1]]):
        for i in seq:
            v=line(i,j) if i is not None else spin(j)
            for w in B:
                v=v-w*pair(v,w)
            assert pair(v,v)==1
            B.append(v)
    assert gram(B).is_upper
    labels="A b B C d D -D -d -C -B -b -A".split()
    height={}
    for a,j in zip("AbBCdD",[0,-2,2,0,-1,1]):
        height[a]=j
        height['-'+a]=-j
    # Each row gives the abscissas of A, B, C, D.
    records=[]
    for coords in [(7,5,3,-1),(7,5,1,-3),(7,3,1,-5),
                   (7,3,-1,-5),(7,1,-3,-5),(7,-1,-3,-5)]:
        def key(z):
            sign=-1 if z.startswith('-') else 1
            return (-sign*coords["ABCD".index(z[-1].upper())],height[z])
        for k,name in enumerate(sorted(labels,key=key)):
            j=labels.index(name)
            while j>k:
                a,b=labels[j-1:j+1]
                u,v=B[j-1:j+1]
                c=pair(u,v)
                if height[a]==height[b]:
                    assert c==0
                right=height[a]>height[b]
                records.append((j if right else -j,c))
                B[j-1:j+1]=[v,u-c*v] if right else [v-c*u,u]
                labels[j-1:j+1]=[b,a]
                j-=1
    assert labels=="A -D -d -C -B -b b B C d D -A".split()
    assert len(records)==25 and sum(c!=0 for j,c in records)==10
    assert gram(B).is_upper
    print("Signed braid / Euler entry:",records)
    T=S.Matrix.hstack(*(v for k in [-1,0,1] for v in
                   [line(0,k),line(1,k)+line(-1,k+1)]))
    M=S.Matrix([[0,0,0,0,0,-1],[0,0,-1,0,0,7],[1,0,7,0,0,-35],
                [0,1,-8,0,0,22],[0,0,0,7,1,-35],[0,0,0,-1,0,7]])
    assert T*M==S.Matrix.hstack(*B[:6])
    assert gram(B[:6])==S.Matrix([[1,7,-49,34,14,77],[0,1,-8,8,7,64],
                [0,0,1,-8,-22,-259],[0,0,0,1,7,91],
                [0,0,0,0,1,14],[0,0,0,0,0,1]])
    # Left mutate the final pair O(H), U^vee(H) before sorting.
    change=S.eye(6)
    change[:,4]=S.Matrix([0,0,0,0,-7,1])
    change[:,5]=S.Matrix([0,0,0,0,1,0])
    assert pair(T[:,4],T[:,5])==7 and (change.T*T.T*G*T*change).is_upper
    M=change.inv()*M
    for j,k in enumerate([3,4,2,5,6,1]):
        assert abs(M[k-1,j])==1
        assert all(M[k-1,i]==0 for i in range(j))
    print("First six pullbacks verified. After left mutation, prefix permutation 3 4 2 5 6 1.")
    T2=S.Matrix.hstack(*(v for k in [-1,0,1] for v in
                   [line(1,k),line(2,k)+line(0,k+1)]))
    N=S.Matrix([[0,-1,0,0,0,0],[0,0,-1,0,0,0],[1,14,7,0,0,0],
                [0,0,0,1,0,0],[0,0,0,0,-7,1],[0,0,0,0,1,0]])
    assert T2*N==S.Matrix.hstack(*B[6:])
    N=change.inv()*N
    for j,k in enumerate([3,1,2,4,5,6]):
        assert abs(N[k-1,j])==1
        assert all(N[k-1,i]==0 for i in range(j))
    print("Second six twisted pullbacks verified. After left mutation, prefix permutation 3 1 2 4 5 6.")

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    endpoint_and_discriminant()
    height_test()
    mut()
