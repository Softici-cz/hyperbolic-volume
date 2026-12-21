"""Numerical test of Lip(Lf) <= (7/8) Lip(f) for the normalized Gauss transfer operator (draft section 8)."""
import numpy as np
t=np.linspace(0,1,401); rng=np.random.default_rng(0); worst=0
a=np.arange(1,20001)[:,None]
W=(1+t)/((a+t)*(a+1+t)); X=1/(a+t)
xs=np.linspace(0,1,20001)
for trial in range(300):
    k=rng.integers(1,6); c=rng.normal(size=k); ph=rng.uniform(0,6.3,k); fr=rng.integers(1,12,k)
    f=lambda x: sum(ci*np.sin(fi*x+p) for ci,fi,p in zip(c,fr,ph))
    lipf=np.max(np.abs(np.diff(f(xs))))/(xs[1]-xs[0])
    Lf=(W*f(X)).sum(0); worst=max(worst,np.max(np.abs(np.diff(Lf)))/(t[1]-t[0])/lipf)
for s in np.linspace(0.3,1,30):
    for f in (lambda x: np.abs(x-s), lambda x: x):
        Lf=(W*f(X)).sum(0); worst=max(worst,np.max(np.abs(np.diff(Lf)))/(t[1]-t[0]))
print("max Lip(Lf)/Lip(f) over 300 trigonometric and 60 piecewise linear tests: %.4f (claimed bound 0.875)"%worst)
