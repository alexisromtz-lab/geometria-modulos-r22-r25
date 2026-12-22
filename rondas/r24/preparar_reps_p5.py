#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Genera las 505 orbitas de permutacion de columnas de (5,2,3)."""
import itertools
import json
from collections import Counter
import sonda_h_ronda24 as S

def main():
    forms = S.enumerate_forms(5, 2, 3)
    fset = set(forms)
    def canon(M, q=25):
        return S.canonical_hnf([[x % q for x in row] for row in M], q)
    def act_perm(H):
        out = set()
        for perm in itertools.permutations(range(3)):
            M = [[H[r][perm[c]] for c in range(3)] for r in range(3)]
            y = canon(M, 25)
            if y not in fset:
                raise RuntimeError(("fuera del universo", H, perm, y))
            out.add(y)
        return out
    seen = set()
    reps = []
    members = {}
    for H in forms:
        if H in seen:
            continue
        stack = [H]
        comp = set()
        while stack:
            x = stack.pop()
            if x in comp:
                continue
            comp.add(x)
            for y in act_perm(x):
                if y not in comp:
                    stack.append(y)
        seen |= comp
        rid = len(reps)
        reps.append(H)
        members[str(rid)] = [list(map(list, c)) for c in sorted(comp)]
    assert len(forms) == 2607 and len(reps) == 505
    open("p5_colperm_reps.txt", "w").write(
        "\n".join("%d %s" % (i, " ".join(str(x) for row in H for x in row))
                  for i, H in enumerate(reps)) + "\n")
    json.dump({"n_forms": len(forms), "n_reps": len(reps),
               "reps": [list(map(list, H)) for H in reps],
               "members": members}, open("p5_colperm_map.json", "w"))
    print("forms=%d reps=%d sizes=%s" % (
        len(forms), len(reps),
        dict(sorted(Counter(len(v) for v in members.values()).items()))))

if __name__ == "__main__":
    main()
