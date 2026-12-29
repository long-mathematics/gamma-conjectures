"""Small imbalances in the proof for fans with many opposite rays."""
from flint import acb,arb,ctx,fmpz_poly
ctx.prec=150
x=fmpz_poly([0,1])


def zeros(poly):
    while not poly[0]:
        assert poly
        poly=poly.right_shift(1)
    for z,m in poly.complex_roots():
        assert not z.contains(0)
        yield z


def common(s,P,d,L,e):
    # retain all possible signs
    if s==0:
        yield L,False
        return
    h=(d*d+4).sqrt()
    for v in (h,-h):
        u=(d+v)/2
        if (u**s-e*P).contains(0):
            yield s*v+L,(e==1 and u.real>0 and u.imag.contains(0))


def basic(f,s,e):
    if f in ('C','Ep','Em'):
        a=x**4+x**3-1
        b=x*x
        if f=='C':
            c,t=1,x**2
        elif f=='Ep':
            c,t=1,a
        else:
            a=-a
            c,t=x**4,a
    elif f=='D':
        a=x*x+x
        b=fmpz_poly([1])
        c,t=1,x**2
    else: raise ValueError(f)
    if not s:
        poly=c-e*t
    else:
        i,j=2,a
        for k in range(1,s):
            i,j=j,a*j+b*b*i
        poly=j*c*t-e*b**s*(c*c+(-1)**s*t*t)
        if f in ('Ep','Em'):
            h=poly.gcd(t)
            assert h.degree()==0
    for z in zeros(poly):
        if f=='C':
            d=z**2+z-z**(-2)
            P=z**(-2)
            L=z**2+z**(-2)+2*z
        elif f=='D':
            d=z**2+z
            P=z**(-2)
            L=z**2+2*z
        else:
            sign=1 if f=='Ep' else -1
            d=sign*(z**2+z-z**(-2))
            P=z**(-2*sign)/d
            L=z**2+z**(-2)+2*z+d
        for lam,candidate in common(s,P,d,L,e):
            yield lam,candidate and z.imag.contains(0) and z.real>0


def flip(f,s,e):
    if not s:
        assert f=='B'
        for z in zeros(x**4+e*x**3-1):
            yield 2*e/z**2+z+e,False
        return
    P=e*x**s
    d=x*x-1
    if f=='A':
        poly=((d*d+x*x*P)*P*(P+1)-x*x)**2-4*d*d*x*x*P**3*(P+1)**2
    else:
        z=x-P*d
        v=P*x
        poly=z**4+P*z**3*v-P**2*v**4
    for u in zeros(poly):
        P=e*u**s
        d=u-1/u
        assert not d.contains(0)
        if f=='A':
            z=(1/(P*(P+1))-d**2-P)/(2*d)
            y=1/(P*(d+z))
            L=2*y+2*z
        else:
            z=1/P-d
            L=2*P/z**2+z+1/P
        assert z.is_finite() and L.is_finite()
        yield s*(u+1/u)+L,e==1 and u.imag.contains(0) and u.real>0 and z.real>0 and z.imag.contains(0) and (f!='A' or (z+d).real>0)


def check(f,s):
    factory=flip if f in ('A','B') else basic
    A=list(factory(f,s,1))
    B=list(factory(f,s,-1))
    assert A and B
    c={'A':4,'B':4,'C':3,'D':0,'Ep':3,'Em':3}[f]
    # When s is less than the block size k we have k >= s+2.
    assert all(abs(z)<2*s+4+c for z,_ in A+B)
    if s:
        pos=[z for z,g in A if g]
        assert len(pos)==1
        T=pos[0]
        assert T.imag.contains(0) and T.real>2*s+c
        assert all(z.real<T.real for z,g in A if not g)
        if f=='D' and s>=18:
            assert T.real<2*s+1
            # The real critical point with u=z=-1 accounts for one entry.
            exceptions=[z for z,g in A if not abs(z)<2*s+1]
            assert len(exceptions)==1 and (exceptions[0]+2*s+1).contains(0)
        else:
            assert all(abs(z)<T.real for z,g in A if not g)
    return len(A)+len(B)


def one_axis():
    values=[(z,z*z+z**(-2)+2*z) for z in zeros(x**4+x**3-1)]
    assert len(values)==4
    for z,t in values:
        if z.imag==0 and z.real>0:
            assert t.real>3
        else:
            assert abs(t)<3


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    one_axis()
    print("one axis checked")
    for f in ('A','B','C','D','Ep','Em'):
        first=int(f in ('A','Ep','Em'))
        vals=[check(f,s) for s in range(first,96,2)]
        print(f,len(vals),"imbalances",sum(vals),"entries",flush=True)
