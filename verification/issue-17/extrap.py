"""Zpracovani vlastnich souctu (gf cyc k / gf open k): D_k(p), extrapolace, minimum krivky D*(p), bod p1.
Vstup: cyc_k.txt (radky 'SUM k j pocet soucet_T'), open_k.txt ('SUMP k j pocet soucet_P')."""
import glob, re, mpmath as mp
mp.mp.dps=30
def load(prefix,tag):
    d={}
    for f in glob.glob(prefix+'_*.txt'):
        for l in open(f):
            if l.startswith(tag+' '):
                _,k,j,c,s=l.split(); d.setdefault(int(k),{})[int(j)]=(int(c),mp.mpf(s))
    return {k:v for k,v in d.items() if len(v)==k+1}
cyc=load('cyc','SUM'); opn=load('open','SUMP')
def ET(k,p,d=cyc):   # E_p[T_k]: soucet pres slova s vahou p^j (1-p)^(k-j); soucty jiz obsahuji nasobnosti
    return mp.fsum(s*p**j*(1-p)**(k-j) for j,(c,s) in d[k].items())
def Dk(k,p): return 2*ET(k,p)/(k*(1+p))
def wynn(v):
    v=list(v); b=[mp.mpf(0)]*len(v)
    r=(len(v)-1)//2
    for j in range(2*r):
        v,b=[b[i+1]+1/(v[i+1]-v[i]) for i in range(len(v)-1)],v
    return v[0]
half=mp.mpf(1)/2
ks=sorted(cyc)
if __name__=='__main__':
    print('== periodicka slova: pomer souctu D_k(1/2) = 2 E T_k / (1.5 k) ==')
    prev=None
    for k in ks:
        d = Dk(k, half)
        increment = '' if prev is None else ' ' + mp.nstr(d - prev, 4)
        print('k=%2d  %s   prirustek%s' % (k, mp.nstr(d, 16), increment))
        prev = d
    if len(ks)>=5:
        for m in (3,5,7):
            if len(ks)>=m+1:
                print('Wynn eps z poslednich %d clenu (k<=%d): %s ; (k<=%d): %s'%(m,ks[-1],mp.nstr(wynn([Dk(k,half) for k in ks[-m:]]),16),ks[-2],mp.nstr(wynn([Dk(k,half) for k in ks[-m-1:-1]]),16)))
    if opn:
        print('== otevrene retezce (dvoumustkove clanky): (2/3)*(E P_{k+2} - E P_k) -> D*(1/2); a primy podil 2 E P_k/(1.5k+2) ==')
        ko=sorted(opn); prev=None; seq=[]
        for k in ko:
            e=ET(k,half,opn)
            if prev is not None:
                seq.append((2*(e-prev[1])/3)*2/(k-prev[0]))
                print('k=%2d  diference: %s   primy podil V/c: %s'%(k,mp.nstr(seq[-1],16),mp.nstr(2*e/(1.5*k+2),10)))
            prev=(k,e)
        if len(seq)>=5: print('Wynn eps (poslednich 5 diferenci): %s'%mp.nstr(wynn(seq[-5:]),16))
    print('== krivka D*(p) z periodickych slov ==')
    G2=2*mp.catalan
    for kk in ks[-3:]:
        seqf=lambda p,K=kk: wynn([Dk(k,p) for k in ks if k<=K][-5:])
        p0=mp.findroot(lambda p: mp.diff(seqf,p),mp.mpf('0.89'))
        p1=mp.findroot(lambda p: seqf(p)-G2,mp.mpf('0.78'))
        print('k<=%d (Wynn 5 clenu): p0=%s D(p0)=%s  p1=%s  D(0.5)=%s'%(kk,mp.nstr(p0,12),mp.nstr(seqf(p0),14),mp.nstr(p1,12),mp.nstr(seqf(half),16)))
        p0r=mp.findroot(lambda p: mp.diff(lambda q:Dk(kk,q),p),mp.mpf('0.89')); p1r=mp.findroot(lambda p: Dk(kk,p)-G2,mp.mpf('0.78'))
        print('       bez akcelerace:   p0=%s D(p0)=%s  p1=%s'%(mp.nstr(p0r,12),mp.nstr(Dk(kk,p0r),14),mp.nstr(p1r,12)))
    print('D*(0)=2v3=%s, D*(1)=2G=%s'%(mp.nstr(Dk(ks[-1],mp.mpf(0)),15),mp.nstr(Dk(ks[-1],mp.mpf(1)),15)))
