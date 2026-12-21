"""2P(w) against SnapPy volumes of the two-bridge link [a1+1, a2, ..., ak+1], for both closures of the tangle p/q'.
N(p/q') has determinant p (first digit dropped); D(p/q') = N(q'/p) has determinant q' and is the link in the draft.
"""
import warnings; warnings.filterwarnings("ignore")
import snappy, spherogram
from fractions import Fraction
from angle_model import T,P
def vol(p,q,closure):
    t=spherogram.RationalTangle(p,q)
    M=(t.numerator_closure() if closure=='N' else t.denominator_closure()).exterior()
    for _ in range(60):
        if M.solution_type()=='all tetrahedra positively oriented': break
        M.randomize()
    try: return float(M.volume()), M.solution_type()[:12]
    except Exception: return float("nan"), "none"
words=[[1,1],[2,2],[3,1],[1,2,3],[5,5],[2,1,1,4],[1,1,1,1,1,1],[4,2,7,1,3,2],[1,9,2,1,5,1,1,3]]
for w in words:
    b=w[:]; b[0]+=1; b[-1]+=1; x=Fraction(0)
    for d in reversed(b): x=1/(d+x)
    p,q=x.numerator,x.denominator
    vN,_=vol(p,q,'N'); vD,sD=vol(p,q,'D'); vS,sS=vol(q,p,'N')
    pw=P(w)
    t=T(w) if len(w)%2==0 else float('nan')
    print(w,"q'=%d"%q,"| N(p/q) %.6f | D(p/q) %.6f | N(q/p) %.6f (%s) | 2P %.6f | D-2P %.1e | D-2T %.3f"%(vN,vD,vS,sS,2*pw,vD-2*pw,vD-2*t))
