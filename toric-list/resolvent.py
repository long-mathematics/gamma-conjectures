"""Dual continuation using only the simple rightmost spectral projector."""
import numpy as np
from flint import arb, arb_mat, ctx

from dual import endpoint_value, inverse_pair, unframe
from spectral import cutoff


def proj(q):
    """Spectral projection of the unit and the reduced resolvent."""
    roots,_=cutoff(q)
    t=roots[0][0].real
    A=arb_mat(q.I)*t-q.A
    n=q.n
    p=q.A.charpoly()
    h=arb(1)
    v=arb_mat(n,1)
    for i in reversed(range(1,n+1)):
        v=q.A*v
        v[0,0]+=h
        h=t*h+p[i-1]
    assert h.contains(0)
    v=v/p.derivative()(t)
    g=(v.transpose()*q.P*v)[0,0]
    assert g>0 or g<0
    P=(v*v.transpose()*q.P)/g
    R=(A+P*t).inv()-P/t
    return t,P,v,g,R

def weights(B):
    M=np.array(B.tolist(),dtype=float)
    y=np.ones(len(M))
    for _ in range(32):
        a=M@y
        y=np.maximum(a/a.max(),1.e-40)
    t=arb_mat(len(M),1,[arb(float(x)) for x in y])
    assert all(v>0 for v in t.entries())
    z=B*t
    b=max((u/v).abs_upper() for u,v in zip(z.entries(),t.entries()))
    assert b>0 and b.is_finite()
    return b,t.entries()

def abs_matrix(A):
    return arb_mat(A.nrows(),A.ncols(),[x.abs_upper() for x in A.entries()])

def advance(q,endpoint,N,max_count=160):
    d=q.d;n=q.n;b=arb(d)/2
    assert N>d
    p,P,v,g,R=proj(q)
    D=arb_mat(n,n)
    for j,m in enumerate(q.deg):D[j,j]=b-m
    S=P*(D*R)
    count=0
    while p<endpoint:
        first=not count
        if first:
            Z=abs_matrix(R)+abs_matrix(S)/(N+1)
        else:
            R=(arb_mat(q.I)*p-q.A).inv()
            Z=abs_matrix(R)
        K,t=weights(Z)
        goal=arb(endpoint)
        h=(arb('0.45')/K).mid()
        if p+h<goal:end=(p+h).mid()
        else:end=goal
        delta=end-p
        assert delta>0 and delta*K<arb('0.5')
        count+=1
        assert count<=max_count
        acc=v
        R=R*delta
        if first:
            S=S*delta
            for k in range(N):
                a=(D*v-v*k)/(b+k+1)
                v=R*a+(S*a)/(k+1)
                acc=acc+v
        else:
            for k in range(N):
                a=(D*v+v*(b-k))/(k+1)
                v=R*a
                acc=acc+v
        tail=max((x/y).abs_upper() for x,y in zip(v.entries(),t))
        v=arb_mat(n,1,[x+arb(0,tail*y) for x,y in zip(acc.entries(),t)])
        if first:v=v*(delta**b)
        p=end
    assert p==endpoint
    return v,g,count

def basis(operators,iterations=12):
    """Propose a frame. All choices are then checked by interval arithmetic."""
    n=len(operators[0])
    x=np.eye(n)
    for k in range(iterations):
        y=np.concatenate([M@x for M in operators],axis=1)
        size=np.max(np.abs(y))
        y=y/size
        # QR of transpose yields lower triangular square root of the sum of outer products
        x=np.linalg.qr(np.concatenate((y.T,np.eye(n)*1.e-13),axis=0),mode='r').T
    return x
def perron(m):
    w=np.ones(len(m))
    for k in range(35):
        v=m@w
        w=np.maximum(v/v.max(),1.e-45)
    return np.max(m@w/w)
def choose(q,R,S,N,first=False,nu=64):
    a=np.array(R.tolist(),dtype=float)
    d=(q.d+1)-np.array(q.deg)
    ops=[a,a*d/nu]
    if first:
        b=np.array(S.tolist(),dtype=float)
        ops+=[b/nu,b*d/(nu*nu)]
    mx=np.eye(len(a))
    best=1.e100
    for T in [np.eye(len(a)),basis(ops),basis(ops,5),basis(ops,20),basis(ops,2)]:
        L=np.linalg.inv(T)
        coeff=[1,nu/N,nu/N,nu*nu/(N*N)]
        Z=sum(np.abs(L@V@T)*x for x,V in zip(coeff,ops))
        k=perron(Z)
        if k<best:best,mx=k,T
    return mx
def step(q,p,R,S,first,N,old,v,target):
    n=q.n;d=q.d;b=arb(d)/2
    T=choose(q,R,S,N,first)
    T=arb_mat(T.tolist())
    L=T.inv()
    D=arb_mat(n,n)
    for j,h in enumerate(q.deg):D[j,j]=d+1-h
    v=((L*old)*v if old is not None else L*v)
    B=L*R
    U=B*(D*T)
    B=B*T
    Z=abs_matrix(B)+abs_matrix(U)/(N+1)
    if first:
        F=L*S
        G=F*(D*T)
        F=F*T
        Z+=(abs_matrix(F)+abs_matrix(G)/(N+1))/(N+1)
    K,t=weights(Z)
    h=(arb('0.46')/K).mid()
    end=(p+h).mid() if p+h<target else arb(target)
    delta=end-p
    assert delta>0 and delta*K<arb('0.5')
    acc=v
    B=B*(-delta);U=U*delta
    if first:
        F=F*(-delta);G=G*delta
        for k in range(N):
            v=B*v+U*v/(b+k+1)+(F*v+G*v/(b+k+1))/(k+1)
            acc=acc+v
    else:
        for k in range(N):
            v=B*v+U*v/(k+1)
            acc=acc+v
    tail=max((x/y).abs_upper() for x,y in zip(v.entries(),t))
    v=arb_mat(n,1,[x+arb(0,tail*y) for x,y in zip(acc.entries(),t)])
    if first:v=v*(delta**b)
    return end,T,v

def advance_bal(q,endpoint,N,max_count=160):
    d=q.d;n=q.n;b=arb(d)/2
    assert N>d
    p,P,v,g,R=proj(q)
    D=arb_mat(n,n)
    for j,m in enumerate(q.deg):D[j,j]=b-m
    S=P*(D*R)
    count=0;T=None
    while p<endpoint:
        if count:
            R=(arb_mat(q.I)*p-q.A).inv()
        p,T,v=step(q,p,R,S,not count,N,T,v,endpoint)
        count+=1
        assert count<=max_count
    assert p==endpoint
    return T*v,g,count


def solve(q,precision,order,endpoint_order,balanced):
    assert min(precision,order,endpoint_order)>0
    ctx.prec=precision
    w=endpoint_value(q)
    v,g,steps=(advance_bal if balanced else advance)(q,w,order)
    H=(q.I*w-q.A)*v
    u=inverse_pair(q,H,w,endpoint_order)
    return unframe(q,u,g),steps
