#!/usr/bin/env python3.12
import json
from collections import Counter

reps = [l.strip() for l in open("p13_colperm_reps.txt")]
non = []; heavy = []
for l in reps:
    r = l.split(); v = list(map(int, r[1:])); d = (v[0], v[4], v[8])
    is_heavy = False
    if d == (1, 1, 169):
        a = v[2]; b = v[5]
        is_heavy = not (a == 0 or b == 0 or (a + b) % 169 == 1)
    (heavy if is_heavy else non).append(l)
open("p13_nonsig_reps.txt", "w").write("\n".join(non) + "\n")
json.dump([int(l.split()[0]) for l in heavy], open("p13_heavy_reps.json", "w"))
print("reps total", len(reps), "nonheavy", len(non), "heavy", len(heavy))
print("diag hist all:", Counter((lambda v: (v[0], v[4], v[8]))(list(map(int, l.split()[1:]))) for l in reps).most_common())
print("diag hist heavy:", Counter((lambda v: (v[0], v[4], v[8]))(list(map(int, l.split()[1:]))) for l in heavy).most_common())
