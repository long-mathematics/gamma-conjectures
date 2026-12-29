"""Compare all recorded collision rows with geometry and report coverage."""
from collections import Counter
from pathlib import Path
import sys


def read(path):
    data={}
    for line in Path(path).read_text().splitlines():
        d,k,i,j,*rest=line.split()
        key=tuple(map(int,(d,k,i,j)))
        assert key not in data
        data[key]=rest
    return data


def compare(geom,cert):
    assert sorted(geom)==sorted(cert)
    for d in sorted(set(x[0] for x in geom)):
        tally=Counter()
        counter=Counter()
        for x,(order,n,*types) in geom.items():
            if x[0]!=d:
                continue
            tag,count=cert[x]
            a,b=tag.split('-')
            assert a in ('Gamma','failure','faster')
            if b=='imaginary':
                assert 'triangle-imaginary' in types
                b='1/2'
            assert b==order and n==count
            tally[tag,int(count)]+=1
            counter[a]+=1
        print('dimension',d,'pairs',sum(counter.values()),'Gamma',counter['Gamma'],
              'other',counter['failure']+counter['faster'])
        for (a,k),c in sorted(tally.items()):
            print(' ',a,'fast',k,'cases',c)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    if len(sys.argv)==3:
        compare(*map(read,sys.argv[1:]))
    else:
        assert len(sys.argv)==1
        here=Path(__file__).resolve().parent
        compare(read(here/'links.log'),read(here/'collision.log'))
