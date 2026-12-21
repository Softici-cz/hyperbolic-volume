"""Cross-check the C solver and test both inequalities in (5) on short words.

Run python3 cut_check.py 400 ./gv after compiling gauss_volume.c.
"""

import argparse
import random
import subprocess
from functools import lru_cache
from math import isfinite, pi

from angle_model import P, T, lob


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trials", type=int)
    parser.add_argument("solver", nargs="?", default="./gv")
    parser.add_argument(
        "--snappy",
        action="store_true",
        help="compare every non-flat open word with the link volume",
    )
    args = parser.parse_args()
    if args.trials < 1:
        parser.error("trials must be positive")

    v3, v8 = 3 * lob(pi / 3), 8 * lob(pi / 4)
    bound = 5 * v3 + 6 * v8
    print(f"v3 {v3:.12f} v8 {v8:.12f}")
    for word in ([1, 1], [2, 2], [3, 1], [3, 1, 1, 1, 4, 1, 14, 3]):
        out = subprocess.check_output([args.solver, "word", *map(str, word)], text=True)
        reference = float(out.split("T=")[1].split()[0])
        value = T(word)
        print(word, f"T model {value:.9f} gv {reference:.12f}")
        if not isfinite(reference) or abs(value - reference) > 1e-8:
            raise ArithmeticError(f"solver mismatch for {word}")
    if any(P(w) != 0 for w in ([], [1], [2], [5])):
        raise ArithmeticError("expected an exactly flat block")
    print("Empty and single-block checks passed")

    rng = random.Random(1)

    def digit():
        if rng.random() < 0.9:
            return rng.choice([1, 1, 1, 2, 2, 3, 5, 9, 20])
        return rng.randint(1, 40)

    cuts, cycles = [], []
    checked = 0

    @lru_cache(maxsize=2048)
    def open_volume(word):
        nonlocal checked
        value = P(word)
        if args.snappy and len(word) >= 2:
            from link_check import two_bridge_link

            manifold = two_bridge_link(word)[1].exterior()
            usable = (
                "all tetrahedra positively oriented",
                "contains negatively oriented tetrahedra",
            )
            for _ in range(40):
                if manifold.solution_type() in usable:
                    break
                manifold.randomize()
            if manifold.solution_type() not in usable:
                raise ArithmeticError(f"unusable SnapPy triangulation for {word}")
            volume = float(manifold.volume())
            if not isfinite(volume) or abs(2 * value - volume) > 1e-7:
                raise ArithmeticError(
                    f"2P mismatch for {word}: {2 * value} vs {volume}"
                )
            checked += 1
        return value

    def record(values, difference):
        if not -1e-8 <= difference <= bound + 1e-8:
            raise ArithmeticError(f"bound failed for {u} | {v}: {difference}")
        values.append(difference)

    for _ in range(args.trials):
        u = tuple(digit() for _ in range(rng.randint(1, 4)))
        v = tuple(digit() for _ in range(rng.randint(1, 4)))
        w = u + v
        if sum(w) > 70:
            continue
        joint = open_volume(w)
        record(cuts, joint - open_volume(u) - open_volume(v))
        if len(w) % 2 == 0:
            record(cycles, T(w) - joint)
    if args.snappy:
        print(f"SnapPy cross-checks of 2P: {checked} words, absolute tolerance 1e-7")
    print(f"C {bound:.6f} draws {args.trials} skipped {args.trials - len(cuts)}")
    for title, values in (("P(uv)-P(u)-P(v)", cuts), ("T-P", cycles)):
        if values:
            print(
                f"{title} n={len(values)} min={min(values):.6f} max={max(values):.6f}"
            )


if __name__ == "__main__":
    main()
