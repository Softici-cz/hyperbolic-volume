"""Small regression and input checks for the independent issue 17 solvers."""
from math import comb, isclose
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent


def run(program, *args, data="", expected=0):
    proc = subprocess.run([program, *args], input=data, capture_output=True,
                          text=True, timeout=30)
    if proc.returncode != expected:
        raise RuntimeError(f"{program.name} {args} exited {proc.returncode}\n{proc.stderr}")
    return proc.stdout.splitlines()


def check(value, expected):
    if not isclose(float(value), expected, rel_tol=0, abs_tol=2e-12):
        raise ArithmeticError(f"expected {expected}, found {value}")


def main():
    with tempfile.TemporaryDirectory() as work:
        gf = Path(work) / "gf"
        lb = Path(work) / "localbound"
        for target in gf, lb:
            subprocess.run(["gcc", "-O3", "-std=c11", "-Wall", "-Wextra",
                            str(ROOT / (target.name + ".c")), "-o", target, "-lm"],
                           check=True)
        words = run(gf, "words", data="11 22\n1122\n")
        for line, volume in zip(words, [2.0298832128193, 3.6638623767089, 5.6253782495666],
                                strict=True):
            check(line.split()[2][2:], volume)
        if len(run(gf, "wdump", data="2"*64)[0].split()) != 3+128:
            raise ArithmeticError("expected 128 layers")
        summary = run(gf, "cyc", "8")
        check(summary[0].split("=")[-1], 1.85775385173413)
        check(summary[1].split(" = ")[1].split()[0], 0.034183669980781)
        check(summary[2].split(" = ")[1].split()[0], 0.090064005657516)
        if [int(s.split()[3]) for s in summary[3:]] != [comb(8, j) for j in range(9)]:
            raise ArithmeticError("cyclic multiplicity mismatch")
        check(run(gf, "open", "6")[0].split("=")[-1], 6.8804647061801)
        for sign, value in (("1", 1.859326291190), ("-1", 1.855769235305)):
            check(run(gf, "parity", "6", sign)[0].split("=")[-1], value)
        bounds = run(lb, "3")[-1].split()
        check(bounds[1], 1.85765912496436)
        check(bounds[5], 1.85898898749505)

        for args in ((), ("cyc",), ("cyc", "3"), ("cyc", "32"), ("open", "0"),
                     ("open", "2x"), ("parity", "8", "1"), ("parity", "6", "0"),
                     ("parity", "48", "-1"), ("unknown", "4")):
            run(gf, *args, expected=2)
        for mode in ("words", "wdump"):
            for data in ("10", "1x", "111", "2"*66, "1"*130):
                run(gf, mode, data=data, expected=2)
        for args in ((), ("0",), ("-1",), ("16",), ("1x",), ("1", "extra")):
            run(lb, *args, expected=2)
        print("Volumes, switch bounds, multiplicities, parity, local bounds and input checks passed.")


if __name__ == "__main__":
    main()
