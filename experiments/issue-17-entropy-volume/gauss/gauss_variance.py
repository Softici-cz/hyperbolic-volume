# usage: python3 gauss_variance.py table            build g7.bin from the w*_*.bin tallies of gauss_volume.c
#        python3 gauss_variance.py sum D1 D2 -- S1 S2   combine digit-only (gcov/hcov) and solver (rcov/scov) outputs
import numpy as np, sys, glob
from math import pi, log
shp = (3, 4, 8, 24, 8, 4, 3)
if sys.argv[1] == 'table':
    fs = sorted(glob.glob('w*_*.bin'))
    cnt = sum(np.fromfile(f).reshape(3, *shp)[0] for f in fs); s = sum(np.fromfile(f).reshape(3, *shp)[1] for f in fs)
    c5 = cnt.sum(axis=(0, 6), keepdims=True); s5 = s.sum(axis=(0, 6), keepdims=True)
    c3 = cnt.sum(axis=(0, 1, 5, 6), keepdims=True); s3 = s.sum(axis=(0, 1, 5, 6), keepdims=True)
    m5 = np.where(c5 > 0, s5/np.maximum(c5, 1), s3/c3)*np.ones(shp)
    g = np.where(cnt >= 3, s/np.maximum(cnt, 1), m5)
    (g - 1.8638584001).astype(np.float64).tofile('g7.bin'); print('cells', g.size, 'filled from coarser level', int((cnt < 3).sum()))
else:
    i = sys.argv.index('--'); D = sys.argv[2:i]; Sf = sys.argv[i+1:]
    def dig(f):
        a = np.array(open(f).read().split(), float); return a[2:] - a[1]**2
    def sol(f):
        L = open(f).read().split('\n'); t, sg, sr = map(float, L[0].split()); gr = {}; rr = {}
        for l in L[1:]:
            p = l.split()
            if not p: continue
            if p[0] == 'gr': gr[int(p[1])] = float(p[2]) - sg*sr
            else: rr[int(p[1])] = float(p[2]) - sr*sr
        return gr, rr
    for Kc in (8, 12, 16, 20):
        o = [g[0] + 2*g[1:Kc+1].sum() + 2*sum(gr[n] for n in range(-Kc, Kc+1)) + rr[0] + 2*sum(rr[n] for n in range(1, Kc+1))
             for g in map(dig, D) for gr, rr in map(sol, Sf)]
        print('K=%2d  per digit %.5f  spread %.1e  per ln q %.5f' % (Kc, np.mean(o), np.std(o), np.mean(o)/(pi**2/(12*log(2)))))
