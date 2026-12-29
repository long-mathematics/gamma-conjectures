"""Classical and quantum matrices from logarithmic differential operators."""
from collections import Counter
from functools import cache
from itertools import product

from flint import fmpq_mat, fmpz_mat


@cache
def stirling(n,falling):
    if n==0:
        return [1]
    row=stirling(n-1,falling)
    return [0]+[row[i-1]+(1-n if falling else i)*row[i] for i in range(1,n)]+[1]


def change(x,falling):
    # If falling=True, expand the falling factorial in ordinary powers.
    factors=[]
    for j,a in sorted(Counter(x).items()):
        factors.append([((j,)*b,c) for b,c in enumerate(stirling(a,falling)) if c])
    for row in product(*factors):
        z=1
        u=()
        for y,a in row:
            z*=a
            u+=y
        yield u,z


class Quantum:
    def __init__(self,X):
        n,d=X.n,X.d
        self.X=X
        self.n=n
        self.d=d
        self.I=fmpz_mat([[int(i==j) for i in range(n)] for j in range(n)])
        assert X.basis[0]==()
        self.deg=list(map(len,X.basis))

        @cache
        def reduce(x):
            k=X.first(x)
            r=Counter()
            if k<0:
                for w,b in change(x,False):
                    i=min(range(n),key=lambda h:sum(X.slack[h][j] for j in w))
                    v=[sum(X.maps[i][j][k] for j in w) for k in range(d)]
                    assert min(v)>=0
                    y=tuple(t for t,u in zip(X.faces[i],v) for _ in range(u))
                    m=len(w)-len(y)
                    assert m>0
                    for z,c in change(y,True):
                        for h,l,a in reduce(z):
                            r[h,l+m]+=a*b*c
            elif x==X.basis[k]:
                return ((k,0,1),)
            else:
                y=list(x)
                for j in X.basis[k]:
                    y.remove(j)
                j=y[0]
                a=x.index(j)
                for i,b in X.lin[k][j]:
                    for h,l,c in reduce(tuple(sorted((*x[:a],*x[a+1:],i)))):
                        r[h,l]+=b*c
            return tuple((i,m,c) for (i,m),c in r.items() if c)

        R=[fmpz_mat(n,n) for _ in range(d+2)]
        self.div=[]
        for i in range(X.m):
            D=fmpz_mat(n,n)
            for j,y in enumerate(X.basis):
                for h,m,v in reduce(tuple(sorted((*y,i)))):
                    assert self.deg[h]+m<=len(y)+1
                    R[m][h,j]+=v
                    if not m:
                        assert self.deg[h]==len(y)+1
                        D[h,j]+=v
            self.div.append(D)
        # Classical Poincare matrix
        P=fmpz_mat(n,n)
        for i,x in enumerate(X.basis):
            for j,y in enumerate(X.basis):
                if len(x)+len(y)!=d:continue
                P[i,j]=sum(v for h,m,v in reduce(tuple(sorted(x+y))) if not m)
        self.P=P
        assert abs(P.det())==1
        reduce.cache_clear()
        self.rho=R[0]
        W=X.matrix()[0]
        for i,x in enumerate(self.deg):
            for j,y in enumerate(self.deg):
                assert W[i,j]==(R[1+y-x][i,j] if x<=y+1 else 0)
        self.ode=R

    def gauge(self):
        """Solve t T' + A(t) T = T R(t), separating by codimension."""
        n,d=self.n,self.d
        T=[fmpq_mat(self.I)]
        As=[fmpq_mat(self.rho)]
        R=self.ode
        for m in range(1,d+2):
            rhs=fmpq_mat(R[m])
            for k in range(1,m):
                rhs+=T[k]*R[m-k]-As[k]*T[m-k]
            # Invert m + ad(rho) and keep shifts at most -m.
            v=rhs/m
            t=v
            for _ in range(2*d+1):
                v=(v*self.rho-self.rho*v)/m
                if not any(v.entries()):
                    break
                t+=v
            else:
                raise ArithmeticError('nilpotence')
            for i,x in enumerate(self.deg):
                for j,y in enumerate(self.deg):
                    if x>y-m:
                        t[i,j]=0
            a=rhs-t*m-self.rho*t+t*self.rho
            assert all(x==y+1-m or not a[i,j]
                       for i,x in enumerate(self.deg) for j,y in enumerate(self.deg))
            T.append(t)
            As.append(a)
            assert self.P*a==a.transpose()*self.P
        assert not any(T[-1].entries())
        for m in range(2*d+3):
            a,b=fmpq_mat(n,n),fmpq_mat(n,n)
            for i,t in enumerate(T):
                if 0<=m-i<len(R):
                    a+=As[m-i]*t
                    b+=t*R[m-i]
                if i==m:
                    a+=m*t
            assert a==b
        A=sum(As,fmpq_mat(n,n))
        assert all(x.denominator==1 for x in A.entries())
        self.A=fmpz_mat(n,n,[int(x) for x in A.entries()])
        assert self.A.charpoly()==self.X.polynomial(cross=True)[0]
        return self
