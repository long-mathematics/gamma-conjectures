"""Exact finite checks for gamma-ii-reconstruction. Standard library only.
All reduced reversal words on 2,3,4,5 labels. The Gram matrices here are
artificial. They are not asserted to come from a Fano manifold.
"""
def run(N):
    S=[[int(i==j) if i>=j else ((3*i+7*j+4*i*j)%9-4)
        for j in range(N)] for i in range(N)]
    def pair(p,q):
        return sum(p[i]*S[i][j]*q[j] for i in range(N) for j in range(i,N))
    basis=[tuple(int(i==j) for j in range(N)) for i in range(N)]
    def sub(p,h,q):
        return tuple(a-h*b for a,b in zip(p,q))
    def walk(B,labels,coords):
        total=0
        for i in range(N-1):
            if labels[i]>labels[i+1]: continue
            p,q=B[i:i+2]
            x,y=coords[i:i+2]
            assert pair(q,p)==0 and pair(p,p)==pair(q,q)==1
            h=pair(p,q)
            new_left=y+h*x
            assert x and (new_left-y)%x==0 and (new_left-y)//x==h
            new=B[:i]+[q,sub(p,h,q)]+B[i+2:]
            ids=labels[:i]+[labels[i+1],labels[i]]+labels[i+2:]
            c=coords[:i]+[new_left,x]+coords[i+2:]
            assert [sum(u*v for u,v in zip(row,c)) for row in zip(*new)]==v0
            total+=walk(new,ids,c)
        if not total:
            assert labels==list(range(N))[::-1]
            Ccols=B[::-1]
            for i in range(N):
                for j in range(N):
                    assert pair(Ccols[i],basis[j])==int(i==j)
            return 1
        return total
    v0=[1000003**i for i in range(N)]
    return walk(basis,list(range(N)),v0)

if __name__=="__main__":
    for N,count in [(2,1),(3,2),(4,16),(5,768)]:
        assert run(N)==count
        print(N, "labels,", count, "reversal words passed")

