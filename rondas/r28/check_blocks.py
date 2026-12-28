#!/usr/bin/env python3
import numpy as np, json, itertools, collections, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "r24"))
import sonda_h_ronda24 as S
Q = 169
forms = []
for line in open(HERE / "p13_forms_indexed.txt"):
    p = line.split(); v = list(map(int, p[1:]))
    forms.append(tuple(tuple(v[3*r+c] for c in range(3)) for r in range(3)))
n = len(forms); fi = {H: i for i, H in enumerate(forms)}
cid = np.fromfile(HERE / "p13_cid.bin", dtype=np.uint8)
act1 = np.fromfile(HERE / "p13_act1.bin", dtype=np.int32); act2 = np.fromfile(HERE / "p13_act2.bin", dtype=np.int32)
block_of = np.fromfile(HERE / "p13_block_of.bin", dtype=np.int32)
print("n", n, "blocks", block_of.max()+1)
sizes = np.bincount(block_of)
print("size hist", dict(collections.Counter(sizes.tolist())))
special = np.flatnonzero(sizes == 72).tolist()
regular = np.flatnonzero(sizes == 432).tolist()
print("special blocks", special, "regular", regular)
# equivariance under act1, act2 and random W elements
def equiv(act, name):
    img = block_of[act]
    # check: for each block, all images equal
    order = np.argsort(block_of)
    bs = block_of[order]; im = img[order]
    # boundary positions
    br = np.flatnonzero(np.r_[True, bs[1:] != bs[:-1]])
    starts = br; ends = np.r_[br[1:], n]
    ok = True
    img_of_block = np.empty(len(starts), dtype=np.int32)
    for k, (s, e) in enumerate(zip(starts, ends)):
        vals = im[s:e]
        if vals.min() != vals.max(): ok = False; break
        img_of_block[bs[s]] = vals[0]
    # bijection on blocks?
    bij = len(np.unique(img_of_block)) == len(img_of_block)
    print("equiv", name, "ok", ok, "bijection", bij)
    return ok and bij
assert equiv(act1, "act1")
assert equiv(act2, "act2")
for A, B in [(1,1),(13,0),(0,13),(77,9),(155,1),(5,42)]:
    # compose P1[A] then P2[B] iteratively
    cur = np.arange(n)
    for _ in range(A): cur = act1[cur]
    for _ in range(B): cur = act2[cur]
    assert equiv(cur, "g(%d,%d)" % (A,B))
# S3 column permutations on forms
perms = list(itertools.permutations(range(3)))
s3_dest = []
for pms in perms:
    dest = np.empty(n, dtype=np.int32)
    for i, H in enumerate(forms):
        M = tuple(tuple(H[r][pms[c]] for c in range(3)) for r in range(3))
        dest[i] = fi[S.canonical_hnf(M, Q)]
    s3_dest.append(dest)
for b in special + regular:
    idxs = np.flatnonzero(block_of == b)
    stab = [bool(np.all(block_of[s3_dest[k][idxs]] == b)) for k in range(6)]
    print("block", b, "size", len(idxs), "S3-stable", all(stab), stab)
    print("  heavy count", int(np.sum(cid[idxs] == 68)), "classes", dict(collections.Counter(cid[idxs].tolist())))
    # chambers under S3
    idxset = set(idxs.tolist())
    seen = set(); comps = []
    for x in idxs:
        x = int(x)
        if x in seen: continue
        st = [x]; comp = {x}; seen.add(x)
        while st:
            y = st.pop()
            for k in range(6):
                z = int(s3_dest[k][y])
                if z not in comp: comp.add(z); seen.add(z); st.append(z)
        comps.append(len(comp))
    print("  S3 orbits inside block:", sorted(comps))
# check whether special blocks are sets of forms sharing blocks? print number of blocks per class etc
for b in special:
    idxs = np.flatnonzero(block_of == b)
    print("special", b, "classes histogram", dict(collections.Counter(cid[idxs].tolist())))
