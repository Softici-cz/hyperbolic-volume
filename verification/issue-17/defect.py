"""Rozvinuti: proc ma D*(p) minimum uvnitr (0,1)? Porucha 1. radu kolem p=1.
delta_1 = lim_n [ n*B + A - T(2^n 1) ] = objemova cena jedne osamocene jednicky v mori dvojek (A=v3, B=2G na blok).
F(p) = lim T/k = B + (1-p)(A - B - delta_1) + O((1-p)^2)  =>  D*'(1) = delta_1 - (A - B/2).
Analogicky delta_2 (osamocena dvojka v mori jednicek): D*'(0) = 2B - 4A - 2*delta_2.
Kontrola proti numericke derivaci polynomu D_k(p) z vlastnich souctu (cyc_k.txt)."""
import subprocess, mpmath as mp
from extrap import Dk, cyc, wynn
A=mp.mpf('1.014941606409653625'); B=2*mp.catalan
def T(words):
    out=subprocess.run(['./gf','words'],input='\n'.join(words),capture_output=True,text=True,check=True).stdout.strip().split('\n')
    return [mp.mpf(l.split()[2][2:]) for l in out]
ns=[5,9,13,17,21,25]
d1=[n*B+A-t for n,t in zip(ns,T(['2'*n+'1' for n in ns]))]
d2=[n*A+B-t for n,t in zip(ns,T(['1'*n+'2' for n in ns]))]
for n,x,y in zip(ns,d1,d2): print('n=%2d delta_1=%s delta_2=%s'%(n,mp.nstr(x,15),mp.nstr(y,15)))
ks=sorted(cyc); K=ks[-1]
num1=mp.diff(lambda p:Dk(K,p),1,direction=-1); num0=mp.diff(lambda p:Dk(K,p),0,direction=1)
print('D*\'(1): porucha = %s ; numericky (k=%d) = %s'%(mp.nstr(d1[-1]-(A-B/2),12),K,mp.nstr(num1,12)))
print('D*\'(0): porucha = %s ; numericky (k=%d) = %s'%(mp.nstr(2*B-4*A-2*d2[-1],12),K,mp.nstr(num0,12)))
print('cena osamocene jednicky na jeden prechod: %s (meze Vety 1: c-=0.0341837, c+=0.0900640; prah pro D*\'(1)>0: %s)'%(mp.nstr(d1[-1]/2,10),mp.nstr((A-B/2)/2,10)))
# konvexita D*(p) numericky (Wynn, k<=K) na siti
f=lambda p: wynn([Dk(k,p) for k in ks][-5:])
m=min(mp.diff(f,mp.mpf(j)/100,2) for j in range(2,99))
print('min D*\'\'(p) na siti p=0.02..0.98: %s (>0 => konvexni, numericky)'%mp.nstr(m,8))
