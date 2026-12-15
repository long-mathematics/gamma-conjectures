"""Audit each neighbouring shift using the row description in the note.
Every changed coordinate is tested separately. Run with assertions enabled.
"""
import sys

def order(N):
    return sorted(range(1-N//2,N//2+1),key=lambda i:(abs(i),-i))

def verify(n):
    N=2*n
    J=order(N)
    cnt=changes=0
    for k in range(1,N-1):
        a,b=(-(k>=n),k-1)
        def exponent(w):
            return (k//2-w) if k%2 else (k//2-1+w)
        def pref(m,t):
            return set(exponent(m+z) for z in J[:t])
        def rank(interval):
            if not interval:return 0
            # Consecutive coordinates on each side. Any <= N distinct
            # monomials are independent over Q by Vandermonde.
            W=set(range(a,b+1))
            return len(interval)+len(W)-min(N,len(interval|W))
        for m in range(-(n//2)-1,(n+1)//2):
            chain=[pref(m,t) for t in range(N+1)]
            for t in [*range(1,N,2),*range(2,N,2)]:
                old,new=chain[t],pref(m+1,t)
                joint=old|new
                assert chain[t-1]==old&new and chain[t+1]==joint
                lo,hi=min(joint),max(joint)
                assert len(joint)==hi-lo+1==t+1
                if hi>=a+N:
                    assert a<=lo<=b
                    if k>=n:assert lo-a<=2*k-N+2
                if lo<=b-N:assert a<=hi<=b
                if rank(joint)-rank(old&new)==2:
                    assert a<=lo<=b or a<=hi<=b
                    changes+=1
                cnt+=1
                chain[t]=new
            assert all(chain[t]==pref(m+1,t) for t in range(N))
    assert cnt==(n+1)*(N-1)*(N-2)
    print('C',n,'ambient exchanges',cnt,'two-plane changes',changes)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    for n in range(2,1+(int(sys.argv[1]) if len(sys.argv)>1 else 16)):
        verify(n)
