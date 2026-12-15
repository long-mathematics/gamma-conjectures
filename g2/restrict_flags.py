"""Restrict signed adjacent exchanges to many saturated sublattices.

python restrict_flags.py input.json
python restrict_flags.py --test
An input example is in g2-input.json. All matrices are arrays of integer rows.
The input Euler form is in the initial semiorthonormal basis. U is given by
independent columns in this basis. The signed word uses one-based indices,
positive for R and negative for L. The answer requires a categorical start
on each quotient and a separately established identification at the end.
"""
import json,sys
import sympy as S

def kernel(D):
    """Integral kernel by repeated Bezout column operations."""
    K=S.eye(D.cols)
    for row in range(D.rows):
        A=D[row,:]*K
        if not any(A): continue
        for i in range(1,K.cols):
            a,b=A[0],A[i]
            if not b: continue
            x,y,d=S.gcdex(a,b)
            u,v=K[:,0],K[:,i]
            K[:,0]=u*x+v*y
            K[:,i]=-u*(b//d)+v*(a//d)
            A[0]=d
        K=K[:,1:]
    assert D*K==S.zeros(D.rows,K.cols)
    return K

def semi(A):
    return A.is_square and A.is_upper and all(i==1 for i in A.diagonal())

def advance(B,G,j):
    k=abs(j)-1
    if not 0<=k<B.cols-1: raise ValueError('invalid adjacent exchange')
    u,v=B[:,k],B[:,k+1]
    c=(u.T*G*v)[0]
    x,y=(v,u-c*v) if j>0 else (v-c*u,u)
    B[:,k]=x
    B[:,k+1]=y

def induced(D,H):
    """D expresses the fixed sublattice basis in the current ambient basis."""
    r=D.cols
    L=S.zeros(r,0)
    pivots=[]
    for i in range(1,D.rows+1):
        V=kernel(D[i:,:])
        if V.cols==len(pivots):continue
        pivots.append(i)
        gram=V.T*H*V
        det=gram.det()
        if det!=1:return None,dict(position=i,rank=V.cols,determinant=int(det))
        # Left-orthogonal complement of previous prefix inside this prefix.
        u=V*kernel((V.T*H*L).T)
        assert u.cols==1 and (u.T*H*u)[0]==1
        L=L.row_join(u)
        assert semi(L.T*H*L)
        if len(pivots)==r:break
    assert len(pivots)==r
    return L,pivots

def rank_two_exponent(x,y,c):
    """Return h such that T^h(1,0) = +/- (x,y), allowing signed c."""
    if x*x+c*x*y+y*y!=1:raise ValueError("Pair has wrong Euler norm")
    if abs(c)<2:
        a,b=1,0
        for n in range(6):
            if (x,y) in [(a,b),(-a,-b)]:return n
            a,b=-b,a+c*b
        raise ArithmeticError
    n=0
    while x and y:
        old=max(abs(x),abs(y))
        if abs(x)>abs(y):
            x,y=-y,x+c*y
            n-=1
        else:
            x,y=c*x+y,-x
            n+=1
        assert max(abs(x),abs(y))<old
    return n+int(not x)

def audit(G,word,U):
    if not semi(G) or U.rows!=G.rows or not U.cols:raise ValueError("Bad dimensions or Gram matrix")
    if not all(v.is_Integer for v in list(G)+list(U)):raise ValueError("Non-integral data")
    H=U.T*G*U
    if H.det()!=1:raise ValueError("Restricted lattice must have determinant +1")
    B=S.eye(G.cols)
    D=U.copy()
    out={"ambient_steps":len(word),"restricted_word":[],"changes":[]}
    previous=None
    for step,j in enumerate([0]+word):
        if step:
            advance(B,G,j)
            D=B.inv()*U
        L,piv=induced(D,H)
        if L is None:
            out.update(status="determinant test inconclusive",step=step,obstruction=piv)
            return out
        distance=sum(p-k for k,p in enumerate(piv,1))
        if not step:
            out.update(initial_pivots=piv,distance=distance,
                       initial_adapted_columns_as_matrix=[[int(x) for x in row] for row in L.tolist()])
        else:
            Z=previous.inv()*L
            changes=[k for k in range(1,U.cols) if any(Z[k:,:k])]
            assert len(changes)<=1
            assert abs(old_dist-distance)<=1 and (not changes or old_dist==distance)
            if changes:
                k=changes[0]
                c=(previous.T*H*previous)[k-1,k]
                h=int(rank_two_exponent(Z[k-1,k-1],Z[k,k-1],c))
                out["changes"].append([step,k,h])
                out["restricted_word"] += [k if h>0 else -k]*abs(h)
                for _ in range(abs(h)): advance(previous,H,k if h>0 else -k)
            signs=previous.inv()*L
            assert signs.is_diagonal() and all(abs(x)==1 for x in signs.diagonal())
        previous=L
        old_dist=distance
    out.update(final_pivots=piv,status="reaches first block" if distance==0 else "valid restriction, endpoint not first block")
    return out

def test():
    count=0
    for c in range(-15,16):
        for x in range(-50,51):
            for y in range(-50,51):
                if x*x+c*x*y+y*y!=1:continue
                n=rank_two_exponent(x,y,c)
                t=S.Matrix([[0,-1],[1,c]])**n
                assert t[:,0] in [S.Matrix([x,y]),S.Matrix([-x,-y])]
                count+=1
    print(count,"unit-norm vectors verified for |c|<=15, |x|,|y|<=50.")
    G=S.Matrix([[1,2,3],[0,1,4],[0,0,1]])
    for c in [1,-1]:
        a=audit(G,[c,2,-1,-2],S.eye(3))
        assert len(a["changes"])==4
    # Proper two-dimensional sublattice with a genuine internal change.
    a=audit(G,[2,1],S.eye(3)[:,[0,2]])
    assert a['status']=='reaches first block' and len(a['changes'])==1
    print("Full and proper sublattice mutation tests passed.")

if __name__=="__main__":
    if not __debug__:raise RuntimeError("Run with assertions enabled.")
    if sys.argv[1:] == ["--test"]:test()
    else:
        with open(sys.argv[1]) as f:v=json.load(f)
        for name,data in v["sublattices"].items():
            print(name,json.dumps(audit(S.Matrix(v["gram"]),v["word"],S.Matrix(data))))

