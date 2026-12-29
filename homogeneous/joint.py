"""Isolate the symmetric integral dyad for a multiple outgoing value."""
from pathlib import Path
from math import factorial
import json
import sys

from flint import acb, acb_mat, arb, ctx, fmpz_mat
from seeds import space, calibration, angles, isolate, cis, sparse, f, infinity
from spectrum import base_roots


def frame(X):
    P,m = X.profile()
    r,n = X.r,X.hdim
    Q = P//P.gcd(P.derivative())
    assert P.degree()==5 and Q.degree()==4 and m==4
    center,phase = angles(X)
    class Reduced:
        def profile(self):
            return Q,m
    Y = Reduced()
    Y.r = r
    poles,_ = base_roots(Y,center)
    d = cis(phase)
    poles.sort(key=lambda x:-float((x/d).imag))
    roots = [cis(2*j*arb.pi()/r) for j in range(r)]
    heights = sorted([(u*w/d).imag for u in poles for w in roots]+[arb(0)],key=float)
    gap = min((b-a for a,b in zip(heights,heights[1:])),key=float)
    assert gap>arb('1e-10') and all(abs(x)<50 for x in poles)

    B = X.Ar[0]
    for R in X.Ar[1:]:
        B = R*B
    assert B.charpoly()==P.left_shift(1)
    I = fmpz_mat(B.nrows(),B.nrows())
    for i in range(B.nrows()):
        I[i,i] = 1
    value = -(P//Q)[0]
    E,k = (B-I*value).nullspace()
    assert k==2
    E = fmpz_mat([[E[i,j] for i in range(E.nrows())] for j in range(2)]).lll()
    v = B
    for a in list(Q)[-2::-1]:
        v = v*B+B*a
    assert v.is_zero()
    data = []
    for u in poles:
        y = u**r
        if (y-value).contains(0):
            assert abs(y-value)<arb('1e-30')
            vectors = E.tolist()
        else:
            assert abs(y-value)>1
            z = acb(1)
            v = acb_mat(I)
            for a in list(Q)[-2:0:-1]:
                z = z*y+a
                v = acb_mat(B)*v+acb_mat(I)*z
            v = acb_mat(B)*v
            vectors = [[row[0] for row in v.tolist()]]
        block = []
        for col in vectors:
            w = acb_mat([[c] for c in col])
            vec = [None]*n
            for j in range(r):
                for i,x in zip(X.blocks[j],w.entries()):
                    vec[i] = x
                w = acb_mat(X.Ar[j])*w/u
            assert all((x-y).contains(0) for x,y in zip(w.entries(),col))
            # Scale by a real number only to improve conditioning.
            norm = max(abs(x).abs_upper() for x in vec)
            assert norm>0
            block.append([x/norm for x in vec])
        data.append((u,block))
    assert sum(len(y) for u,y in data)==5
    columns,U,groups = [],[],[]
    for w in roots:
        for u,block in data:
            indices = []
            for v in block:
                indices.append(len(U))
                columns.append([a/w**h for a,h in zip(v,X.h)])
                U.append(w*u)
            groups.append(indices)
    for j,R in enumerate(X.Ar):
        ker,k = R.nullspace()
        for t in range(k):
            col = [0]*n
            for i,a in zip(X.blocks[j],ker.tolist()):
                col[i] = a[t]
            s = max(map(abs,col))
            columns.append([acb(a)/s for a in col])
            U.append(acb(0))
    assert len(U)==n
    V = acb_mat(columns).transpose()
    assert (acb_mat(X.A)*V).overlaps(V*f.diag(U))
    C = V.solve(f.diag([a-arb(X.dim)/2 for a in X.h])*V)
    for group in groups:
        for i in group:
            for j in group:
                assert C[i,j].contains(0)
                C[i,j] = 0
    bound = max(sum(abs(x) for x in row) for row in C.tolist())
    return V,U,C,groups[:len(data)],gap,bound


def propagate(U,C,group,i,d,b,steps):
    n = len(U)
    v = acb_mat(n,1)
    v[i,0] = 1
    z = U[i]
    count = 0
    for end in (z+120*d,384*d):
        while True:
            first = not count
            dist = min(float(abs(z-u)) for j,u in enumerate(U)
                       if not first or j not in group)
            step = end-z
            last = abs(complex(step))<=dist*.36
            if not last:
                scale = dist*.36/abs(complex(step))
                assert 0<scale<1
                step *= scale
            q = [step/(z-u) if not first or j not in group else acb(0)
                 for j,u in enumerate(U)]
            assert all(abs(x)<arb('0.37') for x in q)
            count += 1
            X = W = v
            for k in range(1,steps+1):
                m = k+b*first
                w = X*(b+1-m)-C*X
                X = acb_mat(n,1,[a*t/m for a,t in zip(q,w.entries())])
                if first:
                    for j in group:
                        X[j,0] = -sum(C[j,l]*X[l,0] for l in range(n))/k
                W = W+X
            W = f.inflate(W,f.maxabs(X))
            v = W*(step**b/factorial(b)) if first else W
            if last:
                z = end
                break
            z += step
    return v,count


def factor(M,G,r):
    """Factor M=U U^t on its saturated image using the Euler pairing."""
    assert M==M.transpose() and M.rank()==r and M*G*M==M
    H = fmpz_mat([row for row in M.hnf().tolist() if any(row)]).transpose()
    assert H.ncols()==r and r in (1,2)
    if r==2:
        # Gauss reduction for the induced positive definite integral form.
        for _ in range(200):
            L = H.transpose()*G*H
            assert L==L.transpose() and L.det()==1 and L[0,0]>0
            if L[1,1]<L[0,0]:
                H = H*fmpz_mat([[0,1],[1,0]])
            elif 2*abs(L[0,1])>L[0,0]:
                q = (2*L[0,1]+L[0,0])//(2*L[0,0])
                H = H*fmpz_mat([[1,-q],[0,1]])
            else:
                break
    E = H.transpose()*G*H
    assert all(E[i,j]==int(i==j) for i in range(r) for j in range(r))
    assert H*H.transpose()==M
    return H


def run(folder,bits=1120,order=650):
    ctx.prec = bits
    X = space('B66')
    n = X.hdim
    b = (X.dim+1)//2
    V,U,C,groups,gap,bound = frame(X)
    assert gap>arb("0.204") and bound<104 and order>b and bound<order and arb('0.37')*(1+bound/order)<arb('0.5')
    print('B6P6',n,'groups',list(map(len,groups)),'gap >',204,'/ 1000','norm <',104,flush=True)
    G,g = calibration(X,folder)
    phase = angles(X)[1]
    d = cis(phase)
    endpoint = 384*d
    p = infinity(X,phase)
    pairing = acb_mat(G.inv(integer=True))*(p*g).transpose()
    out = []
    for group in groups:
        seeds = acb_mat([[V[i,j] for j in group] for i in range(n)])
        gram = seeds.transpose()*acb_mat([seeds.tolist()[i] for i in X.dual])
        vectors = []
        for i in group:
            v,count = propagate(U,C,group,i,d,b,order)
            Y = V*v
            Z = Y*endpoint-acb_mat(X.A)*Y
            values = pairing*acb_mat([[Z[j,0]] for j in X.dual])
            vectors.append(values.entries())
            print('column',i,'steps',count,flush=True)
        rows = acb_mat(vectors)
        S = rows.transpose()*gram.inv()*rows
        err = max(z.rad() for z in S.entries())
        print('rank',len(group),'log2 radius',float(err.log()/arb(2).log()),flush=True)
        M = isolate(S)
        H = factor(M,G,len(group))
        for col in H.transpose().tolist():
            if next(x for x in col if x)<0:
                col = [-x for x in col]
            out.append(col)
    D = fmpz_mat(out).transpose()
    (folder/'B6P6.seed').write_text(json.dumps(sparse(D),separators=(',',':')))
    print('Euler',D.transpose()*G*D)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit("Enable assertions.")
    run(Path(sys.argv[1]))
