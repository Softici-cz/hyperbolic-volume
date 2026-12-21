import numpy as np,sys,glob
NC=3*4*8*24*8*4*3; shp=(3,4,8,24,8,4,3)
P=np.load('P.npy')[1:,1:,1:]            # exact Gauss measure of (a-1,a0,a1) classes 8/24/8
big=sum(np.fromfile(f,dtype=np.uint64).astype(float) for f in glob.glob('d*.big')).reshape(shp)
def load(f):
    a=np.fromfile(f).reshape(3,*shp); return a[0],a[1],a[2]
files=sorted(glob.glob('w*_*.bin')); data=[load(f) for f in files]
def estimate(sel,level):
    cnt=sum(data[i][0] for i in sel); s=sum(data[i][1] for i in sel)
    if level==3:
        c3=cnt.sum(axis=(0,1,5,6)); s3=s.sum(axis=(0,1,5,6)); return (P*s3/c3).sum()
    if level==5:
        cnt=cnt.sum(axis=(0,6),keepdims=True); s=s.sum(axis=(0,6),keepdims=True); B=big.sum(axis=(0,6),keepdims=True)
    else: B=big
    c3=cnt.sum(axis=(0,1,5,6),keepdims=True); s3=s.sum(axis=(0,1,5,6),keepdims=True); m3=s3/c3
    m=np.where(cnt>0,s/np.maximum(cnt,1),m3)       # fall back to triple mean where the small sample has no hit
    f=B/B.sum(axis=(0,1,5,6),keepdims=True)
    return (P[None,None,:,:,:,None,None]*f*m).sum()
n=len(data); print('batches',n,'blocks',sum(d[0].sum() for d in data),'digit windows',big.sum())
for lv in (3,5,7):
    full=estimate(range(n),lv); jk=np.array([estimate([j for j in range(n) if j!=i],lv) for i in range(n)])
    se=np.sqrt((n-1)/n*((jk-jk.mean())**2).sum()); print('level %d: %.8f  jackknife se %.1e'%(lv,full,se))
from math import pi,log
print('pi^3/(24 ln 2) = %.8f'%(pi**3/(24*log(2))))
