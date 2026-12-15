"""Exact check of the quantum Riemann-Roch flow at h=0 in degree one.

Compare the coefficient of q*h of (H^i *_h H^j,H^k)_ordinary on P^n
to a count on the Grassmannian of lines. c_h denotes total Chern class.
The flow uses four ordinary insertions and the classical/degree-one
multiplication commutator. The direct route uses the twisted metric.
No third-party modules are needed.
"""
from itertools import product
from functools import cache
from fractions import Fraction as F

@cache
def line_integral(n, exponents):
    # Push the evaluation classes down the P^1 bundle of lines with
    # one marked point.  At a zero exponent the pushforward vanishes.
    # Integrate a symmetric polynomial f via [x^n*y^(n-1)](x-y)f.
    if 0 in exponents or sum(i-1 for i in exponents)!=2*(n-1):
        return 0
    poly=[1]
    for i in exponents:
        v=[0]*(len(poly)+i-1)
        for j,c in enumerate(poly):
            for a in range(i):
                v[j+a]+=c
        poly=v
    return poly[n-1] - (poly[n] if len(poly)>n else 0)

def p1(n,i,j,k):
    return int(max(i,j,k)<=n and min(i,j,k)>=0 and i+j+k==2*n+1)

def test():
    count=0
    nonzero=0
    for n in range(1,13):
        # Triples give c1(E)/H, ch2(E)/H^2, c1 of sections on lines
        # in Pluecker units. Sections of O(a) give Sym^a(S^*).
        # For Q the universal quotient the sections bundle is trivial.
        twists=[(a,F(a*a,2),a*(a+1)//2) for a in range(7)]
        twists.append((1,F(-1,2),0))
        for i,j,k in product(range(n+1),repeat=3):
            comm=p1(n,i,j,k+1)-p1(n,i,j+1,k)
            # The H^2 term is absent for n=1.
            four=line_integral(n,(2,i,j,k)) if n>=2 else 0
            threeH=line_integral(n,(i,j,k,2))
            for a,b,u in twists:
                flow=-F(a,2)*(comm+int(i==n and j+k==n))+b*four
                direct=u*threeH-a*p1(n,i,j,k+1)
                assert flow==direct, (n,i,j,k,a,b,flow,direct)
                nonzero+=bool(flow)
                count+=1
    print(f"{count} exact degree-one comparisons of the twist flow passed, {nonzero} nonzero.")
if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    test()

