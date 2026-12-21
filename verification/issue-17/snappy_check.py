"""Krizova kontrola vlastniho maximalizatoru (gf.c) proti SnapPy (nezavisly resic hyperbolicke struktury).
1) T(a) vs svazek 'b++L^a1 R^a2 ...'
2) 2T(a) vs doplnek uzaveru 3-copu spolu s osou (4-cop: beta * s3 s2 s1 s1 s2 s3)
3) V(uzaver 3-copu) vs 2T(a): ztrata po vyplneni osy
4) 2P(a) vs dvoumustkovy clanek s retezovym zlomkem [a1+1,a2,...,ak+1]
"""
import subprocess, random, sys, warnings
warnings.filterwarnings('ignore')
import snappy, spherogram
from fractions import Fraction
random.seed(17)
def gf(words):
    out=subprocess.run(['./gf','words'],input='\n'.join(words),capture_output=True,text=True,check=True).stdout.split('\n')
    res={}
    for l in out:
        if not l: continue
        p=l.split(); res[p[0]]=(float(p[2][2:]),float(p[4][2:]))
    return res
def bundle(a):
    s=''.join('LR'[i%2]*u for i,u in enumerate(a))
    M=snappy.Manifold('b++'+s); assert M.solution_type()=='all tetrahedra positively oriented'
    return float(M.volume()), M.num_tetrahedra()
def braid(a):
    w=[]
    for i,u in enumerate(a): w+= [1]*u if i%2==0 else [-2]*u
    return w
def vol_hp(M):
    best=None
    for t in range(12):
        if M.solution_type()=='all tetrahedra positively oriented': return float(M.volume())
        M.randomize()
    return None
def closure(a):
    L=spherogram.Link(braid_closure=braid(a)); return L
def closure_axis(a):
    L=spherogram.Link(braid_closure=braid(a)+[3,2,1,1,2,3]); return L
def twobridge(a):
    cf=list(a); cf[0]+=1; cf[-1]+=1
    x=Fraction(0)
    for c in reversed(cf): x=1/(c+x)
    # x = q/p = 1/(c1+1/(c2+...)), clanek S(p,q)
    p,q=x.denominator,x.numerator
    T=spherogram.RationalTangle(q,p)
    return T, p, q, sum(cf)
words=['11','12','22','1122','1212','2211','11211222','11112222']
for k in (4,6,8,10,12,16,20,24,30):
    for r in range(3): words.append(''.join(random.choice('12') for _ in range(k)))
G=gf(words)
print('# 1) svazek: slovo, T(gf), T(SnapPy), rozdil, #ctyrstenu(=s?)')
mx=0
for w in words:
    a=[int(c) for c in w]; v,nt=bundle(a); d=G[w][0]-v; mx=max(mx,abs(d))
    print(w, '%.12f %.12f %.2e'%(G[w][0],v,d), nt, sum(a))
print('max |rozdil| =',mx)
print('# 2,3) uzaver 3-copu: slovo, s, 2T, V(uzaver+osa), rozdil, V(uzaver), 2T-V(uzaver), k*(2T-V), #krizeni diagramu, alternujici')
for w in words:
    a=[int(c) for c in w]; s=sum(a); k=len(a)
    La=closure_axis(a); Ma=La.exterior(); va=vol_hp(Ma)
    L=closure(a); M=L.exterior(); v=vol_hp(M)
    alt=L.is_alternating()
    print(w, s, '%.10f'%(2*G[w][0]), va if va is None else '%.10f %.1e'%(va,va-2*G[w][0]), v if v is None else '%.10f %.6f %.4f'%(v,2*G[w][0]-v,k*(2*G[w][0]-v)), len(L.crossings), alt, Ma.num_cusps(), M.num_cusps())
print('# 4) dvoumustkovy: slovo, c=s+2, 2P, V(SnapPy numerator), V(denominator), #krizeni, det')
for w in words:
    a=[int(c) for c in w]
    T,p,q,c=twobridge(a)
    res=[]
    for L in (T.numerator_closure(),T.denominator_closure()):
        try:
            M=L.exterior(); v=vol_hp(M); res.append((v,len(L.crossings),L.is_alternating()))
        except Exception as e: res.append((None,str(e)[:20],None))
    print(w, c, '%.10f'%(2*G[w][1]), p,q, res)
