"""GL(4) weights with determinant characters retained."""
from check_descent import bwb, diff

def gl4(v):
    s = [3-i + sum(v[i:]) for i in range(4)]
    if len(set(s)) < 4:
        return None
    return tuple(x-3+i for i,x in enumerate(sorted(s, reverse=True)))

if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    A=(0,0,0)
    B,C,D=(1,-2,-3),(1,0,-5),(0,0,-1)
    for v,h,wt,rank,det in [(B,4,A,1,3),(C,3,(0,1,0),6,4),(diff(C,B),1,(0,1,0),6,1)]:
        assert bwb(v)==(h,wt,rank)
        assert tuple(x+det for x in gl4(v))==((0,)*4 if rank==1 else (1,1,0,0))
        assert bwb(diff(A,v)) is None
    assert gl4(diff(B,D)) is None and gl4(diff(C,D)) is None
    assert gl4(diff(A,D))==(1,1,1,0)
    print("Flag of C^4 and determinant corrections 3,4,1 passed.")
