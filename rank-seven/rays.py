"""Create certified segment endpoints, transport, and undo the grading transform."""
import argparse
import os
from pathlib import Path
from subprocess import run
from time import monotonic
from flint import acb, acb_mat, arb, ctx
from geometry import Space
from spectrum import cis, setup


# Exact angles in 1/100000 radians.
choices={(6,3):(0,26350),(7,3):(8903,11279),(7,4):(25260,22667),
         (7,5):(10191,35862),(7,6):(29943,52131)}


def angles(X):
    if hasattr(X, "sector_angles"):
        return X.sector_angles()
    c,p=choices[X.n,X.k]
    return arb(c)/100000,arb(p)/100000


def encode(z):
    assert z.is_finite()
    def real(a):
        return ' '.join(format(int(t),'x') for t in (*a.mid().man_exp(),*a.rad().man_exp()))+'\n'
    return real(z.real)+real(z.imag)


def decode(f):
    def real():
        a,b,c,d=(int(x,16) for x in f.readline().split())
        assert c>=0
        return arb((a,b),(c,d))
    return acb(real(),real())


def path(U, phase, index, factor=.34):
    d=cis(phase)
    z=U[index]
    points=[]
    shift = 110 if all(abs(u)<50 for u in U) else 190
    assert all(abs(u)<shift/2 for u in U)
    for end in (z+shift*d,384*d):
        while True:
            dist=min(float(abs(z-u)) for j,u in enumerate(U) if points or j!=index)
            h=end-z
            ratio=dist*factor/float(abs(h))
            assert ratio>0
            if ratio>=1:
                z=end
                points.append(z)
                break
            z+=h*ratio
            points.append(z)
            assert len(points)<1000
    return points


def prepare(X,folder,prec,order,limit=0,only=None):
    ctx.prec=prec+500
    center,phase=angles(X)
    U,S,C,omega,gap=setup(X,center,phase)
    N,r,b=X.hdim,X.r,(X.dim+1)//2
    s=X.profile()[0].degree()
    print('sector',X.n,X.k,prec,order,'gap',float(gap),flush=True)
    counts={}
    for i in range(s):
        pts=path(U,phase,i)
        with (folder/f'path{i}').open('w') as f:
            print(len(pts),file=f)
            f.writelines(map(encode,pts))
        counts[i]=len(pts)
    jobs=sorted(counts,key=lambda i:-counts[i])
    if limit:
        jobs=jobs[:limit]
    if only is not None:
        jobs=[i for i in jobs if i in only]
    print('steps',counts,'jobs',jobs,flush=True)
    with (folder/'model').open('w') as f:
        chain = [r*s,r*s+1] if hasattr(X, "chain") else []
        print(N,r,s,b,prec,order,*chain,file=f)
        print(*map(len,X.blocks),file=f)
        f.writelines(map(encode,U))
        f.writelines(map(encode,omega))
        for mat in C:
            f.writelines(map(encode,mat.entries()))
        print(len(jobs),*jobs,file=f)
    return jobs


def columns(X,folder,indices=None):
    center,phase=angles(X)
    U,S,C,omega,gap=setup(X,center,phase)
    N,r=X.hdim,X.r
    s=X.profile()[0].degree()
    if indices is None:
        indices=list(range(s))
    cols=[]
    for i in indices:
        with (folder/f'out{i}').open() as f:
            val=[decode(f) for _ in range(N)]
            assert not f.read().strip()
        a=[None]*N
        off=r*s
        for j,block in enumerate(S):
            row=[sum(omega[-j*l%r]*val[l*s+t] for l in range(r)) for t in range(s)]
            row+=val[off:off+block.ncols()-s]
            off+=block.ncols()-s
            out=(block*acb_mat(len(row),1,row)).entries()
            for q,z in zip(X.blocks[j],out):
                a[q]=z
        assert off==N
        cols.append(a)
    return acb_mat(cols).transpose()


def execute(exe,folder,workers):
    run([str(exe),str(folder/'model'),str(folder/'path'),str(folder/'out')],check=True,
        env=dict(os.environ,OMP_NUM_THREADS=str(workers)))


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    ap=argparse.ArgumentParser()
    ap.add_argument('exe',type=Path)
    ap.add_argument('folder',type=Path)
    ap.add_argument('n',type=int)
    ap.add_argument('k',type=int)
    ap.add_argument('prec',type=int)
    ap.add_argument('order',type=int)
    ap.add_argument('workers',type=int)
    ap.add_argument('--limit',type=int,default=0)
    ap.add_argument('--only',type=int,nargs='+')
    args=ap.parse_args()
    args.folder.mkdir(exist_ok=True,parents=True)
    X=Space(args.n,args.k)
    t0=monotonic()
    prepare(X,args.folder,args.prec,args.order,args.limit,args.only)
    print('prepared',round(monotonic()-t0,2),flush=True)
    execute(args.exe.resolve(),args.folder,args.workers)
