"""Frobenius-series checks for the odd and even spinors, at distinct roots.

This evaluates the first order system, not the Mellin integrals used in the
proof.  The working precision and truncation checks are diagnostic.  The
computations are not interval bounds. Requires Python 3 and mpmath.
"""
from mpmath import mp

def solve(r,sign,t):
    m = (r+2)//2
    even = (r%2==0)
    u = [mp.mpc((i+1)/mp.mpf(38), (-1)**i/mp.mpf(65)) for i in range(m)]
    roots = u + [-x for x in u]
    e = mp.fprod(u)
    den = [mp.fprod(x-y for y in roots if y!=x) for x in roots]
    # Lagrange cardinal polynomials in p at the roots. In even dimension,
    # interpolate p*f, whose constant term is -e times the primitive row.
    basis = []
    for x,d in zip(roots,den):
        poly = [1/d]
        for y in roots:
            if x!=y:
                poly = [a-y*b for a,b in zip([0]+poly,poly+[0])]
        basis.append(poly)
    gam = [mp.fprod(mp.gamma(1+x+v) for v in roots) *
           (1 if even else mp.gamma(1+x))/mp.gamma(1+2*x) for x in roots]
    total=mp.fprod(2*mp.cos(mp.pi*x) for x in u)
    diff=mp.fprod(2j*mp.sin(mp.pi*x) for x in u)
    def initial(i,x):
        z = mp.exp(2j*mp.pi*x)
        sp = total/(1+z)
        if even:
            sp = (sp + sign*diff/(1-z))/2
        return gam[i]*sp*mp.exp(-r*x*mp.log(t))

    # Diagonal basis for classical multiplication by p.  Use the two
    # rows of the degree-one correction in the classical lift basis.
    inv = [((x if even else 1)/d) for x,d in zip(roots,den)]
    val = [mp.mpc(0) for _ in roots]
    q = t**r
    for i,x in enumerate(roots):
        term = [mp.mpc(0) for _ in roots]
        term[i] = initial(i,x)
        val[i] += term[i]
        for n in range(1,600):
            high = sum(a*b for a,b in zip(inv,term))
            prev = sum(y*a*b for y,a,b in zip(roots,inv,term))
            term = [-2*q*(prev + y*high)/(n-x+y) for y in roots]
            val = [a+b for a,b in zip(val,term)]
            if n > 2*abs(t) and max(map(abs,term))<mp.mpf('1e-115'):
                break
        else:
            raise RuntimeError("series failed to reach requested cutoff")
    a = [sum(b[j]*w*(x if even else 1)
             for x,b,w in zip(roots,basis,val)) for j in range(len(roots))]
    fac = (2*mp.pi)**(-mp.mpf(r)/2)
    prim = -a.pop(0)*fac/e if even else None
    out = [fac*t**(j-mp.mpf(r)/2)*z for j,z in enumerate(a)]
    norm = mp.j if even else mp.j*mp.sqrt(2)
    predicted = [norm/2]+[0]*(r-1)+[-norm/4]
    if even:
        out.append(prim)
        predicted.append(sign*mp.j**(m-1)/2)
    return max(abs(x-y) for x,y in zip(out,predicted))

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    mp.dps=180
    ray=mp.exp(mp.j/40)
    for r in range(3,9):
        signs=[1,-1] if r%2==0 else [1]
        a,b = [max(solve(r,s,t*ray) for s in signs) for t in [12,24]]
        print('Q%d, maximum coefficient errors at 12 and 24: %.8g, %.8g'%
              (r,float(a),float(b)))
        assert b<a*.6 and b<.1

