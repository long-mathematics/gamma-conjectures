"""Check common coordinate flags using integral Weyl characters and Euler pairings.
Run python verify_svk.py (Python 3, SymPy, assertions enabled).
"""
from itertools import combinations
from svk import SVK, S, minus

def choices(r):
    return [d for k in range(1,r+1) for d in combinations(range(1,r+1),k)]
def h(n,j):
    return tuple(int(j==i) for i in range(1,n+1))
def scale(a,v):
    return tuple(a*x for x in v)
def line(j):
    return {j:1}
def shift(L,v):
    return [{tuple(x+y for x,y in zip(w,v)):a for w,a in z.items()} for z in L]
def window(L,i,lo,hi):
    n=len(next(iter(L[0])))
    return [X for k in range(lo,hi+1) for X in shift(L,scale(k,h(n,i)))]
def word(M,p):
    # Order original column labels to agree with the flag of the rows read in order p.
    left=set(range(len(p)))
    ans=[]
    for k,i in enumerate(p):
        cand=[j for j in left if M[i,j] and all(not M[y,j] for y in p[k+1:])]
        assert len(cand)==1
        j=cand[0]
        assert abs(M[i,j])==1
        ans.append(j);left.remove(j)
    assert M[p,ans].is_upper
    return ans
def bubbles(labels,tgt):
    labels=labels.copy()
    w=[]
    for k,v in enumerate(tgt):
        i=labels.index(v)
        while i>k:
            w.append(i)
            labels[i],labels[i-1]=labels[i-1],labels[i]
            i-=1
    assert labels==tgt
    return w
def move(B,H,moves):
    for i in moves:
        x,y=B[:,abs(i)-1],B[:,abs(i)]
        c=(x.T*H*y)[0]
        X,Y=(y,x-c*y) if i>0 else (y-c*x,x)
        B[:,abs(i)-1]=X;B[:,abs(i)]=Y
    return B
def certify(A,P,labs,B):
    assert sorted(P)==list(range(A.N))
    I=[i for i in range(A.n) if i+1 not in labs]
    rows=A.selected(I)[::-1]
    other=list(set(range(A.N))-set(rows))
    assert not any(B[other,:])
    M=B[rows,:]
    k=len(rows)
    assert M.cols==k
    H=A.g[rows,rows]
    G=M.T*H*M
    assert G.is_upper and all(c==1 for c in G.diagonal())
    p=[rows.index(i) for i in P if i in rows]
    target=word(M,p)
    start=list(range(k))
    w=bubbles(start,p)
    z=bubbles(start,target)
    # Both permutations after sorting have the same ordered classes up to signs.
    x=move(S.eye(k),H,w)
    y=move(M.copy(),H,z)
    assert all(x[:,i] in [y[:,i],-y[:,i]] for i in range(k))
    # Move across the common flag and undo the second sorting.
    T=move(x,H,[-j for j in reversed(z)])
    assert all(T[:,i] in [M[:,i],-M[:,i]] for i in range(k))
    print(A.name,''.join(map(str,labs)), 'rank', k,'crossings',len(w),len(z))
    print('   geometric permutation (one-based)', *[j+1 for j in target])
    return M,target
def C3():
    A=SVK('C3')
    A.check()
    P=[0,38,17,25,41,42,44,45,46,47,2,4,10,13,29,31,33,35,39,40,
       1,8,20,36,15,19,37,11,21,23,43,7,24,28,3,27,12,26,34,22,30,14,6,32,9,16,18,5]
    O=line((0,0,0))
    U2={(1,0,0):1,(-1,1,0):1}
    S2={(2,0,0):1,(0,1,0):1,(-2,2,0):1}
    U3={**U2,(0,-1,1):1}
    p=window([O],1,-4,1)
    ig=window([O,U2,S2],2,-2,-1)+window([O,U2],2,0,2)
    lg=window([O,U3],3,-3,0)
    inc=window(ig,1,-1,0)
    Y={(1,):p,(2,):ig,(3,):lg,(1,2):inc,(1,3):window(lg,1,-1,1),
       (2,3):window(ig,3,-1,0),(1,2,3):window(inc,3,-1,0)}
    for L in choices(3):
        certify(A,P,L,A.CX(Y[L]))
def G2():
    A=SVK('G2')
    A.check()
    P=[0,1,9,5,4,8,3,7,6,2,10,11]
    B=A.CX
    t=B([{(x+1,y):c for (x,y),c in f.items()} for f in A.t])*A.x
    v=B([{(x,y+1):c for (x,y),c in f.items()} for f in A.t])*A.x
    O=S.eye(12)[:,0]
    spin=(S.eye(12)+t).inv()*(8*O)
    quad=S.Matrix.hstack(t**(-2)*O,t**(-1)*O,spin,O,t*O,t**2*O)
    _,z=certify(A,P,(1,),quad)
    assert z==[3,4,1,2,5,0]
    Y=B([x for a in (-1,0,1) for x in [line((0,a)),{(1,a):1,(-1,a+1):1}]])
    Y=move(Y,A.g,[-5])
    _,z=certify(A,P,(2,),Y)
    assert z==[2,3,1,4,5,0]
    prev=v*S.Matrix.hstack(t**(-3)*O,t**(-2)*O,t**(-1)*O,spin,O,t*O)
    _,z=certify(A,P,(1,2),quad.row_join(prev))
    assert z==[3,4,1,2,5,0,8,7,9,10,6,11]
if __name__=='__main__':
    if not __debug__:raise RuntimeError("Assertions must be enabled")
    G2()
    C3()
