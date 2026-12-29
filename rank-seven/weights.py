"""Evaluate the signed cocharacters by finite Demazure strings."""
import os
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import numpy as np

from geometry import Space, first, inverse
from flags45 import dominant


def frequencies(x, workers, folder):
    rows = [f'{x.n} {x.k} {x.hdim}']
    for w in x.W:
        word = first(tuple(-i for i in inverse(w)))[::-1]
        rows.append(' '.join(map(str, [*w, *dominant(w), len(word), *word])))
    with TemporaryDirectory(dir=folder) as path:
        exe = Path(path) / 'weights'
        output = Path(path) / 'result'
        run(['g++','-std=c++17','-O3','-fopenmp',str(Path(__file__).with_name('characters.cpp')),
             '-o',str(exe)],check=True)
        run([str(exe),str(output)],input='\n'.join(rows)+'\n',text=True,check=True,
            env=dict(os.environ,OMP_NUM_THREADS=str(workers)))
        data = np.fromfile(output, dtype=np.int64).reshape(x.hdim,x.hdim,257)
    return data.transpose(1,0,2)

if __name__ == '__main__':
    import sys, time
    if not __debug__:
        raise SystemExit('Enable assertions.')
    path = Path(sys.argv[1])
    for kind in sys.argv[3:]:
        n,k=map(int,kind.split(','))
        x = Space(n,k)
        start = time.time()
        freq = frequencies(x,int(sys.argv[2]),path)
        print('restrict', n,k, int(freq.max()),np.count_nonzero(freq), time.time()-start,flush=True)
        np.save(path / f'weights{n}-{k}', freq)
