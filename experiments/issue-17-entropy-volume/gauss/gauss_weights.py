import sys, numpy as np, mpmath as mp
mp.mp.dps=22
N,M=8,24
def cf(ds):
    x=mp.mpf(0)
    for d in reversed(ds): x=1/(d+x)
    return x
def mu(ds):
    e1=cf(ds); e2=cf(ds[:-1]+[ds[-1]+1]); return abs(mp.log((1+e1)/(1+e2)))/mp.log(2)
P1=lambda a: mp.log(1+mp.mpf(1)/(a*(a+2)))/mp.log(2)
E=np.zeros((N+1,M+1,N+1),dtype=object); P=np.zeros((N+1,M+1,N+1),dtype=object)
P2={}
for a in range(1,max(N,M)):
    for b in range(1,max(N,M)): P2[a,b]=mu([a,b])
for a in range(1,N):
    for b in range(1,M):
        for c in range(1,N): E[a,b,c]=mu([a,b,c]); P[a,b,c]=E[a,b,c]
P13={}
for a in range(1,N):
    for c in range(a,N):
        P13[a,c]=P13[c,a]=mp.nsum(lambda b: mu([a,int(b),c]),[1,mp.inf])
for a in range(1,N):
    for b in range(1,M):
        P[a,b,N]=P[N,b,a]=P2[a,b]-sum(E[a,b,c] for c in range(1,N))
for b in range(1,M):
    P[N,b,N]=P1(b)-2*sum(P2[a,b] for a in range(1,N))+sum(E[a,b,c] for a in range(1,N) for c in range(1,N))
PaT={a:P1(a)-sum(P2[a,b] for b in range(1,M)) for a in range(1,N)}
for a in range(1,N):
    for c in range(1,N): P[a,M,c]=P13[a,c]-sum(E[a,b,c] for b in range(1,M))
for a in range(1,N):
    P[a,M,N]=P[N,M,a]=PaT[a]-sum(P[a,M,c] for c in range(1,N))
PT=1-sum(P1(b) for b in range(1,M))
P[N,M,N]=PT-2*sum(PaT[a] for a in range(1,N))+sum(P[a,M,c] for a in range(1,N) for c in range(1,N))
tot=sum(P[a,b,c] for a in range(1,N+1) for b in range(1,M+1) for c in range(1,N+1))
print('sum P',mp.nstr(tot,20), 'min P', mp.nstr(min(P[a,b,c] for a in range(1,N+1) for b in range(1,M+1) for c in range(1,N+1)),5))
Pf=np.array([[[float(P[a,b,c]) if a and b and c else 0 for c in range(N+1)] for b in range(M+1)] for a in range(N+1)])
np.save('P.npy',Pf)
