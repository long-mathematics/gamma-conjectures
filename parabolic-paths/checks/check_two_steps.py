"""Simultaneous connections from a full-flag reference in types A2,C2,A3,B3,C3.
One-based column permutations. Ambient Weyl labels start at 0.
Run from this directory, with assertions enabled. See check_og27.py
for the independent proof of the signed 116-step word.
"""
from verify_svk import SVK, line, scale, shift, window, bubbles, move
from check_og27 import bases
from collections import Counter
from itertools import product
import sympy as S

order={
  **{'A'+j:[1,2,3,4,5,6,7,9,8,10,11,12] for j in ['12','13','23']},
  'B12':[ *range(1,16),17,18,19,16,*range(20,25)],
  'B13':[1,2,3,4,5,6,7,8,10,13,19,9,11,14,20,21,15,22,12,16,17,18,23,24],
  'B23':[1,2,3,4,5,6,7,8,9,10,11,13,17,18,12,14,19,20,22,15,16,21,23,24],
  'C12':[1,2,3,4,5,6,7,8,9,19,14,20,10,12,21,13,11,15,16,17,22,23,18,24],
  'C13':[1,2,3,4,5,6,7,13,8,9,14,15,16,19,17,20,18,10,12,21,11,22,23,24],
  'C23':[1,2,3,4,5,6,7,8,9,10,11,17,12,18,19,14,16,20,13,15,21,22,23,24]}
