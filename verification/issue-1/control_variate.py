"""Held-out control variate check of draft section 10. Usage: python3 control_variate.py [path to gv]"""
import subprocess, sys
GV = sys.argv[1] if len(sys.argv) > 1 else "./gv"
def row(seed):
    out = subprocess.run([GV, "var", "500000", "1000", str(seed)], capture_output=True, text=True).stdout.splitlines()[0].split()
    return [float(x) for x in out[2:]]   # mean X, mean Y, Var X, Var Y, Cov (all per digit)
a, b = row(617), row(618)
beta = a[4]/a[3]
res = b[2] - 2*beta*b[4] + beta**2*b[3]
print("seed 617:", a); print("seed 618:", b)
print("beta = %.8f   Var(X)/500 = %.8f   Var(X - beta Y)/500 = %.8f   reduction %.1f%%" % (beta, b[2], res, 100*(1-res/b[2])))
