"""Assemble the analytic endpoints and isolate the integral seed columns."""
import json
from pathlib import Path
from flint import acb, acb_mat, arb, ctx, fmpz_mat
from geometry import Space
from spectrum import cis
from reference import evaluation,frame,status,sparse
from infinity import infinity,load,save,power_sum
from rays import columns,angles


def matrix(N,columns):
    z=fmpz_mat(N,len(columns))
    for j,col in enumerate(columns):
        for a,t in col.items():
            i=int(a)-1
            assert 0<=i<N and a==str(i+1) and type(t) is int and t!=0
            z[i,j]=t
    return z


def isolate(A,tol=arb('1e-16')):
    dat=[]
    for z in A.entries():
        n=z.unique_fmpz()
        assert n is not None and abs(z-n)<tol,z
        dat.append(n)
    return fmpz_mat(A.nrows(),A.ncols(),dat)


def extract(X,G,g,p,Y):
    N=X.hdim
    endpoint=384*cis(angles(X)[1])
    Z=Y*endpoint-acb_mat(X.A)*Y
    right=acb_mat([[Z[i,j] for j in range(Y.ncols())] for i in X.dual])
    values=acb_mat(G.inv(integer=True))*(g.transpose()*(p.transpose()*right))
    status('maximal error log2',float(max(z.rad() for z in values.entries()).log()/arb(2).log()))
    M=isolate(values)
    cols=[]
    for row in M.transpose().tolist():
        if next(x for x in row if x)<0:row=[-x for x in row]
        cols.append(row)
    V=fmpz_mat(cols).transpose()
    U=V.transpose()*G*V
    assert U.is_upper_triangular() and all(U[i,i]==1 for i in range(U.nrows()))
    return V


def restore(X,folder):
    n,k=X.n,X.k
    record=json.loads((folder/f'ref{n}-{k}.json').read_text())
    return [matrix(X.hdim,record[j]) for j in ('euler','twist','moments')]


if __name__=='__main__':
    import sys
    if not __debug__:raise SystemExit('Enable assertions.')
    folder=Path(sys.argv[1])
    ctx.prec=920
    for arg in sys.argv[3:]:
        n,k=map(int,arg.split(','))
        X=Space(n,k)
        G,L,C=restore(X,folder)
        name=folder/f'g{n}-{k}.arb'
        if sys.argv[2]=='frame':
            E,D,q=evaluation(X)
            g=frame(X,E,D,q,C)
            save(g,name)
            status('frame',n,k)
        else:
            g=load(X,name)
            p=load(X,folder/f'p{n}-{k}.arb')
            Y=columns(X,folder/f'{n}-{k}')
            status('columns',n,k)
            V=extract(X,G,g,p,Y)
            out=sparse(V)
            if n==6:
                ref=Path(__file__).resolve().parents[1]/'rank-six'/f'ig{k}.json'
                assert out==json.loads(ref.read_text())['seed']
                status('matches earlier seeds')
            (folder/f'seed{n}-{k}.json').write_text(json.dumps(out))
            status('seeds',n,k,len(out),sum(map(len,out)))
