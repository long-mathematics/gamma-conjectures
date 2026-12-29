"""Positive-axis Taylor continuation and pairing with the inverse fundamental solution."""
from math import factorial
from flint import fmpq, arb, arb_mat, arb_series, ctx, fmpz_mat
from spectral import norm, projection


def advance(specs,C,b,endpoint,terms):
    n=C.nrows()
    mc=norm(C)
    p=specs[0][1]
    first=True
    v=arb_mat(n,1)
    v[0,0]=1
    # First v is the coefficient of order b at the center U.
    count=0
    while p<endpoint:
        count+=1
        assert count<200
        block=[]
        for i,u,w in specs[int(first):]:
            if w is None:
                block.append((i,1/(p-u),None))
            else:
                z=p-u
                a=z*z+w*w
                block.append((i,z/a,w/a))
        B=max((s.abs_upper()+(t.abs_upper() if t is not None else 0)).upper()
              for i,s,t in block)
        step=min(1/(3*B),endpoint-p)
        end=arb(endpoint) if (p+step).overlaps(endpoint) else (p+step).mid()
        delta=end-p
        assert delta>0
        factor=B*delta
        assert factor*(mc+terms+b)/(terms+1)<arb(1)/2
        if first:
            assert mc/(terms+1)<1
        block=[(i,s*delta,t*delta if t is not None else None) for i,s,t in block]
        acc=v
        for k in range(terms):
            a=((C*v+v*(b-k if not first else -k))/(k+1+(b if first else 0))).entries()
            if first:a[0]=arb(0)
            for i,r,t in block:
                if t is None:a[i]*=r
                else:
                    a[i],a[i+1]=r*a[i]+t*a[i+1],r*a[i+1]-t*a[i]
            if first:
                a[0]=sum(C[0,l]*a[l] for l in range(1,n))/(k+1)
            v=arb_mat(n,1,a)
            acc=acc+v
        err=max(x.abs_upper() for x in v.entries())
        v=arb_mat(n,1,[x+arb(0,err) for x in acc.entries()])
        if first:v=v*(delta**b)
        p=end
        first=False
    assert p==endpoint
    return v,count


def size(A):
    return int(max(sum(map(abs,col)) for col in A.transpose().tolist()))


def weight(q):
    # All entries positive, verified integer column estimate.
    n=q.n
    B=fmpz_mat(n,n,[abs(x) for x in q.A.transpose().entries()])
    v=fmpz_mat(n,1,[1]*n)
    for _ in range(20):
        v=B*v+8*v
    m=min(v.entries())
    a=fmpz_mat(n,1,[int((256*x+m-1)//m) for x in v.entries()])
    u=(B*a).entries()
    b=a.entries()
    assert min(b)>0
    cap=int(max((x+y-1)//y for x,y in zip(u,b)))
    return cap,[int(y) for y in b]


def endpoint_value(q):
    return 4*weight(q)[0]


def inverse_pair(q,H,w,N):
    # Sum Q_m H backwards with Q_m=Gamma(m+1+rho) w^(-m-1-rho) F_m.
    d,n=q.d,q.n
    assert d in (6,7) and N>=14 and w==endpoint_value(q)
    assert d==6 or N>=16
    # polynomial weights on the left of each column, one row per j
    b=arb_mat(n,d+1)
    for i,h in enumerate(H.entries()):b[i,0]=h
    W=b
    ctx.cap=d+1
    V=arb_mat(n,d+1)
    A=arb_mat(q.A)
    # (r+x)/(w*(r-l+x))=1/w+l/(w*(r-l+x))
    for r in reversed(range(N+1)):
        t=W.tolist()
        weights=[]
        for i,h in enumerate(q.deg):
            l=d-h
            if r<l:
                weights.append([0]*(d+1))
            elif r==l:
                pr=arb_series([r+1,1],prec=d+1).gamma()
                exp=arb_series([0,-arb(w).log()],prec=d+1).exp()
                val=pr*exp*arb_series(t[i],prec=d+1)/(arb(w)**(r+1))
                for j in range(d+1):V[i,j]=val[j]
                weights.append([0]*(d+1))
            else:
                v=arb(0)
                a=[]
                for x in t[i]:
                    v=(x-v)/(r-l)
                    a.append((x+l*v)/w)
                weights.append(a)
        if r:W=A*arb_mat(weights)+b
    u=arb_mat(n,1)
    for j in reversed(range(d+1)):
        u=q.rho*u+arb_mat(n,1,[V[i,j] for i in range(n)])
    # |Gamma(m+1+x)| for m<=6, |x|=1/2, <=Gamma(m+1/2)+Gamma(m+3/2)<4096.
    # Ratios are <4 through 7, <2 at 8 and <1 thereafter.
    # From 14 on they are below one half.
    assert w>=1
    R=sum((2*size(q.rho.transpose()))**k for k in range(d+1))
    a,b=weight(q)
    # For sevenfolds use 2^14 initially, five through r=8, two at
    # 9 and 10, one until 15, and a half starting at 16.
    bits,last=(27,13) if d==6 else (37,15)
    err=(2**bits)*R*sum(v.abs_upper()*s for v,s in zip(H.entries(),b))/2**(N-last)
    return arb_mat(n,1,[v+arb(0,err) for v in u.entries()])


def unframe(q,u,g):
    """Isolate factorial times ordinary ch, using the integral thimble pairing."""
    d,n=q.d,q.n
    a=arb_series([1,1],prec=d+1).rgamma()
    for D in q.div:
        v=arb_mat(n,1)
        for k in reversed(range(d+1)):
            v=D*v+u*a[k]
        u=v
    twopi=2*arb.pi()
    values=[v/twopi**h for h,v in zip(q.deg,u.entries())]
    parity={h%2 for h,v in zip(q.deg,values) if not v.contains(0)}
    assert len(parity)==1
    e=parity.pop()
    r=arb_mat(n,1,[x*(-1)**((h-e)//2) if h%2==e else 0
                   for h,x in zip(q.deg,values)])
    # Todd polynomial through codimension seven (zero seventh coefficient).
    td=[1,fmpq(1,2),fmpq(1,12),0,fmpq(-1,720),0,fmpq(1,30240)]
    t=r
    for D in q.div:
        v=arb_mat(n,1)
        for c in reversed(td):
            v=D*v+t*arb(c)
        t=v
    square=((r.transpose()*q.P*t)[0,0])*(-1)**e
    assert square>0
    b=arb(d)/2
    # Independent normalization check. The proof of isolation only needs
    # the square computed by Riemann-Roch.
    assert square.overlaps(abs(g)*(b+1).gamma()**2/twopi**d)
    arr=[v*factorial(h)/square.sqrt() for v,h in zip(r.entries(),q.deg)]
    assert all(x.rad()<arb((1,-24)) for x in arr)
    answer=[x.unique_fmpz() for x in arr]
    assert None not in answer
    return [int(v) for v in answer]


def solve(q,prec,order,endpoint_order=240):
    ctx.prec=prec
    specs,S,C,g=projection(q)
    b=arb(q.d)/2 if q.d%2 else q.d//2
    w=endpoint_value(q)
    # The subsequent inequalities check the chosen Taylor order.
    order=max(order,round(float(norm(C))*2.2)+10)
    v,steps=advance(specs,C,b,w,order)
    H=(q.I*w-q.A)*(S*v)
    u=inverse_pair(q,H,w,endpoint_order)
    return unframe(q,u,g)
