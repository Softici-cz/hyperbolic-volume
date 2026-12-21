"""Stratified estimates for the continued-fraction volume experiment.

The jackknife omits one volume batch at a time. It conditions on the
chosen digit weights and does not include truncation or solver bias.
"""
import argparse
from math import log, pi
from pathlib import Path

import numpy as np


SHAPE = (3, 4, 8, 24, 8, 4, 3)
OUTER = (0, 1, 5, 6)


def pool(array, coarse):
    """Optionally pool 8/24/8 into 4/12/4, preserving the tail bins."""
    if coarse:
        for axis, cap in zip((2, 3, 4), (4, 12, 4)):
            array = np.add.reduceat(array, np.arange(cap), axis=axis)
    return array


def load(directory, coarse, quadrature=False):
    p = np.load(directory / "P.npy")[1:, 1:, 1:]
    if p.shape != SHAPE[2:5] or not np.all(p > 0) or abs(p.sum() - 1) > 1e-12:
        raise ValueError("invalid triple probabilities")
    p = pool(p[None, None, :, :, :, None, None], coarse)

    windows = sorted(directory.glob("d*.big"))
    files = sorted(directory.glob("w*_*.bin"))
    if len(files) < 2:
        raise ValueError("need at least two volume batches")
    if quadrature:
        from gauss_measure import checked_weights
        big = pool(checked_weights(), coarse)
        marginal = np.abs(big.sum(axis=OUTER, keepdims=True)-p).sum()
        print(f"triple probabilities vs P.npy L1 {marginal:.3e}")
        if marginal > 1e-12:
            raise ArithmeticError("triple marginal mismatch")
    else:
        if not windows:
            raise ValueError("missing digit counts. Use --quadrature or generate d*.big")
        big = sum(np.fromfile(f, dtype=np.uint64).astype(float).reshape(SHAPE)
                  for f in windows)
        big = pool(big, coarse)
        if np.any(big.sum(axis=OUTER) == 0):
            raise ValueError("some digit triples are missing from the weight sample")

    data = []
    for path in files:
        counts, sums, _ = np.fromfile(path).reshape(3, *SHAPE)
        if not (np.isfinite(counts).all() and np.isfinite(sums).all()
                and np.all(counts >= 0) and np.all(counts == np.floor(counts))):
            raise ValueError(f"invalid counts or volumes in {path}")
        data.append((pool(counts, coarse), pool(sums, coarse)))
    sizes = {c.sum() for c, _ in data}
    if len(sizes) != 1 or 0 in sizes:
        raise ValueError("jackknife requires nonempty batches of equal size")
    return p, big, data


def estimate(p, big, data, level, parent_five=False):
    counts = sum(d[0] for d in data)
    sums = sum(d[1] for d in data)
    if level == 5:
        counts, sums, big = (x.sum(axis=(0, 6), keepdims=True)
                             for x in (counts, sums, big))
    c3 = counts.sum(axis=OUTER, keepdims=True)
    s3 = sums.sum(axis=OUTER, keepdims=True)
    if np.any(c3 == 0):
        raise ValueError("an empty triple would bias the estimator. "
                         "Use more volume batches or repeat with --coarse.")
    means = s3 / c3
    if level == 3:
        return (p * means).sum(), 0.0
    # Use the enclosing triple mean only for missing finer strata.
    # Report the probability mass of the fallback, not the share of cells.
    if parent_five and level == 7:
        c5 = counts.sum(axis=(0, 6), keepdims=True)
        s5 = sums.sum(axis=(0, 6), keepdims=True)
        means = np.where(c5 > 0, s5 / np.maximum(c5, 1), means)
    weights = p * (big / big.sum(axis=OUTER, keepdims=True))
    values = np.where(counts > 0, sums / np.maximum(counts, 1), means)
    return (weights * values).sum(), weights[counts == 0].sum()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=Path("."))
    parser.add_argument("--coarse", action="store_true",
                        help="pool central triples into 4/12/4 for a smaller check")
    parser.add_argument("--quadrature", action="store_true",
                        help="replace d*.big with deterministic Gauss weights")
    args = parser.parse_args()
    p, big, data = load(args.data_dir, args.coarse, args.quadrature)
    n = len(data)
    print("triple caps", p.shape[2:5], "batches", n,
          "blocks", int(sum(d[0].sum() for d in data)),
          "deterministic weights" if args.quadrature else f"digit windows {int(big.sum())}")
    for level, parent_five in ((3, False), (5, False), (7, False), (7, True)):
        full, fallback = estimate(p, big, data, level, parent_five)
        jk = np.array([estimate(p, big, data[:i] + data[i+1:], level, parent_five)[0]
                       for i in range(n)])
        se = np.sqrt((n-1)/n * ((jk-jk.mean())**2).sum())
        label = "7 (5 then 3)" if parent_five else str(level)
        print(f"level {label}: {full:.8f}  jackknife se {se:.2e}"
              f"  fallback mass {fallback:.3e}")
    print(f"pi^3/(24 ln 2) = {pi**3/(24*log(2)):.8f}")


if __name__ == "__main__":
    main()
