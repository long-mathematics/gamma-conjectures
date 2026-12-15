"""Euler determinants of restricted flags at every stage of the G2 braid.
Use an exact integral kernel at each prefix. Run with assertions enabled."""
import sympy as S
from check_g2 import G, gram, line, spin, pair

def kernel(D):
    # Restrict free column coordinates by one row at a time.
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

T=S.Matrix.hstack(*(v for k in [-1,0,1] for v in
                   [line(0,k),line(1,k)+line(-1,k+1)]))
H=T.T*G*T
def restricted(B):
    D=S.Matrix.hstack(*B).inv()*T
    assert all(x.is_integer for x in D)
    result={}
    for i in range(1,13):
        K=kernel(D[i:,:])
        if K.cols and K.cols not in result:
            result[K.cols]=(i,(K.T*H*K).det(),K)
    return result
def check():
    B=[]
    for j,seq in enumerate([[0,1,-1,None,2,-2],[-1,-2,None,0,-3,1]]):
        for i in seq:
            v=line(i,j) if i is not None else spin(j)
            for w in B:
                v=v-w*pair(v,w)
            assert pair(v,v)==1
            B.append(v)
    word=[6,-5,-7,-6,4,-5,8,-7,3,-2,4,-3,9,8,-10,-9,
          -6,5,-4,7,-8,6,-5,-7,-6]
    wanted=S.eye(6)
    wanted[:,4]=S.Matrix([0,0,0,0,-7,1])
    wanted[:,5]=S.Matrix([0,0,0,0,1,0])
    wanted=wanted[:,[2,3,1,4,5,0]]
    goal=[wanted[:,:h].T.rref()[0] for h in range(1,7)]
    import json
    z=lambda A:[[int(x) for x in row] for row in A.tolist()]
    U=S.Matrix.hstack(*B).inv()*T
    with open("g2-input.json","w") as file:
        json.dump({"gram":z(gram(B)),"word":word,"sublattices":{"adjoint":z(U)}},file,indent=2)
check()
