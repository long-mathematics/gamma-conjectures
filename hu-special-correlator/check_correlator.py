from fractions import Fraction as F
from itertools import product
from math import comb
for n in range(1, 101):
    m = 2*n+3
    assert (2*n-3)+(2*n-1)*n + m == n*m
    assert F(m,4)>1
    if n<3:
        continue
    d, s = n-1,m-2
    assert (2*n-5)+(2*n-3)*d+s == (n-1)*s
    assert (2*n-3)+2*n*d-(d-1)+s == n*s
    assert s-2-2*d == 1
    prev = F((-1)**(n-1),2)
    assert 2*(-1)**(n-1) * ((-1)**n * (s-2-2*d)*prev) / 2 == F((-1)**n,2)
    for p in (0,2):
        sol=[(k,a,l) for a in range(1,min(n,10)+1)
             for l in range(1,a+1) for k in range(1,l+1)
             if k*(2*n-3)-(n-1)*p+(2*n-1)*(a-l)+l <= 0]
        assert sol==([(1,1,1)] if p==2 else [])
    for c in (0,1):
        sol=[]
        for b in range(11):
            a=b+c
            for l in range(1,a+1):
                for k in range(1,l+1):
                    dim=k*(2*n-3)+(2*n-2)*b+a-(2*n-2)*l
                    assert dim == (k-c)*(2*n-3)+b+(2*n-2)*(a-l)
                    if dim<=0: sol.append((b,k,a,l))
        assert sol==([(0,1,1,1)] if c else [])
for m in range(5,18,2):
    for eps in product([-1,1],repeat=m):
        k=eps.count(-1)
        assert (sum((v-1)//2 for v in eps)%2==0) == (k%2==0)
        eps=eps[:-2]+(-eps[-2],-eps[-1])
        assert eps.count(-1)%2==k%2
print('PASS. Dimensions and recursion through n=100. Contact and cap tests through degree 10. Frame parity through rank 17.')
