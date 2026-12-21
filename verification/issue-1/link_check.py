"""Compare the actual Gauss link constructor with 2P and a second closure.

The first case detects a swapped tangle slope: [2,2] is the figure-eight
knot with determinant 5. The nine cases include an odd number of digits.
"""

import math
import sys
from pathlib import Path

import spherogram

from angle_model import P

sys.path.insert(
    0,
    str(
        Path(__file__).resolve().parents[2]
        / "experiments"
        / "issue-17-entropy-volume"
        / "gauss"
    ),
)
from snappy_check import two_bridge_link

CASES = [
    ([1, 1], 5),
    ([2, 2], 10),
    ([3, 1], 9),
    ([1, 2, 3], 22),
    ([5, 5], 37),
    ([2, 1, 1, 4], 39),
    ([1] * 6, 34),
    ([4, 2, 7, 1, 3, 2], 1176),
    ([1, 9, 2, 1, 5, 1, 1, 3], 3310),
]


def volume(link):
    manifold = link.exterior()
    for _ in range(60):
        if manifold.solution_type() == "all tetrahedra positively oriented":
            return float(manifold.volume())
        manifold.randomize()
    raise ArithmeticError("no positively oriented triangulation found")


def main():
    print("word | q' | N(q'/p) | D(p/q') | 2P")
    for word, denominator in CASES:
        x, link = two_bridge_link(word)
        if x.denominator != denominator:
            raise ArithmeticError(f"unexpected denominator for {word}: {x}")
        other = spherogram.RationalTangle(
            x.numerator, x.denominator
        ).denominator_closure()
        v, w, expected = volume(link), volume(other), 2 * P(word)
        if not all(math.isclose(y, expected, abs_tol=1e-8, rel_tol=0) for y in (v, w)):
            raise ArithmeticError(f"closure mismatch for {word}: {v}, {w}, {expected}")
        print(f"{word} | {denominator} | {v:.9f} | {w:.9f} | {expected:.9f}")
    print(f"Passed {len(CASES)} words with absolute tolerance 1e-8")


if __name__ == "__main__":
    main()
