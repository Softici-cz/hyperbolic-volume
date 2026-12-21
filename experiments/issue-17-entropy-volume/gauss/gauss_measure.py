"""Numerical Gauss probabilities for all seven-digit bins, without sampling.

Use the transfer operator of the Gauss map on an interpolated density. Its
branches act by f(y) -> f(1/(a+y))/(a+y)^2. The last class at each position
includes every digit >= the cap. We sum that tail on the interpolation
polynomial by the Hurwitz zeta function. Agreement across polynomial degrees
is a numerical cross-check, not an interval guarantee.
"""
from math import log

import mpmath as mp
import numpy as np


CAPS = (3, 4, 8, 24, 8, 4, 3)


def tail(nodes, cap):
    """Sum branches a >= cap on each T_j(2x-1) using exact integer coefficients."""
    n = len(nodes)
    coeff = [[1], [-1, 2]]
    for j in range(2, n):
        # T_j = (4x-2) T_{j-1} - T_{j-2} in the shifted basis.
        row = [0] * (j+1)
        for k, v in enumerate(coeff[-1]):
            row[k] -= 2*v
            row[k+1] += 4*v
        for k, v in enumerate(coeff[-2]):
            row[k] -= v
        coeff.append(row)
    result = np.empty((n, n))
    with mp.workdps(55):
        for i, y in enumerate(nodes):
            z = [mp.zeta(k+2, cap + mp.mpf(float(y))) for k in range(n)]
            for j, row in enumerate(coeff):
                result[i, j] = float(mp.fdot(row, z[:j+1]))
    return result


def probabilities(n):
    """Return all cylinder-class masses by interpolation at n Chebyshev nodes."""
    j = np.arange(n)
    theta = np.pi*(j+0.5)/n
    nodes = (1 + np.cos(theta))/2
    # Map samples on the nodes to shifted Chebyshev coefficients.
    transform = (2/n)*np.cos(np.outer(j, theta))
    transform[0] /= 2
    # The integral of T_j(2x-1) on [0,1] is 1/(1-j^2) for even j, 0 otherwise.
    weights = np.zeros(n)
    weights[::2] = 1/(1-j[::2]**2)
    integrate = weights @ transform

    largest = max(CAPS)
    inverse = 1/(np.arange(1, largest)[:, None] + nodes)
    samples = np.polynomial.chebyshev.chebvander(2*inverse - 1, n-1)
    ordinary = (samples * inverse[:, :, None]**2) @ transform
    remaining = tail(nodes, largest) @ transform

    density = (1/((1+nodes)*log(2)))[None, :]
    for i, cap in enumerate(CAPS):
        operators = np.empty((cap, n, n))
        operators[:-1] = ordinary[:cap-1]
        operators[-1] = remaining + ordinary[cap-1:].sum(axis=0)
        if i == len(CAPS)-1:
            return (density @ (integrate @ operators).T).reshape(CAPS)
        # Keep the new digit as the last index of the flattened prefix.
        density = (density @ operators.reshape(cap*n, n).T).reshape(-1, n)


def ordinary_cylinder(digits):
    """Independent Gauss measure of a single, unpooled cylinder."""
    a, b, c, d = 1, 0, 0, 1
    for digit in digits:
        a, b, c, d = a*digit+b, a, c*digit+d, c
    # The endpoints are c/a and (c+d)/(a+b). Use the determinant to
    # form their log ratio accurately even when the interval is tiny.
    return abs(np.log1p((a*d-b*c)/((a+b)*(a+c)))) / log(2)


def checked_weights():
    coarse = probabilities(18)
    fine = probabilities(24)
    change = np.abs(coarse - fine).sum()
    symmetry = np.abs(fine - fine.T).sum()
    direct = max(abs(ordinary_cylinder(tuple(i+1 for i in idx)) - fine[idx])
                 for idx in np.ndindex(*(c-1 for c in CAPS)))
    print(f"18 vs 24 nodes L1 {change:.3e}, reversal L1 {symmetry:.3e}, "
          f"ordinary cylinder max abs. difference {direct:.3e}")
    if not (np.all(fine > 0) and abs(fine.sum() - 1) < 1e-12
            and change < 1e-10 and symmetry < 1e-12 and direct < 1e-14):
        raise ArithmeticError("Gauss weight checks failed")
    return fine


if __name__ == "__main__":
    p = checked_weights()
    print(f"{p.size} classes, total {p.sum():.16f}")
