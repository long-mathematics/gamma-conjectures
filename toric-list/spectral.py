"""A real spectral frame, including other values with multiplicity."""
from flint import acb, arb, arb_mat, fmpz_mat


def cutoff(q):
    p=q.A.charpoly()
    roots=p.complex_roots()
    u=max((z.real for z,m in roots if z.imag==0),key=float)
    i=next(i for i,(z,m) in enumerate(roots) if z.real.overlaps(u))
    assert roots[i][0].imag==0 and roots[i][1]==1
    assert u>0 and all(z.real<u for j,(z,m) in enumerate(roots) if i!=j)
    f=p//p.gcd(p.derivative())
    assert f.degree()==len(roots)
    return [roots[i]]+[r for j,r in enumerate(roots) if i!=j], f


def krylov(q,f,number):
    n=q.n
    if number==0:
        x=fmpz_mat(n,1)
        x[0,0]=1
    else:
        x=fmpz_mat(n,1,[pow(17+i,number+5,101)-50 for i in range(n)])
    K=fmpz_mat(n,f.degree())
    for k in range(f.degree()):
        for i,u in enumerate(x.entries()):K[i,k]=u
        x=q.A*x
    assert x+K*fmpz_mat(f.degree(),1,f.coeffs()[:-1])==fmpz_mat(n,1)
    return K


def projection(q):
    roots,f=cutoff(q)
    n=q.n
    w=f.derivative()
    real=[]
    specs=[]
    for r in range(max(m for _,m in roots)):
        K=krylov(q,f,r)
        coeff=[]
        for z,m in roots:
            if m<=r or z.imag<0:continue
            assert z.imag>0 or z.imag==0
            b=acb(1)
            col=[]
            t=w(z)
            if z.imag==0:t=t.real
            for k in reversed(range(1,len(f))):
                col.append(b/t)
                b=z*b+f[k-1]
            assert b.contains(0)
            col=col[::-1]
            if z.imag==0:
                specs.append((len(coeff)+len(real),z.real,None))
                coeff.append([a.real for a in col])
            else:
                specs.append((len(coeff)+len(real),z.real,z.imag))
                coeff.append([a.real for a in col])
                coeff.append([a.imag for a in col])
        a=arb_mat(coeff)*arb_mat(K.transpose())
        real.extend(a.tolist())
    assert len(real)==n
    # The columns are actual eigenvectors in real form. Nonsingular S
    # certifies that the chosen vectors span even in the repeated case.
    S=arb_mat(real).transpose()
    L=S.inv()
    v=arb_mat(n,1,real[0])
    g=(v.transpose()*q.P*v)[0,0]
    assert g>0 or g<0
    assert (v.transpose()*q.P)[0,0].overlaps(g)
    b=arb(q.d)/2 if q.d%2 else q.d//2
    assert 2*b==q.d
    D=arb_mat(n,n)
    for i,h in enumerate(q.deg):D[i,i]=b-h
    C=L*D*S
    assert C[0,0].contains(0)
    C[0,0]=0
    S,C=balance(S,C,specs)
    return specs,S,C,g


def balance(S,C,specs):
    import numpy as np
    T=np.array(C.tolist(),float)
    M=np.abs(T)
    # Use a positive subeigenvector and round weights to powers of two.
    # Only the final recomputed interval norm is used in the proof.
    y=np.ones(len(T))
    for k in range(25):
        h=M@y+y
        for i,u,b in specs:
            if b is not None:h[i]=h[i+1]=max(h[i],h[i+1])
        y=h/h.max()
    s=[round(float(a)) for a in np.log2(y/y[0])]
    assert s[0]==0
    n=len(T)
    S=arb_mat([[v*arb((1,s[j])) for j,v in enumerate(t)] for t in S.tolist()])
    C=arb_mat([[v*arb((1,s[j]-s[i])) for j,v in enumerate(t)]
               for i,t in enumerate(C.tolist())])
    return S,C


def norm(C):
    return max(sum(x.abs_upper() for x in a).upper() for a in C.tolist())
