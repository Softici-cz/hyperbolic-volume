"""Finite-grid check of the normalized Gauss transfer operator in §8.

Keep 20,000 inverse branches and account for the omitted probability at
x=0. This preserves constants. Finite differences are diagnostics only.
"""

import numpy as np


def main():
    grid = np.linspace(0, 1, 401)
    xs = np.linspace(0, 1, 20001)
    rng = np.random.default_rng(0)
    a = np.arange(1, 20001)[:, None]
    weights = (1 + grid) / ((a + grid) * (a + 1 + grid))
    points = 1 / (a + grid)
    tail = (1 + grid) / (20001 + grid)

    def ratio(f):
        lip = np.max(np.abs(np.diff(f(xs)))) / (xs[1] - xs[0])
        transformed = (weights * f(points)).sum(axis=0) + tail * f(0.0)
        return np.max(np.abs(np.diff(transformed))) / (grid[1] - grid[0]) / lip

    # Evaluate each distinct frequency once, then use linearity.
    sine = []
    cosine = []
    for frequency in range(1, 12):
        sine.append((weights * np.sin(frequency * points)).sum(axis=0))
        cosine.append((weights * np.cos(frequency * points)).sum(axis=0) + tail)
    ratios = []
    for _ in range(300):
        k = rng.integers(1, 6)
        c = rng.normal(size=k)
        phase = rng.uniform(0, 6.3, k)
        freq = rng.integers(1, 12, k)
        f = sum(v * np.sin(j * xs + p) for v, j, p in zip(c, freq, phase))
        lf = sum(
            v * (np.cos(p) * sine[j - 1] + np.sin(p) * cosine[j - 1])
            for v, j, p in zip(c, freq, phase)
        )
        lip = np.max(np.abs(np.diff(f))) / (xs[1] - xs[0])
        ratios.append(np.max(np.abs(np.diff(lf))) / (grid[1] - grid[0]) / lip)
    for s in np.linspace(0.3, 1, 30):
        ratios.append(ratio(lambda x, s=s: np.abs(x - s)))
    ratios.append(ratio(lambda x: x))
    if not np.all(np.isfinite(ratios)) or max(ratios) > 7 / 8:
        raise ArithmeticError("finite-grid check failed")
    print(
        f"Maximum sampled ratio over 300 trigonometric and 31 piecewise linear tests: {max(ratios):.6f} (bound 0.875)"
    )


if __name__ == "__main__":
    main()
