"""Independent layered angle model from §6 and Guéritaud, Table 1.

Each digit starts a hinge H and contributes a-1 non-hinges N. Parameters
are in [0,1] and angles are in units of pi/2. This implementation uses
SciPy and shares no code with the C solver.
"""

from math import pi

import numpy as np
from scipy.optimize import LinearConstraint, linprog, minimize
from scipy.special import spence


def lob(theta):
    """Lobachevsky function via Im Li_2(exp(2i theta))/2."""
    return 0.5 * spence(1 - np.exp(2j * theta)).imag


def layers(word):
    if any(a < 1 for a in word):
        raise ValueError("continued-fraction digits must be positive")
    return [kind for a in word for kind in ["H"] + ["N"] * (a - 1)]


def solve(types, cyclic):
    """Maximize volume on a cycle or with both exterior parameters set to 1."""
    n = len(types)
    hinge = np.array([t == "H" for t in types])

    def angles(v):
        u, w = np.roll(v, 1), np.roll(v, -1)
        if not cyclic:
            u[0] = w[-1] = 1.0
        return np.concatenate(
            (
                np.where(hinge, u + v - w, u + w),
                np.where(hinge, w + v - u, 2 * v - u - w),
                2 - 2 * v,
            )
        )

    # The angle vector is affine, so one evaluation per basis vector
    # supplies both the constraint matrix and the volume Jacobian.
    offset = angles(np.zeros(n))
    matrix = np.column_stack([angles(e) - offset for e in np.eye(n)])
    lp = linprog(
        np.r_[np.zeros(n), -1.0],
        A_ub=np.column_stack((-matrix, np.ones(3 * n))),
        b_ub=offset,
        bounds=[(0, 1)] * n + [(0, None)],
    )
    if not lp.success or lp.x[-1] <= 0:
        raise ArithmeticError(f"No interior angle structure: {lp.message}")

    def objective(b):
        # Keep trial steps finite near the logarithmic singularities.
        theta = np.clip((matrix @ b + offset) * (pi / 2), 1e-14, pi - 1e-14)
        gradient = (pi / 2) * (matrix.T @ np.log(2 * np.sin(theta)))
        return -lob(theta).sum(), gradient

    result = minimize(
        objective,
        lp.x[:n],
        method="SLSQP",
        jac=True,
        bounds=[(0, 1)] * n,
        constraints=LinearConstraint(matrix, 1e-10 - offset, np.inf),
        options={"maxiter": 2000, "ftol": 1e-12},
    )
    if (
        not result.success
        or not np.isfinite(result.fun)
        or min(angles(result.x)) < -1e-9
    ):
        raise ArithmeticError(f"Unreliable angle maximum: {result.message}")
    return float(-result.fun)


def T(word):
    if len(word) == 0 or len(word) % 2:
        raise ValueError("a cyclic bundle needs a positive even number of digits")
    return solve(layers(word), True)


def P(word):
    # A single block is flat by concavity with both endpoints fixed at 1.
    # An interior-point calculation would be infeasible in this case.
    chain = layers(word)
    return 0.0 if len(word) <= 1 else solve(chain[1:], False)
