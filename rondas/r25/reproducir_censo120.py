#!/usr/bin/env python3.12
# -*- coding: utf-8 -*-
"""Recomputa los 120 subgrupos de R24 corregida (d=5) y compara el JSON.

Uso: python3.12 -B reproducir_censo120.py
Requiere las 72 clases y el JSON censo120_correcto.json de R24 corregida.
"""
from __future__ import annotations

import importlib.util
import itertools
import json
import math
import os
import sys
from collections import Counter, defaultdict
from multiprocessing import get_context
from pathlib import Path

HERE = Path(__file__).resolve().parent


def pick_dir(names):
    for n in names:
        p = (HERE.parent / n).resolve()
        if p.is_dir():
            return p
    raise RuntimeError("no encontrado: %r bajo %s" % (names, HERE.parent))


BASE = pick_dir(["r24", "nota_h_ronda24_frontera_mansa_p5"])
spec = importlib.util.spec_from_file_location("r24c", BASE / "sonda_h_ronda24.py")
S = importlib.util.module_from_spec(spec)
spec.loader.exec_module(S)

forms = S.enumerate_forms(5, 2, 3)
assert len(forms) == 2607
form_index = {H: i for i, H in enumerate(forms)}
with open(BASE / "clases_r16_2607.json", encoding="utf-8") as f:
    cj = json.load(f)
labels = [c["label"] for c in cj["classes"]]
lid = {l: i for i, l in enumerate(labels)}
class_of = {}
for c in cj["classes"]:
    for H in c["members"]:
        class_of[tuple(tuple(x for x in row) for row in H)] = c["label"]
class_id = [lid[class_of[H]] for H in forms]
U = [x for x in range(1, 25) if math.gcd(x, 25) == 1]
tame_exp = [pow(7, k, 25) for k in range(4)]
bock_exp = [pow(6, k, 25) for k in range(5)]
proj_reps = sorted({S.proj_norm(g) for g in itertools.product(U, repeat=3)})
actions = {g: [form_index[S.scaled_hnf(H, 25, list(g), 3)] for H in forms]
           for g in proj_reps}
sig_groups = defaultdict(list)
for i in range(2607):
    sig = bytes(class_id[actions[g][i]] for g in proj_reps)
    sig_groups[sig].append(i)
blocks = sorted(sig_groups.values(), key=lambda b: (len(b), min(b)))
assert len(blocks) == 2186
block_of = [0] * 2607
for bi, b in enumerate(blocks):
    for i in b:
        block_of[i] = bi
sat = {i for i, H in enumerate(forms)
       if S.valuaciones_minores(H, 5, 2, 3)[0] == (0, 0, 2)}
assert len(sat) == 775
subs4 = S.all_subgroups_c4sq()
assert len(subs4) == 15


def add5(x, y):
    return ((x[0] + y[0]) % 5, (x[1] + y[1]) % 5)


def close5(gens):
    seen = {(0, 0)}
    st = [(0, 0)]
    for g in gens:
        st.append(g)
        seen.add(g)
    while st:
        x = st.pop()
        for g in gens:
            y = add5(x, g)
            if y not in seen:
                seen.add(y)
                st.append(y)
    return frozenset(seen)


subs5 = {frozenset([(0, 0)])}
lines = set()
for a in range(5):
    for b in range(5):
        if (a, b) != (0, 0):
            lines.add(close5([(a, b)]))
assert len(lines) == 6
subs5 |= lines
subs5.add(frozenset((a, b) for a in range(5) for b in range(5)))
subs5 = sorted(subs5, key=lambda s: (len(s), sorted(s)))
assert len(subs5) == 8

jobs = []
for S4 in subs4:
    l4 = S.subgroup_label_c4sq(S4)
    for S5 in subs5:
        G = set()
        for (a1, a2) in S4:
            for (b1, b2) in S5:
                G.add((1, (tame_exp[a1] * bock_exp[b1]) % 25,
                       (tame_exp[a2] * bock_exp[b2]) % 25))
        assert len(G) == len(S4) * len(S5)
        jobs.append((l4, len(S4), len(S5), sorted(G)))


def work(job):
    l4, h4, h5, G = job
    comps, orbit_of = S.orbit_partition(G, actions, 2607)
    out = {"label4": l4, "H4": h4, "H5": h5, "ord": len(G)}
    for sname, sidx in [("u", set(range(2607))), ("s", sat)]:
        st = S.incidence_stats(sidx, block_of, orbit_of)
        out[sname] = {
            "passed": bool(st["all_rectangular"] and st["all_weight_const"]),
            "beta": st["beta"], "rect": st["all_rectangular"],
            "wc": st["all_weight_const"], "star": st["star_forest"],
        }
    return out


def main():
    ctx = get_context("fork")
    with ctx.Pool(8) as pool:
        res = pool.map(work, jobs)
    got = Counter(
        (r["ord"], r["label4"], r["H4"], r["H5"], r["u"]["passed"],
         r["s"]["passed"], r["u"]["beta"], r["s"]["beta"],
         r["u"]["rect"], r["u"]["wc"], r["u"]["star"]) for r in res)
    with open(BASE / "censo120_correcto.json", encoding="utf-8") as f:
        expj = json.load(f)
    exp = Counter(
        (r["ord"], r["label4"], r["H4"], r["H5"], r["passed"],
         r["passed_sat"], r["beta"], r["beta_sat"], r["rect"], r["wc"],
         r["star"]) for r in expj["subgrupos"])
    ok = (got == exp and sum(1 for r in res if r["u"]["passed"]) == 24)
    print("// censo 120 recomputado: %d grupos; pasan=%d; fallan=%d"
          % (len(res), sum(1 for r in res if r["u"]["passed"]),
             sum(1 for r in res if not r["u"]["passed"])))
    print("// etiquetas H4 que pasan:", sorted(
        Counter(r["label4"] for r in res if r["u"]["passed"]).items()))
    print("// CENSO120_OK" if ok else "// CENSO120_FALLA")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