order['A2full']=list(range(1,7))
order['C2full']=list(range(1,9))
order['A3full']=order['A12']+[13,14,15,17,16,18,19,20,21,22,23,24]
order['B3full']=order['B13']+[25,26,31,32,33,34,28,35,37,27,29,36,38,39,40,30,41,42,43,44,45,46,47,48]
order['C3full']=order['C12']+[25,31,26,27,32,33,34,37,35,38,36,28,30,39,29,40,41,42,43,44,45,46,47,48]
braid=[-18, -17, -19, -18, -20, -16, -19, -21, 12, -15, -20, 13, 11, -14, 15, -13, 10, -17, -16, -12, 17, 9, 13, -18, -11, 6, -19, 12, -10, -5, -7, 14, 15, -14, -6, -17, 11, 8, -21, -16, -22, 7, -9, 17, -21, -8, -13, 10, 4, -14, 9, -15, 3, 11, -5, 18, -14, 12, 4, -20, -13, 14, 11, -16, -21, -10, 6, -11, -12, -11, -2, -13, 5, -12, 15, -7, 6, -17, -3, 14, -20, -16, 8, 13, 7, -15, -4, -10, 17, -5, -14, 6, -9, 10, -8, 9, -11, 10, 19, 12, 11, -7, 18, -8, -13, -17, -9, -16, 12, -10, -15, -11, -14, 13, -12, 17]
def wt(x,y,z):return ((x-y)//2,(y-z)//2,z)
O=line((0,0,0))
S1={wt(-1,y,z):1 for y,z in product([-1,1],repeat=2)}
S2={wt(1,1,z):1 for z in [-1,1]}
U2={(1,0,0):1,(-1,1,0):1}
U3={**U2,(0,-1,1):1} # C3
D={**U2,(0,-1,2):1,**O} # B3
Sp={scale(-1,u):1 for u in D}
Sm=shift([D],(0,0,-1))[0]
def mul(A,B):
    C=Counter()
    for x,a in A.items():
        for y,b in B.items():C[tuple(i+j for i,j in zip(x,y))]+=a*b
    return C

def raw(A,J,H,key):
    def M(L):
        T=A.CX(L)
        assert not any(T[list(set(range(A.N))-set(J)),:])
        return T[J,:]
    if key=='A2full':
        return M([line((i-j,j)) for j,L in enumerate([[0,1,-1],[1,0,2]]) for i in L])
    if key=='C2full':
        return M([line((i-j,j)) for j in [0,1] for i in [0,1,-1,2]])
    if key=='C3full':
        return M([line((i-j,j-k,k)) for k in [0,1] for j in [0,1,-1,2] for i in [0,1,-1,2,-2,3]])
    if key=='A3full':
        letters=[[(0,[0,1,-1,2]),(1,[0,1,-1,2]),(-1,[0,-1,1,-2])],
                 [(1,[1,0,2,-1]),(0,[0,1,-1,2]),(2,[1,2,0,3])]]
        return M([line((i-j,j-k,k)) for k,block in enumerate(letters) for j,L in block for i in L])
    if key=='B3full':
        base={0:[0,1,-1,None,2,-2],1:[0,-1,None,1,-2,2],-1:[1,0,None,2,-1,3],
              2:[-1,0,-2,None,1,-3],-2:[1,2,0,None,3,-1]}
        return M([mul(line((-k,k,j)),S1 if i is None else line((i,0,0)))
                  for k,W in enumerate([[0,1,-1,2],[-1,0,-2,1]]) for j in W for i in base[j]])
    if key.startswith("A"):
        L=[]
        for j in [0,1,-1]:
            pos=(j<=0 if key=='A13' else j>=0)
            for i in ([0,1,-1,2] if pos else [0,-1,1,-2]):
                r=(i,0,j) if key=='A13' else (i-j,j,0)
                L.append(line(r[::-1] if key=='A23' else r))
        return M(L)
    if key=='B12':
        T=window([O,U2,S2],2,0,3)
        c=M(T+shift(T,(1,0,0)))
        V,G=bases()
        assert c.T*H*c==G and len(braid)==116
        return c*move(V,G,braid)
    if key=='B13':
        D1=[[0,1,-1,None,2,-2],[0,-1,None,1,-2,2],[1,0,None,2,-1,3],[-1,0,-2,None,1,-3]]
        return M([mul(line((0,0,j)),S1 if i is None else line((i,0,0)))
                  for j,L in zip([0,1,-1,2],D1) for i in L])
    if key=='B23':
        D2=[[0,1,-1,Sp,Sm,2,-2,3],[1,0,2,Sp,Sm,-1,3,-2],[-1,0,-2,Sp,Sm,1,-3,2]]
        return M([mul(line((0,j,-2*j)),i if isinstance(i,dict) else line((0,0,i)))
                  for j,L in zip([0,1,-1],D2) for i in L])
    line6=[line((i,0,0)) for i in [0,1,-1,2,-2,3]]
    if key=='C12':return M([mul(line((-j,j,0)),v) for j in [0,1,-1,2] for v in line6])
    if key=='C13':
        Sneg={(1,-1,0):1,(0,1,-1):1}
        return M([mul(b,v) for b in (O,Sneg,line((-1,0,1)),line((1,0,-1))) for v in line6])
    assert key=='C23'
    def block(j):
        a=1 if j>=0 else -1
        lab=[(0,O),(0,U3),(a,O),(a,U3)]
        if j:lab[1],lab[2]=lab[2],lab[1]
        L=[shift([v],(0,j,i-j))[0] for i,v in lab]
        B=M(L+shift(L,(0,0,2)))
        G=B.T*H*B
        assert G[4:,:4]==S.zeros(4) and G.det()==1 and G[4:,4:].det()==1
        # Orthogonal to the four fastest opposite-sector columns in reverse order.
        return B[:,:4].row_join(B[:,4:]*G[4:,4:].inv()[:,::-1])
    return S.Matrix.hstack(*[block(j) for j in [0,1,-1]])

def verify(A,key):
    retained=set(range(A.n)) if key.endswith('full') else {int(i)-1 for i in key[1:]}
    J=A.selected(sorted(set(range(A.n))-retained))[::-1]
    H=A.g[J,J]
    n=len(J)
    V=raw(A,J,H,key)
    for i in range(n):
        for j in range(i):
            V[:,i]-=V[:,j]*(V[:,i].T*H*V[:,j])[0]
    G=V.T*H*V
    assert all(a.is_Integer for a in V) and abs(V.det())==1
    assert G.is_upper and G.diagonal()==S.ones(1,n)
    badrows=[]
    for mask in range(1,1<<A.n):
        I={i for i in range(A.n) if mask>>i&1}
        if I < retained:
            sub=A.selected(sorted(set(range(A.n))-I))
            badrows.append([i for i,r in enumerate(J) if r not in sub])
    assert len(badrows)==2**len(retained)-2
    seen=set()
    def check(indices):
        ids=tuple(sorted(indices))
        if ids in seen:return
        seen.add(ids)
        for bad in badrows:
            K=V[bad,list(ids)].nullspace()
            if not K:continue
            T=S.Matrix.hstack(*K)
            # RREF nullspace generators have identity rows at the free variables.
            assert all(t.is_Integer for t in T)
            assert set(map(tuple,S.eye(T.cols).tolist()))<=set(map(tuple,T.tolist()))
            assert (T.T*G[list(ids),list(ids)]*T).det()==1
    base=list(range(n))
    for i in range(1,n+1):check(base[:i])
    if key=='B23':
        for i in (3,11,19):
            assert G[i,i+1]==0
            check(base[:i]+[i+1])
    target=[i-1 for i in order[key]]
    word=bubbles(base,target)
    cur=base.copy()
    for i in word:
        cur[i-1],cur[i]=cur[i],cur[i-1]
        check(cur[:i])
    assert cur==target
    chosen=[]
    for i in target:
        add=[j for j,v in enumerate(V[:,i]) if v and j not in chosen]
        assert len(add)==1 and abs(V[add[0],i])==1
        chosen.append(add[0])
    assert V[chosen,target].is_upper
    # Verify the full sequence in the complete flag Euler lattice.
    ambient=sorted(range(A.N),reverse=True)
    p=[J[i] for i in chosen]
    first=bubbles(ambient,p+[j for j in ambient if j not in J])
    R=move(S.eye(A.N)[:,ambient],A.g,first)
    assert not any(R[list(set(range(A.N))-set(J)),:n])
    X=R[J,:n]
    Y=move(V.copy(),H,word)
    assert all(X[:,j] in [Y[:,j],-Y[:,j]] for j in base)
    W=move(R,A.g,[-i for i in reversed(word)])
    assert all(W[J,j] in [V[:,j],-V[:,j]] for j in base)
    print(key,'initial moves',len(first),'restoring moves',len(word),'prefix subsets checked',len(seen))
    print('  rows',*p)
    print('  inverse sorting word',*[-i for i in reversed(word)])
def max_tests(A):
    from verify_svk import h,certify
    O=line((0,)*A.n)
    for k in range(1,A.n+1):
        if k!=2:
            E=window([O],k,0,3)
            p=[0,1,4,5] if A.n==2 else ([0,1,6,14] if k==1 else [0,3,7,10])
        elif A.n==3:
            U={(1,0,0):1,(-1,1,0):1}
            S2={(2,0,0):1,(0,1,0):1,(-2,2,0):1}
            E=[O,U,line((0,1,0)),S2,shift([U],(0,1,0))[0],line((0,2,0))]
            p=[0,4,2,18,8,11]
        else:
            U={(1,0):1,(-1,1):1}
            E=[shift([U],(0,-1))[0],O,line((0,1)),line((0,2))]
            p=[3,0,2,6]
        _,q=certify(A,p+[j for j in range(A.N) if j not in p],[k],A.CX(E))
        assert q==list(range(len(E)))

if __name__=='__main__':
    if not __debug__:raise RuntimeError("Enable assertions")
    for name in ('A3','C2'):
        A=SVK(name);A.check();max_tests(A)
    for typ in ('A','C'):
        A=SVK(typ+'2');A.check();verify(A,typ+'2full')
        if typ=='A':
            for k in (1,2):
                J=A.selected([2-k])[::-1]
                T=A.CX(window([line((0,0))],k,0,2))
                assert T[J,:]==S.Matrix([[0,0,1],[0,-1,-3],[1,3,6]])
                assert not any(T[list(set(range(6))-set(J)),:])
    for typ in ('A','B','C'):
        A=SVK(typ+'3')
        A.classes()
        for x in ('12','13','23'):verify(A,typ+x)
        verify(A,typ+'3full')

