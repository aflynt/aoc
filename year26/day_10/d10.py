
from daylib import *

fnames = [
    "ex01.txt",
    "in01.txt"
    ]

with open(fnames[-1], "r") as f:
    res = f.read()
    ps = res.split("\n\n")

    GS = []

    for p in ps:
        G = []
        lines = p.splitlines()
        for line in lines:
            cs = []
            for c in line:
                cs.append(c)
            G.append(cs)
        GS.append(G)

GPROD = 1

for G in GS:
    r = 1
    cs = [G[r][c] for c in range(len(G[0]))]
    rcs = []
    for ci,char in enumerate(cs):
        if char == "@":
            rcs.append((r,ci))
    ns = [i for i in range(len(G[0]))]
    for n in ns:
        if n%10 == 0:
            c = "_"
        else:
            c =f"{n%10}"
        print(f"{c}",end="")
    print()

    GSUM = 0
    for rc in rcs:
        ms = min_steps(G, rc)
        GSUM += ms
        print(f"min: {ms} for rc:{rc}")
    print_grid(G)
    print(f"GSUM = {GSUM}")
    GPROD *= GSUM

print(f"GPROD = {GPROD}")
