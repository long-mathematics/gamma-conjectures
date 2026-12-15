"""Test the rank-three Segre correction via the complete type A Chevalley rule.
Only integer calculations. Work at q1=q2=1.
"""
from itertools import permutations
def length(w):
    return sum(w[i]>w[j] for i in range(len(w)) for j in range(i+1,len(w)))
W=sorted(permutations(range(3)),key=length)
def div(u,k):
    a=[0]*6
    for w,c in zip(W,u):
        for i in range(k):
            for j in range(k,3):
                v=list(w);v[i],v[j]=v[j],v[i]
                if length(v)-length(w) in (1,1-2*(j-i)):
                    a[W.index(tuple(v))]+=c
    return a
def plus(*vs):return [sum(x) for x in zip(*vs)]
def minus(u,v):return [a-b for a,b in zip(u,v)]
def x(u):return div(u,1)
def y(u):return div(u,2)
def a(u):return minus(x(x(u)),u)
def b(u):return minus(y(y(u)),u)
def p(u):return x(b(u))
def identity(u):return u
def E(u):return plus(p(u),p(u),x(b(u)),b(x(u)),y(a(u)),a(y(u)))
def check():
    unit=[1,0,0,0,0,0]
    for i in range(6):
        u=[int(j==i) for j in range(6)]
        assert x(y(u))==plus(a(u),b(u)) and x(a(u))==y(u) and y(b(u))==x(u)
        assert x(b(u))==y(a(u)) and x(p(u))==plus(u,b(u))
        assert a(b(u))==u and a(a(u))==b(u) and b(b(u))==a(u)
        assert p(p(u))==plus(a(u),b(u)) and p(a(u))==x(u) and p(b(u))==y(u)
        assert E(u)==[6*c for c in p(u)]
    assert p(unit)==[0,0,0,0,0,1]
    u=E(unit)
    for g in range(2,101):
        u=E(u)
        for degree,twist in enumerate((identity,a,b)):
            v=twist(u)
            assert min(v)>=0
            correction=3-max(length(w) for w,c in zip(W,v) if c)
            assert correction==int(g%2==0)+2*int(g==3 and degree==0)
    print("Fl(3) multiplication identities and 297 Segre corrections through genus 100 passed.")
if __name__=='__main__':
    if not __debug__: raise RuntimeError("Assertions must be enabled.")
    check()

