"""Cross-check Gauss bundle or two-bridge link volumes with SnapPy.

Compile gauss_volume.c as ./gv and run one of
    python3 snappy_check.py bundle <seed> <samples>
    python3 snappy_check.py link <seed> <digits> <samples>
"""

import argparse
import math
import random
import subprocess
from fractions import Fraction

import snappy
import spherogram


def digits(k, rng, cap):
    y = 2 ** rng.random() - 1
    out = []
    for _ in range(k):
        d = max(1, math.floor((1 + y) / (1 - rng.random()) - y))
        y = 1 / (d + y)
        out.append(min(d, cap))
    return out


def solver(a):
    out = subprocess.check_output(["./gv", "word", *map(str, a)], text=True)
    return float(out.split("T=")[1].split()[0])


def two_bridge_link(word):
    """Return x=p/q' and the link with Schubert fraction q'/p."""
    if len(word) < 2 or any(d < 1 for d in word):
        raise ValueError("expected at least two positive digits")
    b = list(word)
    b[0] += 1
    b[-1] += 1
    x = Fraction(0)
    for d in reversed(b):
        x = 1 / (d + x)
    # The numerator closure has determinant equal to the tangle numerator.
    # Using p/q' here would drop the first digit and give determinant p.
    tangle = spherogram.RationalTangle(x.denominator, x.numerator)
    return x, tangle.numerator_closure()


def bundles(rng, samples):
    for _ in range(samples):
        a = digits(2 * rng.randint(2, 8), rng, 30)
        word = "".join(("L" if i % 2 == 0 else "R") * d for i, d in enumerate(a))
        v = float(snappy.Manifold("b++" + word).volume())
        t = solver(a)
        print(a, f"snappy {v:.9f}  solver {t:.9f}  diff {v - t:.1e}", flush=True)


def links(rng, k, samples):
    diffs, vols, logs = [], [], []
    positive = "all tetrahedra positively oriented"
    for _ in range(samples):
        a = digits(k, rng, 60)
        x, link = two_bridge_link(a)
        manifold = link.exterior()
        for _ in range(40):
            if manifold.solution_type() == positive:
                break
            manifold.randomize()
        if manifold.solution_type() not in (
            positive,
            "contains negatively oriented tetrahedra",
        ):
            continue
        v = float(manifold.volume())
        diffs.append(v - 2 * solver(a))
        vols.append(v)
        logs.append(math.pi * math.log(x.denominator))
    n = len(diffs)
    if n == 0:
        raise ArithmeticError("SnapPy returned no usable triangulations")
    print(
        f"k={k} used={n}  vol-2T: mean {sum(diffs) / n:.3f} min {min(diffs):.3f} max {max(diffs):.3f}"
        f" | mean vol {sum(vols) / n:.2f}  mean pi*ln q' {sum(logs) / n:.2f}"
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="mode", required=True)
    for mode in ("bundle", "link"):
        action = modes.add_parser(mode)
        action.add_argument("seed", type=int)
        if mode == "link":
            action.add_argument("k", type=int)
        action.add_argument("samples", type=int)
    args = parser.parse_args()
    if args.samples < 1:
        parser.error("samples must be positive")
    rng = random.Random(args.seed)
    if args.mode == "bundle":
        bundles(rng, args.samples)
    elif not 2 <= args.k <= 64 or args.k % 2:
        parser.error("gv word requires an even digit count between 2 and 64")
    else:
        links(rng, args.k, args.samples)


if __name__ == "__main__":
    main()
