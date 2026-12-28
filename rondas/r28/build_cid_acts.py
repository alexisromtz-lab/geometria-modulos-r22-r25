#!/usr/bin/env python3.12
import sys, json, time, collections, math
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "r24"))
import sonda_h_ronda24 as S
P, K, M, Q = 13, 2, 3, 169
t0 = time.time()
forms = []
for line in open(HERE / "p13_forms_indexed.txt"):
    p = line.split(); idx = int(p[0]); v = list(map(int, p[1:]))
    assert idx == len(forms)
    forms.append(tuple(tuple(v[3*r+c] for c in range(3)) for r in range(3)))
n = len(forms); fi = {H: i for i, H in enumerate(forms)}
cm = json.load(open(HERE / "p13_colperm_map.json")); members = {int(k): v for k, v in cm["members"].items()}
rows = {}
for l in open(HERE / "p13_nonsig_sig_all.txt"):
    p = l.split(); rows[int(p[0])] = (int(p[1]), p[2])
keys = collections.defaultdict(list)
for rid, k in rows.items(): keys[k].append(rid)
keylist = sorted(keys.keys(), key=lambda k: (k[0], k[1])); keyid = {k: i for i, k in enumerate(keylist)}
heavy_reps = set(json.load(open(HERE / "p13_heavy_reps.json")))
HEAVY = len(keylist)
cid = np.empty(n, dtype=np.uint8); seen = np.zeros(n, dtype=bool)
for k, rids in keys.items():
    lab = keyid[k]
    for rid in rids:
        for i in members[rid]:
            assert not seen[i]; seen[i] = True; cid[i] = lab
for rid in heavy_reps:
    for i in members[rid]:
        assert not seen[i]; seen[i] = True; cid[i] = HEAVY
assert seen.all()
print("classes", len(keylist) + 1, "heavy_label", HEAVY, "assigned", int(seen.sum()), flush=True)
cid.tofile(HERE / "p13_cid.bin")
# primitive root g=2 of U(169)
g = 2
phi = Q - Q // P
seen_u = set(); x = 1
for _ in range(phi):
    seen_u.add(x); x = (x * g) % Q
assert len(seen_u) == phi and x == 1, "g not primitive"
print("g", g, "phi", phi, flush=True)
def scaled(H, vec): return S.scaled_hnf(H, Q, list(vec), M)
act1 = np.array([fi[scaled(H, (1, g, 1))] for H in forms], dtype=np.int32)
act2 = np.array([fi[scaled(H, (1, 1, g))] for H in forms], dtype=np.int32)
act1.tofile(HERE / "p13_act1.bin"); act2.tofile(HERE / "p13_act2.bin")
print("acts saved t", round(time.time() - t0, 1), flush=True)
