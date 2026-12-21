"""Doplnkove strukturni kontroly pro #17 (vlastni kod):
 (a) spektrum -Hess F v optimu (v jednotkach v=w/2; autor tvrdi I <= -Hess <= 49 I na okoli pravidla),
 (b) exponencialni zapominani: zmena jednoho bloku ve vzdalenosti d -> |delta w| ~ rho^d,
 (c) nerovnost F(w) <= T <= F(w)+(3/4)|g_v|^2 na nahodne porusenych w (podminka sin x sin y > 1/3),
 (d) 0 <= T-P <= 13 v3 (rez v predelu), max pres nahodna slova."""
import subprocess, random, numpy as np
random.seed(2026)
def run(mode,words):
    return subprocess.run(['./gf',mode],input='\n'.join(words),capture_output=True,text=True,check=True).stdout.strip().split('\n')
def wdump(words):
    out={}
    for l in run('wdump',words):
        p=l.split(); tw=[x.split(':') for x in p[3:]]
        out[p[0]]=(float(p[2]),np.array([int(t) for t,_ in tw]),np.array([float(w) for _,w in tw]))
    return out
def lob(t):
    # Lobacevskij pres Clausenovu radu (float64 staci pro kontroly ~1e-12)
    t=np.asarray(t,dtype=float); u=2*t; sgn=np.where(u>np.pi,-1.0,1.0); u=np.where(u>np.pi,2*np.pi-u,u)
    from mpmath import zeta
    q=u/(2*np.pi); s=np.zeros_like(u); p=q*q
    for n in range(1,40):
        s+=float(zeta(2*n))/(n*(2*n+1))*p; p=p*q*q
    return sgn*u*(1-np.log(np.maximum(u,1e-300))+s)/2
def angles(typ,w):
    a=np.roll(w,1); c=np.roll(w,-1)
    x=np.where(typ==1,(a+w-c)/2,(a+c)/2); y=w-x; z=np.pi-w
    return x,y,z
def F(typ,w):
    x,y,z=angles(typ,w); return float(np.sum(lob(x)+lob(y)+lob(z)))
def grad_hess(typ,w):
    n=len(w); g=np.zeros(n); H=np.zeros((n,n))
    for i in range(n):
        im,ip=(i-1)%n,(i+1)%n
        if typ[i]==1: cs=[{im:.5,i:.5,ip:-.5},{im:-.5,i:.5,ip:.5}]
        else: cs=[{im:.5,ip:.5},{im:-.5,i:1.0,ip:-.5}]
        cs.append({i:-1.0});
        x,y,z=[np.pi*(j==2)+sum(c*w[m] for m,c in cf.items()) for j,cf in enumerate(cs)]
        for th,cf in zip((x,y,z),cs):
            # pozor: pro n maly se indexy mohou shodovat -> akumulace
            acc={}
            for m,c in cf.items(): acc[m]=acc.get(m,0)+c
            for m,c in acc.items():
                g[m]+=-np.log(2*np.sin(th))*c
                for m2,c2 in acc.items(): H[m,m2]+=-(np.cos(th)/np.sin(th))*c*c2
    return g,H
words=[''.join(random.choice('12') for _ in range(k)) for k in (20,30,40,40,60,60) for _ in range(3)]
D=wdump(words)
print('(a) spektrum -Hess_v = -4*Hess_w v optimu (ocekavano uvnitr [1,49]):')
lo,hi=1e9,0
for wd in words:
    T,typ,w=D[wd]; g,H=grad_hess(typ,w); assert abs(g).max()<1e-9
    ev=np.linalg.eigvalsh(-4*H); lo=min(lo,ev.min()); hi=max(hi,ev.max())
print('    min vl. cislo = %.4f, max = %.4f  (pres %d nahodnych slov delky 20-60)'%(lo,hi,len(words)))
print('(b) zapominani: slovo delky 60, zmena bloku 0; max |delta w| ve vrstvach bloku d:')
base=[random.choice('12') for _ in range(60)]; alt=base[:]; alt[0]='2' if base[0]=='1' else '1'
Db=wdump([''.join(base),''.join(alt)]); (T1,t1,w1),(T2,t2,w2)=Db[''.join(base)],Db[''.join(alt)]
def block_layers(word):
    pos=[];p=0
    for c in word: pos.append(list(range(p,p+int(c)))); p+=int(c)
    return pos
b1,b2=block_layers(base),block_layers(alt); prev=None
for d in range(1,26,2):
    dv=max(abs(w1[i]-w2[j]) for i,j in zip(b1[d],b2[d])); print('    d=%2d  %.3e%s'%(d,dv,'' if prev is None else '   pomer na blok %.3f'%((dv/prev)**0.5))); prev=dv
print('(c) a posteriori nerovnost na porusenych w (225 pokusu):')
viol=0;tests=0;worst=1e9
for wd in words[:9]:
    T,typ,w=D[wd]
    for _ in range(25):
        wp=w+np.random.default_rng(random.randrange(10**9)).normal(0,random.choice([1e-3,1e-2,3e-2]),len(w))
        x,y,z=angles(typ,wp)
        if min(x.min(),y.min(),z.min())<=0 or (np.sin(x)*np.sin(y)).min()<=1/3: continue
        g,_=grad_hess(typ,wp); Fw=F(typ,wp); tests+=1
        gap=T-Fw; bound=3*np.sum(g*g)    # 3|g_w|^2 = (3/4)|g_v|^2
        if gap<-1e-12 or gap>bound+1e-12: viol+=1
        if gap>1e-9: worst=min(worst,bound/gap)
print('    testu %d, poruseni %d, nejmensi pomer mez/skutecna ztrata = %.2f (>=1 znamena platnost)'%(tests,viol,worst))
print('(d) T-P pro nahodna slova:')
mx=0;mn=1e9
ws=[''.join(random.choice('12') for _ in range(k)) for k in (4,8,12,16,24,40) for _ in range(40)]+['12'*10,'1122'*5,'1'*20,'2'*20]
for l in run('words',ws):
    p=l.split(); T=float(p[2][2:]); P=float(p[4][2:]); mx=max(mx,T-P); mn=min(mn,T-P)
print('    min T-P = %.4f, max T-P = %.4f; autorska mez 13 v3 = %.3f'%(mn,mx,13*1.0149416064))
