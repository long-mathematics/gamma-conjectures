"""Independent audit of the proposed uniform order on IG(2,2n)."""
from flag import check, data, normalized

def audit(n):
    raw,base,G,H,D=data(n)
    V,det=check(n,display=False)
    assert all(a==1 for a in det)
    Z=normalized(H,V)
    def key(i):
        s,d=base[i]
        t=s+d
        if s+t>0 or (s,t)==(0,0):
            return (0,t,-s)
        return (1,-s,-t)
    P=sorted(range(len(base)),key=key)
    piv=[]
    for j in range(len(base)):
        k=max(k for k,i in enumerate(P) if Z[i,j])
        assert abs(Z[P[k],j])==1, (n,k,j,base[P[k]],Z[P[k],j])
        assert k not in piv, (n,k,j,piv.index(k),base[P[k]])
        piv.append(k)
    assert Z[P,sorted(range(len(base)),key=piv.__getitem__)].is_upper
    print(n,len(P),'pivots',*[i+1 for i in piv],flush=True)
if __name__=='__main__':
    import sys
    if not __debug__:raise RuntimeError("Enable assertions")
    for n in (list(map(int,sys.argv[1:])) or range(2,8)):audit(n)
