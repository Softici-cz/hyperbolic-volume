#!/bin/sh
# Reprodukce: vse bezi na 1 jadre; nejdelsi kroky: gf cyc 20 (~2 min CPU), gf open 18 (~3 min), localbound 8 (~3 min).
set -e
gcc -O3 -march=native -o gf gf.c -lm
gcc -O3 -march=native -o localbound localbound.c -lm
./gf selftest
python3 snappy_check.py   > snappy_check.txt     # vyzaduje snappy (pip install snappy)
python3 snappy_ratio.py   > snappy_ratio.txt
for k in 2 4 6 8 10 12 14 16 18 20; do ./gf cyc $k  > cyc_$k.txt;  done
for k in 2 4 6 8 10 12 14 16 18;    do ./gf open $k > open_$k.txt; done
for h in 7 8; do ./localbound $h > lb_$h.txt; done
(for k in 6 12 18; do for e in 1 -1; do ./gf parity $k $e; done; done) > parity.txt
python3 extrap.py          > extrap.txt
python3 structure_check.py > structure_check.txt
python3 defect.py          > defect.txt
python3 det_density.py     > det_density.txt
