"""Quantum multiplication by the anticanonical divisor from a list of fan rays."""
from collections import Counter
from functools import cache
from math import gcd, lcm, prod

from flint import fmpq, fmpz_mat, fmpz_poly


def ray_dot(x,y):
    return sum(a*b for a,b in zip(x,y))


class Fan:
    def __init__(self, data):
        d, self.key, B, P = data
        self.d, self.B = d, B
        self.m = m = len(B)
        self.n = n = len(P)
        assert len({tuple(b) for b in B}) == m and min(m,n)>d
        assert all(len(x)==d for x in B+P)
        M = sorted(tuple(-x for x in p) for p in P)
        assert len(set(M))==n
        self.M = M
        self.faces = faces = []
        self.basis = basis = []
        self.lin = lin = []
        self.slack = slack = []
        self.maps = maps = []
        self.mask = mask = [0]*m
        ridges = Counter()
        rays = fmpz_mat(B)
        heights = (fmpz_mat(M)*rays.transpose()).tolist()
        invariant = []
        for i, vals in enumerate(heights):
            row = tuple(1-int(a) for a in vals)
            slack.append(row)
            assert min(row)==0 and len(row)==m
            facet = tuple(j for j,s in enumerate(row) if s==0)
            assert len(facet)==d
            faces.append(facet)
            for k,j in enumerate(facet):
                ridges[facet[:k]+facet[k+1:]] += 1
                mask[j] |= 1 << i
            A = fmpz_mat([B[j] for j in facet])
            assert abs(A.det())==1
            D = A.inv(integer=True)
            if (A*D)[0,0]==-1:
                D = -D
            assert A*D == fmpz_mat([[int(k==l) for k in range(d)] for l in range(d)])
            # Columns are the dual basis. Lexicographic order on M.
            U = D.transpose().tolist()
            I = tuple(j for j,u in zip(facet,U) if next(x for x in u if x)>0)
            basis.append(I)
            L = [tuple(map(int,t)) for t in (rays*D).tolist()]
            maps.append(L)
            lin.append({j: [(k,-L[k][a]) for k in range(m) if k!=j and L[k][a]]
                        for a,j in enumerate(facet)})
            invariant.append(tuple(sorted(row)))
        assert all(mask) and all(k==2 for k in ridges.values())
        assert len(set(faces))==n and len(set(basis))==n
        self.signature = tuple(sorted(invariant))
        self.index = gcd(*slack[0])
        assert self.index>0 and all(gcd(*s)==self.index for s in slack)
        for i,I in enumerate(basis):
            assert self.first(I)==i

    def first(self,x):
        h = (1 << self.n)-1
        for j in x:
            h &= self.mask[j]
        return (h & -h).bit_length()-1

    def matrix(self,weights=None, reverse=False, *, boundary=None, symbolic=False, slope=1):
        """Return denominator times Euler matrix and positive common denominator."""
        if symbolic:
            assert boundary is not None and weights is None
        W = None if weights is None else tuple(fmpq(x) for x in weights)
        if W is not None:
            assert len(W)==self.m and min(W)>0
        if boundary is not None:
            assert len(boundary)==self.m
            for F,L in zip(self.faces,self.maps):
                assert all(boundary[j]>=sum(a*boundary[i] for i,a in zip(F,row))
                           for j,row in enumerate(L))
        basis, lin = self.basis, self.lin

        @cache
        def reduce(x):
            i = self.first(x)
            if i < 0:
                # Use the cone whose height is largest on the exponent.
                h = min(range(self.n),key=lambda j:sum(self.slack[j][k] for k in x))
                L = self.maps[h]
                powers = [sum(L[k][a] for k in x) for a in range(self.d)]
                assert min(powers)>=0
                y = tuple(k for k,s in zip(self.faces[h],powers) for _ in range(s))
                assert len(y)<len(x) and (len(y)-len(x))%self.index==0
                if boundary is not None:
                    exponent = sum(boundary[k] for k in x)-sum(boundary[k] for k in y)
                    assert exponent>=0
                    if symbolic:
                        return tuple((j,a.left_shift(exponent)) for j,a in reduce(y))
                    if exponent>0:
                        return ()
                r = reduce(y)
                if W is None:
                    return r
                c = prod((W[k] for k in x),start=fmpq(1))/prod((W[k] for k in y),start=fmpq(1))
                return tuple((j,c*a) for j,a in r)
            if x==basis[i]:
                return ((i,fmpz_poly([1]) if symbolic else 1),)
            left = list(x)
            for k in basis[i]:
                left.remove(k)
            j = left[-1] if reverse else left[0]
            a = x.index(j)
            y = x[:a]+x[a+1:]
            return linear(y, lin[i][j])

        def linear(x, terms):
            r = {}
            for k,c in terms:
                for j,a in reduce(tuple(sorted((*x,k)))):
                    r[j] = r.get(j,0)+a*c
            return tuple((j,a) for j,a in r.items() if a)

        cols = []
        for j,x in enumerate(basis):
            if reverse:
                col = linear(x, [(k,1) for k in range(self.m)])
            else:
                col = linear(x, [(k,c) for k,c in enumerate(self.slack[j]) if c])
            cols.append(col)
        if symbolic:
            degree = max(a.degree() for col in cols for i,a in col)
            out = [fmpz_mat(self.n,self.n) for _ in range(degree+1)]
            for j,col in enumerate(cols):
                for i,a in col:
                    assert a.degree()<=slope*(len(basis[j])+1-len(basis[i]))
                    for k,c in enumerate(a.coeffs()):
                        out[k][i,j] = c
            reduce.cache_clear()
            return out
        den = 1 if W is None else lcm(*(int(a.denominator) for col in cols for _,a in col))
        A = fmpz_mat(self.n,self.n)
        for j,col in enumerate(cols):
            for i,a in col:
                assert (len(basis[j])+1-len(basis[i]))%self.index==0
                assert int(den*a)==den*a
                A[i,j] = int(den*a)
        reduce.cache_clear()
        return A, den

    def polynomial(self,weights=None, cross=False):
        A,den = self.matrix(weights)
        if cross:
            R,b = self.matrix(weights, reverse=True)
            assert A*b==R*den
        p = A.charpoly()
        assert p[self.n]==1 and all(not p[j] for j in range(self.n)
                                    if (self.n-j)%self.index)
        return p,den
