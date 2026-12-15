"""Fast sweep using the zero-winding fixed lattice once and changing row bases."""
from check_windings import fixed_basis, gram, order
from sympy import binomial, Matrix
from sympy.matrices.normalforms import hermite_normal_form
from functools import cache
import sys

@cache
def basis(n):
    _,B=fixed_basis(n,0)
    N=2*n
    E=Matrix([[binomial(i,k) for i in order(N)]for k in range(N)])
    return B,E.inv()

def shifted(n,m):
    B,Ei=basis(n)
    N=2*n
    T=Ei*Matrix([[binomial(i-m,k)for i in order(N)]for k in range(N)])
    assert all(x.is_Integer for x in T)
    K=Matrix.vstack(*[T*B[i:i+N,:]for i in range(0,B.rows,N)])
    assert all(v.is_Integer for v in K)
    K=hermite_normal_form(Matrix(K.tolist()).applyfunc(int))
    p=[max(j for j,x in enumerate(K[:,i],1) if x) for i in range(K.cols)]
    assert p==sorted(set(p)) and len(p)==B.cols
    C=K.T*gram(n)*K
    for rank,length in enumerate(p,1):
        d=C[0,0]
        if d!=1:return length,rank,int(d)
        C=C[1:,1:]-C[1:,:1]*C[:1,1:]

def run(n):
    accepted=[]
    for m in range(-n-2,n+3):
        v=shifted(n,m)
        print(f"C{n}  m={m:3}  {v or 'pass'}",flush=True)
        if v is None:accepted.append(m)
    assert accepted==list(range(-(n//2)-1,(n+1)//2+1))
    print(f"C{n}  all tests agree, accepted {accepted}",flush=True)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    for n in list(map(int,sys.argv[1:])) or range(2,8):run(n)
