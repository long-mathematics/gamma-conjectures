"""Independent verification of the two horizontal scaling limits in the G2 bridge.
Python 3 with SymPy. Run with assertions enabled.
"""
import sympy as S
from collections import deque
e,z,w = S.symbols("e z w")

def test():
    # Simple roots as columns. The first simple root is short.
    I=S.eye(2)
    A=S.Matrix([[2,-3],[-1,2]])
    simples=[I-I[:,i]*A[i,:] for i in range(2)]
    group={tuple(I):(I,0)}
    queue=deque(group)
    while queue:
        a,l=group[queue.popleft()]
        for b in simples:
            c=a*b
            if tuple(c) not in group:
                group[tuple(c)]=(c,l+1)
                queue.append(tuple(c))
    roots={}
    for a,l in group.values():
        for i,b in enumerate(simples):
            u,v=a[:,i]
            if u>=0 and v>=0:
                roots[u,v]=(a*b*a.inv(),u/(1+2*i),3*v/(1+2*i))
    assert len(group)==12 and len(roots)==6
    G=list(group)
    def X(i,Q,R):
        m=S.zeros(12)
        for j,(a,l) in enumerate(group.values()):
            for b,c,d in roots.values():
                r=tuple(a*b)
                L=group[r][1]
                v=(c,d)[i]
                if L==l+1:
                    m[G.index(r),j]+=v
                if L==l+1-2*(c+d):
                    m[G.index(r),j]+=v*Q**c*R**d
        return m
    def Y(i,q):
        def lev(a):
            return min(group[tuple(a)][1],group[tuple(a*simples[1-i])][1])
        m=S.zeros(6)
        for a,l in group.values():
            if l!=lev(a): continue
            for b,c,d in roots.values():
                L=lev(a*b)
                v=(c,d)[i]
                if L==l+1: m[L,l]+=v
                if L==l+1-(5,3)[i]*v: m[L,l]+=v*q**v
        return m
    for i,idx,det in [(0,5,-3),(1,3,-1)]:
        h0=X(i,0,0)
        V=X(1-i,0,0)+S.Rational(det,2)*h0
        base0=Y(i,0)
        lift=S.Matrix.hstack(*[(h0**j)[:,0]/(base0**j)[j,0] for j in range(6)])
        T=lift.row_join(V*lift)
        inv=T.inv()
        assert inv*h0*T==S.diag(base0,base0)
        assert inv*(V**2)*T==-S.diag(base0**2,base0**2)*S.Rational(3 if i==0 else 1,12 if i==1 else 4)
        q=(e**idx*z,1) if i==0 else (1,e**idx*z)
        H=X(i,*q)
        A=2*(H+X(1-i,*q))
        D=S.diag(*([e**j for j in range(6)]*2))
        def moved(op):
            return (D*inv*op*T*D.inv()).applyfunc(S.cancel)
        M=moved(H)/e
        M=M.applyfunc(S.cancel)
        B=moved(A)
        I6=S.eye(6)
        C=S.zeros(6).row_join(I6).col_join(I6.row_join(S.zeros(6)))
        assert B.subs(e,0)==2*C
        assert inv*X(i,*(0,1) if i==0 else (1,0))*T==S.diag(base0,base0)
        for sign in [1,-1]:
            J=I6.col_join(sign*I6)
            assert M.subs(e,0)*J==J*Y(i,sign*z)
            assert ((J.T*B.diff(e).subs(e,0)*J)/2).applyfunc(S.expand)==idx*Y(i,sign*z)
        print("Base index",idx,": both signed restrictions and the first-order Euler blocks agree.")
        if i==0:
            h=Y(i,z)
            Cb=S.diag(*[(base0**j)[j,0] for j in range(6)])
            q5=Cb.inv()*h*Cb
            wanted=S.zeros(6)
            for j in range(5):wanted[j+1,j]=1
            wanted[0,4]=2*z; wanted[1,5]=2*z
            assert q5==wanted
            print("Five-quadric quantum multiplication in the cup-power basis verified.")
        else:
            print("Adjoint divisor matrix at one:",Y(i,1))
if __name__=="__main__":
    if not __debug__: raise RuntimeError("Assertions must be enabled.")
    test()
