#!/usr/bin/env python3.12
"""Prepara el universo (p,K,m)=(13,2,3) sobre Z/169 y las orbidas de permutacion de columnas."""
import sys, itertools, time, json
from collections import Counter
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "r24"))
import sonda_h_ronda24 as S
Q = 169
t0 = time.time()
forms = []
for line in open(HERE / "p13_forms.txt"):
    v = tuple(map(int, line.split()))
    forms.append(tuple(tuple(v[3*r+c] for c in range(3)) for r in range(3)))
forms = sorted(set(forms))
print("forms", len(forms), "t", round(time.time()-t0, 1), flush=True)
fi = {H: i for i, H in enumerate(forms)}
perms = list(itertools.permutations(range(3)))
def canon(H): return S.canonical_hnf(H, Q)
seen = set(); reps = []; members = {}; sizes = Counter()
t1 = time.time()
for H in forms:
    if H in seen: continue
    comp = set(); stack = [H]
    while stack:
        x = stack.pop()
        if x in comp: continue
        comp.add(x)
        for pms in perms:
            M = tuple(tuple(x[r][pms[c]] for c in range(3)) for r in range(3))
            y = canon(M)
            if y not in comp:
                stack.append(y)
    seen |= comp
    rid = len(reps); reps.append(H)
    members[str(rid)] = sorted(fi[c] for c in comp)
    sizes[len(comp)] += 1
print("reps", len(reps), "sizes", dict(sorted(sizes.items())), "t", round(time.time()-t1, 1), flush=True)
with open(HERE / "p13_colperm_reps.txt", "w") as f:
    for rid, H in enumerate(reps):
        f.write("%d %s\n" % (rid, " ".join(str(x) for row in H for x in row)))
json.dump({"n_forms": len(forms), "n_reps": len(reps),
           "orbit_sizes": {str(k): v for k, v in sorted(sizes.items())},
           "members": members}, open(HERE / "p13_colperm_map.json", "w"))
with open(HERE / "p13_forms_indexed.txt", "w") as f:
    for i, H in enumerate(forms):
        f.write("%d %s\n" % (i, " ".join(str(x) for row in H for x in row)))
print("DONE", round(time.time()-t0, 1), flush=True)
