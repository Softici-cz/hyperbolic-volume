"""Rozvinuti: 'determinantova hustota' pro tentyz zdroj (i.i.d. a_i in {1,2}, p=1/2).
Dvoumustkovy clanek [a1+1,a2,...,ak+1]: det = citatel retezoveho zlomku (kontinuant), c = s+2.
Limita 2*pi*log(det)/c = 2*pi*gamma/1.5, gamma = Ljapunovuv exponent nahodneho soucinu matic [[a,1],[1,0]].
Presny vycet vsech 2^n slov; gamma_n = E log K_n - E log K_{n-1} konverguje exponencialne."""
import numpy as np, math
def Elog(n):
    # kontinuanty K(a_1..a_n) pro vsech 2^n slov (float64 staci, K < 3^n)
    Km1=np.ones(1); K=np.ones(1)   # K_{-1}=0 resime rucne
    K=np.array([1.0,2.0]); Km1=np.array([1.0,1.0])
    for i in range(2,n+1):
        K,Km1=np.concatenate([K+Km1,2*K+Km1]),np.concatenate([K,K])
    return np.log(K).mean()
prev=None; g=[]
for n in range(2,25):
    e=Elog(n)
    if prev is not None: g.append(e-prev)
    prev=e
for n,x in zip(range(3,25),g):
    if n>=14: print('n=%2d gamma_n=%.14f'%(n,x))
gam=g[-1]
print('gamma ~ %.12f  (log phi=%.6f pro same jednicky, log(1+sqrt2)=%.6f pro same dvojky)'%(gam,math.log((1+5**.5)/2),math.log(1+2**.5)))
print('determinantova hustota 2*pi*gamma/1.5 = %.10f  vs  objemova D* = 1.8577831757 ; pomer vol/(2pi log det) -> %.6f'%(2*math.pi*gam/1.5,1.857783175669/(2*math.pi*gam/1.5)))
