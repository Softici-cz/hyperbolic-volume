# Independent checks with SnapPy. Build ./gv from gauss_volume.c first.
#   python3 snappy_check.py bundle <seed> <samples>      bundle volume: SnapPy vs solver
#   python3 snappy_check.py link <seed> <digits> <samples>  two-bridge link [a1+1,a2,..,ak+1] (determinant q') vs 2*T(a1..ak)
import snappy, spherogram, random, math, subprocess, sys
from fractions import Fraction
def digits(k, rng, cap):
    y = 2**rng.random() - 1; out = []
    for _ in range(k):
        d = max(1, math.floor((1 + y)/(1 - rng.random()) - y)); y = 1/(d + y); out.append(min(d, cap))
    return out
def solver(a):
    out = subprocess.run(['./gv', 'word'] + [str(d) for d in a], capture_output=True, text=True).stdout
    return float(out.split('T=')[1].split()[0])
mode = sys.argv[1]; rng = random.Random(int(sys.argv[2]))
if mode == 'bundle':
    for _ in range(int(sys.argv[3])):
        a = digits(2*rng.randint(2, 8), rng, 30)
        word = ''.join(('L' if i % 2 == 0 else 'R')*d for i, d in enumerate(a))
        v = float(snappy.Manifold('b++' + word).volume()); T = solver(a)
        print(a, 'snappy %.9f  solver %.9f  diff %.1e' % (v, T, v - T), flush=True)
else:
    k = int(sys.argv[3]); diffs = []; vols = []; logs = []
    for _ in range(int(sys.argv[4])):
        a = digits(k, rng, 60); b = a[:]; b[0] += 1; b[-1] += 1; x = Fraction(0)
        for d in reversed(b): x = 1/(d + x)
        # x = p/q' = [0; a1+1, a2, ..., ak+1]. The link with determinant q' is the numerator closure of the
        # tangle q'/p. RationalTangle(p, q').numerator_closure() has determinant p and drops the first digit.
        M = spherogram.RationalTangle(x.denominator, x.numerator).numerator_closure().exterior()
        for _t in range(40):
            if M.solution_type() == 'all tetrahedra positively oriented': break
            M.randomize()
        if M.solution_type() not in ('all tetrahedra positively oriented', 'contains negatively oriented tetrahedra'): continue
        v = float(M.volume()); diffs.append(v - 2*solver(a)); vols.append(v); logs.append(math.pi*math.log(x.denominator))
    n = len(diffs)
    print('k=%d used=%d  vol-2T: mean %.3f min %.3f max %.3f | mean vol %.2f  mean pi*ln q %.2f'
          % (k, n, sum(diffs)/n, min(diffs), max(diffs), sum(vols)/n, sum(logs)/n))
