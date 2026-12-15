"""Algebra checks for Two rows and a primitive sign. Requires SymPy.

These checks do not evaluate quantum Stokes entries or prove transitivity.
"""
from sympy import Matrix, eye, zeros, symbols, I, Rational, expand
J = Matrix([[0,1],[-1,0]])
def gram(F):
    P = F.T*J*F
    return eye(F.cols)+Matrix(F.cols,F.cols,lambda i,j:P[i,j] if i<j else 0)
def transvection(v):
    return eye(2) + v*v.T*J
def reverse(F):
    M=eye(2)
    for j in range(F.cols):
        M=transvection(F[:,j])*M
    return M
z=symbols('z')
F=Matrix.hstack(*([eye(2)]*6))
G=gram(F)
assert expand((G+G.T).charpoly(z).as_expr()-
              (z**2-4*z+2)**2*(z**4-8*z**3+8*z**2+32*z-32)**2)==0
s=symbols('s')
v,w=eye(2)[:,0],eye(2)[:,1]
for q in [s,-s,s]:
    v,w=w,v-q*w
assert v==Matrix([s,1-s*s])
for m in [7,9,11,13,15]:
    n=m+2
    # coordinates (e_1,...,e_m,a_0,delta)
    G=eye(n)
    G[:m,m]=Matrix.ones(m,1)
    G[m+1,m+1]=0
    G[m,m+1],G[m+1,m]=1,-1
    f=Matrix([[1]*m+[0,-2],[0]*m+[1,0]])
    assert G-G.T==f.T*J*f
    c=eye(n)[:m,:]
    c[:,m]=Matrix.ones(m,1)/2
    u=f[1,:]
    assert (G+G.T)/2==c.T*c-Rational(m-4,4)*u.T*u
    delta=eye(n)[:,-1]
    A=lambda t:eye(n)+t*delta*u
    inv=eye(n)
    inv[:m,:]-=2*c
    inv[-1,:]-=Matrix.ones(1,m)*c
    assert inv**2==eye(n) and f*inv==f and c*inv==-c
    assert inv.T*G*inv==G
    assert all(x.is_integer for x in A(-Rational(1,2))*inv)
    assert inv[-1,m].is_integer is False
    assert A(I).T*G*A(I)==G and (G*A(I))[m,m]==1+I
    assert (G.inv().T*G)**2==A(4-m)
    # Standard semiorthonormal basis ends in a_0 and a_0+delta.
    B=eye(n)
    B[m,m+1]=1
    F=f*B
    assert gram(F)==B.T*G*B
    prod=reverse(F)
    assert prod== -Matrix([[1,m-4],[0,1]])
    # Transport the unit pair through sign changes and explicit mutations.
    for k in list(range(m-1))+[m,m-1,m]:
        P=F.T*J*F
        S=gram(F)
        T=S.inv().T*S
        assert S*(eye(n)-T**2)/(m-4)==F[1,:].T*F[1,:]
        pairs=[(i,j) for i in range(n) for j in range(i+1,n) if abs(P[i,j])==1]
        assert pairs
        a,b=pairs[0]
        assert P==(P[a,:].T*P[b,:]-P[b,:].T*P[a,:])/P[a,b]
        v,w=F[:,k],F[:,k+1]
        F[:,k]=w
        F[:,k+1]=transvection(w)*v
        assert reverse(F)==prod
    print("Passed for d =",m-3,"with",2*(n-2),"nonpivot row entries.")
print("Alternating block, triple mutation, shear, sign, product and two-row identities passed.")
