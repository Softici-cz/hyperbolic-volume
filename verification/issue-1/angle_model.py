"""Independent implementation of the layered angle model (draft section 6, Gueritaud Table 1).

One hinge layer H starts each block and a-1 non-hinge layers N follow for a digit a.
Parameters lie in [0, 1], angles are in units of pi/2:
    H: (u+v-w, w+v-u, 2-2v)      N: (u+w, 2v-u-w, 2-2v)
T(word) is the cyclic maximum, P(word) the open-chain maximum with the first hinge removed
and both end parameters fixed at 1. Written from the draft only; it shares no code with gauss_volume.c.
"""
import numpy as np
from scipy.optimize import minimize
B=[1/6,1/30,1/42,1/30,5/66,691/2730,7/6,3617/510,43867/798,174611/330,854513/138,236364091/2730,8553103/6]
from math import factorial,pi
C=[B[n-1]/(2*n*(2*n+1)*factorial(2*n)) for n in range(1,len(B)+1)]
def cl2(t):
    t=np.asarray(t,float); t=np.mod(t,2*pi); s=np.where(t>pi,-1.0,1.0); t=np.where(t>pi,2*pi-t,t)
    tt=np.maximum(t,1e-300); r=tt-tt*np.log(tt)
    for n,c in enumerate(C,1): r=r+c*tt**(2*n+1)
    return s*np.where(t<1e-290,0.0,r)
def lob(th): return 0.5*cl2(2*th)
def layers(word):
    L=[]
    for a in word: L+=['H']+['N']*(a-1)
    return L
def vol(types,u,v,w):
    H=np.array([t=='H' for t in types])
    a1=np.where(H,u+v-w,u+w); a2=np.where(H,w+v-u,2*v-u-w); a3=2-2*v
    A=np.stack([a1,a2,a3]); 
    A=np.clip(A,0,2)*pi/2
    return lob(A).sum()
def solve(types,cyclic):
    n=len(types)
    if n==0: return 0.0
    def f(b):
        if cyclic: u=np.roll(b,1); w=np.roll(b,-1)
        else:
            u=np.concatenate([[1.0],b[:-1]]); w=np.concatenate([b[1:],[1.0]])
        return -vol(types,u,b,w)
    cons=[]
    def g(b):
        if cyclic: u=np.roll(b,1); w=np.roll(b,-1)
        else: u=np.concatenate([[1.0],b[:-1]]); w=np.concatenate([b[1:],[1.0]])
        H=np.array([t=='H' for t in types])
        return np.concatenate([np.where(H,u+b-w,u+w),np.where(H,w+b-u,2*b-u-w)])
    from scipy.optimize import linprog
    I=np.eye(n); rows=[]; rhs=[]
    for k in range(2*n):
        e=np.zeros(n); base=g(np.zeros(n))[k]
        co=np.array([g(I[j])[k]-base for j in range(n)])
        rows.append(np.append(-co,1.0)); rhs.append(base)
    for j in range(n):
        r_=np.zeros(n+1); r_[j]=2; r_[n]=1; rows.append(r_); rhs.append(2.0)   # 2-2v >= s
    lp=linprog(np.append(np.zeros(n),-1.0),A_ub=np.array(rows),b_ub=np.array(rhs),bounds=[(0,1)]*n+[(0,None)])
    start=lp.x[:n]
    best=None
    for x0 in (0,):
        r=minimize(f,start,method='SLSQP',bounds=[(1e-9,1-1e-9)]*n,
                   constraints=[{'type':'ineq','fun':lambda b:g(b)-1e-9}],options={'maxiter':2000,'ftol':1e-14})
        if best is None or r.fun<best: best=r.fun
    return -best
def T(word): return solve(layers(word),True)
def P(word): return solve(layers(word)[1:],False) if len(word)>0 else 0.0
