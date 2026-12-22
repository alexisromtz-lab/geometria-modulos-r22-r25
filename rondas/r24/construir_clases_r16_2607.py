#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Agrupa las firmas R16 (n_modules, firma) de las 505 orbitas y expande
a las 2607 formas de (5,2,3)."""
import json
from collections import defaultdict

def main():
    cm = json.load(open("p5_colperm_map.json"))
    sig = {}
    for line in open("p5_reps_sig.txt"):
        rid, n, h = line.split()
        sig[int(rid)] = (int(n), h)
    assert len(sig) == 505
    groups = defaultdict(list)
    for rid, key in sig.items():
        groups[key].append(rid)
    labels = {}
    class_of = {}
    for ci, ((n, h), rids) in enumerate(
            sorted(groups.items(), key=lambda kv: (kv[0][0], kv[0][1]))):
        lab = "P5F%03d" % ci
        forms = []
        for rid in sorted(rids):
            for H in cm["members"][str(rid)]:
                Ht = tuple(tuple(x) for x in H)
                forms.append(Ht)
                class_of[Ht] = lab
        labels[lab] = {"n_modules": n, "sig": h, "n_reps": len(rids),
                       "n_forms": len(forms)}
    # reconstruir el JSON compacto classes
    classes = []
    byl = defaultdict(list)
    for H, lab in class_of.items():
        byl[lab].append(H)
    for lab in sorted(labels):
        info = labels[lab]
        classes.append({
            "label": lab,
            "n_modules": info["n_modules"],
            "iso_sig_compressed_sha256": info["sig"],
            "size": info["n_forms"],
            "members": [[list(r) for r in H] for H in sorted(byl[lab])],
        })
    out = {"p": 5, "K": 2, "m": 3, "q": 25, "n_forms": 2607,
           "n_classes": len(classes), "classes": classes}
    json.dump(out, open("clases_r16_2607.json", "w"), sort_keys=True)
    print("classes=%d forms=%d" % (len(classes), len(class_of)))

if __name__ == "__main__":
    main()
