"""Pomer souctu sum 2T / sum s pres vsech 2^k slov ciste ze SnapPy (bez vlastniho maximalizatoru)."""
from itertools import product
from math import fsum
import warnings, time; warnings.filterwarnings('ignore')
import snappy
def twice_torus(a):
    s=''.join('LR'[i%2]*u for i,u in enumerate(a))
    M=snappy.Manifold('b++'+s)
    assert M.solution_type()=='all tetrahedra positively oriented'
    return 2*float(M.volume())
for k in (8,10,12):
    t=time.time(); total=fsum(twice_torus(a) for a in product((1,2),repeat=k))
    print(k,'%.12f'%(total/(1.5*k*2**k)),'(%.0f s)'%(time.time()-t),flush=True)
