"""Endpoint calibration by block triangular substitution in the cup divisor."""
from math import factorial
from pathlib import Path
from flint import acb, acb_mat, acb_series, arb, ctx, fmpz_mat
from geometry import Space
from spectrum import cis
from rays import angles, encode, decode
from reference import status


def power_sum(X):
    # At (i,j), the sum has only the term R**(h[i]-h[j]).
    N=X.hdim
    R=X.H*X.r
    I=fmpz_mat(N,N,[int(i==j) for i in range(N) for j in range(N)])
    return (I-R).inv(integer=True)


def infinity(X,phase,limit=320):
    """Compute p(384 exp(i phase)) with the continuous logarithmic lift."""
    F,N,r=X.dim,X.hdim,X.r
    ctx.cap=F+1
    assert abs(phase)<arb.pi()
    z=384*cis(phase)
    assert abs(z)>383
    L=z.log()-acb(0,arb.pi())
    sums=power_sum(X)
    delta=arb(F%2)/2
    A=X.A
    R=X.H*r
    a = int(max(sum(map(abs,row)) for row in A.tolist()))
    b = int(max(sum(map(abs,row)) for row in R.transpose().tolist()))
    assert a <= 150 and limit >= 320
    # For m > F+b, Q_m/Q_{m-1} in max-entry norm is at most
    # a*(m+b+1/2)/(383*(m-F-b)). Use either 1/2 or 3/4.
    def ratio_below(m, numerator, denominator):
        return m > F+b and denominator*a*(2*m+2*b+1) < 2*numerator*383*(m-F-b)
    while not ratio_below(limit+1, 3, 4):
        limit += 10
    tail = 1 if ratio_below(limit+1, 1, 2) else 3
    levels=[[i for i,h in enumerate(X.h) if h==d] for d in range(F+1)]
    groups=[[d for d in range(F+1) if (d-a)%r==0] for a in range(r)]
    def block(M,d,e):
        return acb_mat([[M[i,j] for j in levels[e]] for i in levels[d]])
    left={d:[(e,block(A,d,e)) for e in groups[(d-1)%r] if d-e <= 1]
          for d in range(F+1)}
    right=[block(R,e+1,e) for e in range(F)]
    zero=lambda d,e:acb_mat(len(levels[d]),len(levels[e]))
    total={(d,e):zero(d,e) for d in range(F+1) for e in range(F+1)}
    prev={}
    for m in range(limit+1):
        cur={}
        for d in groups[m%r]:
            if d>m:continue
            if d==m:
                coeff=(acb_series([m+1+delta,-1],prec=F+1).gamma() *
                       acb_series([0,L],prec=F+1).exp())
                scalar=cis(arb.pi()*(2*m-F)/2)/z**(m+1+delta)
                for e in range(d+1):
                    cur[d,e]=block(sums,d,e)*(scalar*coeff[d-e])
                continue
            # y = A * prev / z. Only codimensions in this residue contribute.
            y={}
            for e in range(F,-1,-1):
                y[e]=sum((v*prev[f,e] for f,v in left[d] if (f,e) in prev),zero(d,e))/z
                piece=y[e]*(m+delta)
                if e<F:
                    piece+=(cur[d,e+1]-y[e+1])*right[e]
                cur[d,e]=piece/(m-d)
        for key,t in cur.items():
            total[key]+=t
        prev=cur
    last=max(v.abs_upper() for t in prev.values() for v in t.entries())
    assert 0<last<arb('1e-120'),last
    # Include the full geometric tail in every coordinate.
    err=arb(0,tail*last)
    out=acb_mat(N,N)
    for (d,e),mat in total.items():
        for a,i in enumerate(levels[d]):
            for b,j in enumerate(levels[e]):
                out[i,j]=mat[a,b]+acb(err,err)
    status('endpoint log2 tail',float((tail*last).log()/arb(2).log()))
    return out


def save(M,path):
    with path.open('w') as f:
        f.writelines(map(encode,M.entries()))


def load(X,path):
    with path.open() as f:
        a=acb_mat(X.hdim,X.hdim,[decode(f) for j in range(X.hdim**2)])
        assert not f.read().strip()
    return a


if __name__=='__main__':
    import sys
    if not __debug__:
        raise SystemExit('Enable assertions.')
    ctx.prec=920
    folder=Path(sys.argv[1])
    for arg in sys.argv[2:]:
        n,k=map(int,arg.split(','))
        X=Space(n,k)
        p=infinity(X,angles(X)[1])
        filename=folder/f'p{n}-{k}.arb'
        save(p,filename)
        status('saved',filename.name)
