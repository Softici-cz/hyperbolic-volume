"""T - P for six Gauss-distributed words of length 10 (digits capped at 12)."""
import random
from angle_model import T, P
random.seed(7)
def gauss_digits(k):
    y=random.random(); out=[]
    while len(out)<k:
        y=1/y; a=int(y); y-=a
        if y==0: y=random.random()
        out.append(min(a,12))
    return out
for _ in range(6):
    w=gauss_digits(10); print(w, "T-P = %.4f"%(T(w)-P(w)))
