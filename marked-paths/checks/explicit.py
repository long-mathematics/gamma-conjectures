"""Verify the explicit columns on the two-plane quotient by exact Euler computation."""
from flag import *
from math import comb
def trial(n):
    flags,base,G,H,D=data(n)
    E,dets=check(n,display=False)
    V=normalized(H,E)
    assert all(z==1 for z in dets)
    N=2*n;r=N-2;c=lambda a:(-1)**a*comb(N,a)
    inverse=G.inv()
    @cache
    def e(s,t):
        assert s<=t
        W=S.Matrix([sum(weyl((s+t-h-i,h-j)+(0,)*(n-2)) for h in range(s,t+1)) for i,j in flags])
        return inverse*W
    def add(T):
        return sum(T,S.zeros(G.rows,1))
    def psi(a,b,s):
        t=a+r;l=t-b-1
        assert s-l>a and s<=b+1
        return add(c(v-u)*e(s-u,t-v)for v in range(l+1)for u in range(v+1))
    def proj(z,P):
        for u in P: z=z-u*(z.T*G*u)[0]
        return z
    T=[];J=[]
    for j in dict.fromkeys(j for i,j in flags):
        prev=T.copy();b=abs(j)
        for i in dict.fromkeys(i for i,j in flags):
            if not j:
                if i:continue
                z=e(0,0);lab=(0,0)
            elif j==n-1:
                if abs(i)>j:continue
                if i<=0:
                    z=proj(e(-b,i),T);lab=(-b,i)
                else:z=e(i,b);lab=(i,b)
            elif j>0:
                if i<-b or i>b or i==-b and 2*b<n:continue
                if i==-b:z=psi(1-b,b,b+1)
                else:z=add(c(h)*e(i+h,b) for h in range(max(0,-2*i)+1))
                lab=(i,b) if b-i<n else (b+1,i+N-1)
            else:
                if i<-b or i>b+1 or i==b+1 and 2*b+1<n:continue
                if i==b+1:z=-psi(-b,b,b+1)
                else:
                    z=proj(add(c(h)*e(-b,i+h)for h in range(max(0,-2*i)+1)),prev)
                    if i+b>=n:assert z==-psi(-b,b,i)
                lab=(-b,i) if i+b<n else (i,r-b)
            assert max(h for h in range(z.rows)if z[h])==flags.index((i,j))
            T.append(z);J.append(lab)
    U=D*V
    for i,z in enumerate(T):assert z==U[:,i] or z==-U[:,i]
    ranking=lambda lab:(0,lab[1],-lab[0]) if sum(lab)>0 or lab==(0,0) else (1,-lab[0],-lab[1])
    R=[(a,a+b) for a,b in base]
    p=sorted(range(len(R)),key=lambda i:ranking(R[i]))
    q=sorted(range(len(J)),key=lambda i:ranking(J[i]))
    assert [R[i]for i in p]==[J[i]for i in q]
    assert V[p,q].is_upper and all(abs(z)==1 for z in V[p,q].diagonal())
    print(n,len(J),'all good',flush=True)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    for n in range(2,8):trial(n)
