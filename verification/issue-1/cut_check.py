"""Checks the model against gauss_volume.c and tests the cut estimate (5) on random words.
Usage: python3 cut_check.py <trials> [path to gv]   (build gv from experiments/issue-17-entropy-volume/gauss/gauss_volume.c)
"""
import sys, subprocess, random
import numpy as np
from math import pi
from angle_model import T, P, lob
GV = sys.argv[2] if len(sys.argv) > 2 else "./gv"
def main():
    v3=2*lob(pi/3)*1.5; v8=8*lob(pi/4)
    print("v3",v3,"v8",v8)
    for w in ([1,1],[2,2],[3,1],[3,1,1,1,4,1,14,3]):
        gv=subprocess.run([GV,"word"]+list(map(str,w)),capture_output=True,text=True).stdout.split("T=")[1].split()[0]
        print(w,"T model",round(T(w),9),"gv",gv)
    print("P single block",[round(P([a]),9) for a in (1,2,5)])
    Cc=5*v3+6*v8; random.seed(1); worst_cut=0; worst_cyc=0; neg=0
    def digit():
        r=random.random(); 
        return random.choice([1,1,1,2,2,3,5,9,20]) if r<0.9 else random.randint(1,40)
    for trial in range(int(sys.argv[1])):
        u=[digit() for _ in range(random.randint(1,4))]; v=[digit() for _ in range(random.randint(1,4))]
        if sum(u)+sum(v)>70: continue
        d=P(u+v)-P(u)-P(v); worst_cut=max(worst_cut,d); neg=min(neg,d)
        w=u+v
        if len(w)%2==0:
            e=T(w)-P(w); worst_cyc=max(worst_cyc,e); neg=min(neg,e)
    print("C",Cc,"max P(uv)-P(u)-P(v)",worst_cut,"max T-P",worst_cyc,"min",neg)

if __name__ == "__main__":
    main()
