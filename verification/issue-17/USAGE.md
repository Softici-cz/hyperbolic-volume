# Quick checks for the independent volume solvers

**English** · [Česky](USAGE.cs.md) · [Verification report](README.md) · [Project overview](../../README.md)

From the repository root, run the following command on 64-bit Linux with GCC and Python 3.10 or later.

```sh
python3 verification/issue-17/quick_check.py
```

The script compiles both programs in a temporary directory. It checks the volumes of three words, the extreme losses per switch, multiplicities for all 256 words of length eight, an open chain, both parity sources, local bounds at radius three and the handling of invalid input. It runs offline using the Python standard library and calculates the outputs from scratch. A [separate computation for Note 27](../../experiments/issue-17-entropy-volume/density/README.md#full-integer-computation) produces the full integer certificate.

## Manual checks

Run these commands from this directory.

```sh
gcc -O3 -std=c11 gf.c -o gf -lm
gcc -O3 -std=c11 localbound.c -o localbound -lm
printf '11\n22\n1122\n' | ./gf words
./gf cyc 8
./gf open 6
./gf parity 6 -1
./localbound 3
```

The commands in [run.sh](run.sh) remain valid. An invalid argument or word returns exit code 2. A solver failure stops the computation. Programs reading the output should check the exit code. **Run the full script in a working copy** if you want to compare results with the archive, since it overwrites the output files.

| Command | Accepted input |
|:--|:--|
| `gf words`, `gf wdump` | Whitespace-separated words. Each must contain an even number of digits from 1 through 9 with a sum at most 128. In `words` mode, $P=-1$ is a placeholder for a word containing a digit greater than 2. |
| `gf cyc k`, `gf open k` | Even $k$ from 2 through 30. The enumeration covers $2^k$ words. |
| `gf parity k eta` | A multiple of six from 6 through 42 for $k$. The sign is `1`, `+1` or `-1`. |
| `localbound h` | Integer $h$ from 1 through 15 on 64-bit Linux. The window count is $2^{2h+5}$. |

The input limits follow from array sizes and integer types. Near the upper limits, a run may require tens of gigabytes of memory or a long computation. The reference suite uses $k\le20$ and $h\le8$.
