"""Exact checks for the fiber point theorem.

A nonsingular minor modulo a prime proves full column rank over the
rationals for the same integer matrix. These tests check elementary
modifications, not virtual classes.
"""
from math import gcd
from random import Random

def balanced(r,total):
    a,b=divmod(total,r)
    return [a+1]*b+[a]*(r-b)

def elementary():
    seen=zero=one=0
    for r in range(2,21):
        for k in range(1,r):
            for n in range(1,18):
                for c in range(-2*r,2*r+1):
                    m=(r-k)*(n-1)-c
                    deg=balanced(r,c)
                    for i in range(n):
                        deg=sorted([a-(j<r-k) for j,a in enumerate(deg)],reverse=True)
                        assert deg==balanced(r,c-(i+1)*(r-k))
                    j,t=divmod(m,r)
                    top=sum(deg[:k])
                    assert top==-k*j-min(k,t)
                    assert top*r<=-k*m and (top*r==-k*m)==(m%r==0)
                    if k*m%r==0:
                        if t==0:
                            assert deg==[-j]*k+[-j-1]*(r-k)
                            one+=1
                        else:
                            assert gcd(k,r)>1
                            zero+=1
                    seen+=1
    print(f"{seen} balanced splitting cases. Of the integral lifts, {one} predict one, {zero} predict zero.")

def rank_mod(A,p):
    n=len(A[0])
    pos=0
    for j in range(n):
        i=next((i for i in range(pos,len(A)) if A[i][j]%p),None)
        if i is None:
            continue
        A[i],A[pos]=A[pos],A[i]
        inv=pow(A[pos][j],-1,p)
        row=[(x*inv)%p for x in A[pos]]
        for s in range(pos+1,len(A)):
            a=A[s][j]
            A[s]=[(x-a*y)%p for x,y in zip(A[s],row)]
        pos+=1
    return pos

def plane(d):
    # g^*V = O(-d) + O^3, r=4, k=2 on the fixed source.
    p=1000003
    n=3*d-1
    m=2*(n-1)+d
    j,t=divmod(m,4)
    rng=Random(17000+d)
    ev=[]
    for x in range(1,n+1):
        rows=[[rng.randint(-100,100) for _ in range(4)] for a in range(2)]
        assert rank_mod([row[:] for row in rows],p)==2
        ev.append([[b*pow(x,i,p)%p for b,deg in zip(row, [j-d,j,j,j])
                    for i in range(deg+1)] for row in rows])
    def kernel(skip=-1):
        matrix=[a[:] for index,block in enumerate(ev) if index!=skip for a in block]
        return len(matrix[0])-rank_mod(matrix,p)
    if t==0:
        assert kernel()==2
        assert all(kernel(i)==4 for i in range(n))
        # Balanced before the last modification means no sections at j-1.
        ends=[j-d,2*j-d+1,3*j-d+2,4*j-d+3]
        for omit in range(n):
            A=[[a for s,a in enumerate(row) if s not in ends]
               for i,block in enumerate(ev) if i!=omit for row in block]
            assert len(A)==len(A[0]) and rank_mod(A,p)==len(A)
    else:
        assert t==2 and kernel()==0
    print(f"Plane d={d}, n={n}, H-degree {m//2}, h0(W'({j})) = {kernel()}. Rank certificates passed.")

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    elementary()
    for d in [2,4]:
        plane(d)

