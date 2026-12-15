"""Compute SVK K-classes in every type as characters mod augmentation ideal of R(G), with their Euler matrix. 
Requires Sympy. Uses the negative Borel and coefficients in the fundamental weights.
"""
from collections import Counter,deque
from functools import cache
from math import prod
from itertools import product
import sympy as S

def cartan(name):
    # A_ij=<coroot_i,root_j>, exceptional label E with branch at atom 4
    t,n=name[0],int(name[1:])
    C=S.eye(n)*2
    for i in range(n-1): C[i+1,i]=C[i,i+1]=-1
    if t=='C': C[n-2,n-1]=-2
    if t=='B': C[n-1,n-2]=-2
    if t=='D': C[n-1,n-2]=C[n-2,n-1]=0;C[n-1,n-3]=C[n-3,n-1]=-1
    if t=='F': C[2,1]=-2
    if t=='G': C[0,1]=-3
    if t=='E': C[0,1]=C[1,0]=C[1,2]=C[2,1]=0; C[0,2]=C[2,0]=C[1,3]=C[3,1]=-1
    return C

def opposite(z): return tuple(-a for a in z)
def minus(y,x):return tuple(b-a for b,a in zip(y,x))

class SVK:
 def __init__(self,name):
    self.name=name
    C=self.C=cartan(name)
    n=self.n=C.rows
    s=self.s=[S.ImmutableMatrix(S.eye(n)-C[:,i]*S.eye(n)[i,:]) for i in range(n)]
    self.alpha=[tuple(map(int,C[:,i])) for i in range(n)]
    wl={S.ImmutableMatrix(S.eye(n)):()}
    q=deque(wl)
    while q:
        a=q.popleft()
        for i,z in enumerate(s):
            b=a*z
            if b not in wl:
                wl[b]=wl[a]+(i,)
                q.append(b)
    self.wl=wl
    self.W=list(wl)
    self.N=len(wl)
    self.L=wl[self.W[-1]]
    self.dl=[tuple(int(len(wl[z*w])<len(wl[w])) for z in s) for w in wl]
    self.dr=[tuple(int(len(wl[w*z])<len(wl[w])) for z in s) for w in wl]
    self.ev=[self.apply(wl[w][::-1],a) for w,a in zip(wl,self.dl)]
    # Positive coroots as a list of columns in simple coroot coordinates.
    roots=set()
    for w in wl:
        for row in w.tolist():
            if all(x>=0 for x in row):roots.add(tuple(map(int,row)))
    assert len(roots)==len(self.L)
    self.roots=sorted(roots)
    self.den=prod(sum(r) for r in roots)
 def apply(self,word,mu):
    x=mu
    for i in reversed(word):x=tuple(a-x[i]*b for a,b in zip(x,self.alpha[i]))
    return x
 def D(self,i,A,atom=False):
    out=Counter()
    for lam,c in A.items():
        n=lam[i]
        for j in range(n+1) if n>=0 else range(n+1,0):
            nu=tuple(a-j*b for a,b in zip(lam,self.alpha[i]))
            out[nu]+=c if n>=0 else -c
    if atom:out.subtract(A)
    return +out if not any(x<0 for x in out.values()) else Counter({k:v for k,v in out.items() if v})
 def T(self,j):
    a=opposite(self.apply(self.L,self.dl[j]))
    A=Counter({a:1})
    w=self.W[j]
    for i in reversed(self.wl[w.inv()*self.W[-1]]): A=self.D(i,A)
    return {opposite(k):v for k,v in A.items()}
 def Q(self,j):
    A=Counter({self.dl[j]:1})
    for i in self.wl[self.W[j]]: A=self.D(i,A,True)
    return A
 @cache
 def index(self,z):
    v=prod(sum((1+y)*x for x,y in zip(r,z)) for r in self.roots)
    assert not v%self.den
    return v//self.den
 def chi(self,A,B): return sum(a*b*self.index(minus(y,x)) for x,a in A.items() for y,b in B.items())
 def gram(self,A,B=None):
    if B is None:B=A
    return S.Matrix([[self.chi(a,b) for b in B] for a in A])
 def classes(self):
    T=[self.T(j) for j in range(self.N)]
    H=self.gram(T)
    X=S.eye(self.N)
    for j in range(self.N):
        for i in range(j):
            X[:,j]=X[:,j]-X[:,i]*(X[:,i].T*H*X[:,j])[0]
    G=X.T*H*X
    assert G.is_lower and all(x==1 for x in G.diagonal())
    self.t,self.g,self.x=T,G,X
    self.CX=lambda A:self.g.inv()*self.x.T*self.gram(T,A)
    return G
 def selected(self,I): return [i for i,d in enumerate(self.dr) if not any(d[j] for j in I)]
 def check(self):
    G=self.classes()
    N=self.N
    Q=[self.Q(j) for j in range(N)]
    A=self.CX(Q)
    assert A.is_lower and all(x==1 for x in A.diagonal()),A
    L=[{v:1} for v in self.ev]
    F=self.CX(L)
    print(self.name,N,'SVK coordinates of Steinberg lines, non-diagonal upper/lower',sum(bool(F[i,j]) for j in range(N) for i in range(j)),sum(bool(F[j,i]) for j in range(N) for i in range(j)))
    # descent for every parabolic
    for i in range(self.n):
        D=[self.D(i,t) for t in self.t]
        M=self.CX(D)*self.x
        I=self.selected([i])
        assert M[:,I]==S.eye(N)[:,I]
        J=list(set(range(N))-set(I))
        assert M[J,:]==S.zeros(len(J),N)
    return G
if __name__=="__main__":
    import sys
    for n in (sys.argv[1:] or ['A2','C2','G2','A3','C3','B3']):
        svk=SVK(n)
        g=svk.check()
        if len(svk.W)<20:print(g)
