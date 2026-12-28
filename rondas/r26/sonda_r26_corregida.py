#!/usr/bin/env python3.12
# -*- coding: utf-8 -*-
"""R26 corregida: (p,K,m)=(2,2,3), nivel q=p^K=4, anillo Z/p^{K+1}=Z/8.

Corrige el parametro e del generador R16: la convencion de R18 fija
R6Z = ZMod(2,3) = Z/8 (level 4), por lo que closure_sig debe invocarse con
e=K+1=3 (no e=2). Se compara e=3 (modelo correcto) con e=2 (el artefacto
que produjo la falsacion de R26) y se audita para cada subgrupo H <= G:

  (L1) equivariancia R16: g(B) es un bloque para todo g in G;
  (L2) |orbit(x)| = |H : Stab_H(x)|;
  (L3) si k_b = |H-orbit del bloque b|, entonces w(b,o) * k_b = |orbit(o)|,
       es decir w = |H : Stab_H(x)| / k_b.
  (L4) weight_const falla sii una componente mezcla cocientes distintos.
"""

from __future__ import annotations

import hashlib
import importlib.util
import itertools
import json
import subprocess
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("B", HERE / "base_geometria.py")
B = importlib.util.module_from_spec(spec)
spec.loader.exec_module(B)

P, K, M, Q = 2, 2, 3, 4          # level q = p^K = 4
E_OK = K + 1                      # ring exponent: Z/8
E_BAD = 2                         # ring exponent used by R26 (Z/4)
B.P, B.K, B.M, B.Q = P, K, M, Q


def sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def build_classes(forms, e):
    n = len(forms)
    forms_txt = HERE / ("p2_forms_e%d.txt" % e)
    sig_txt = HERE / ("p2_sig_e%d.txt" % e)
    if not forms_txt.exists():
        forms_txt.write_text(
            "\n".join(
                "%d %s" % (i, " ".join(str(x) for row in H for x in row))
                for i, H in enumerate(forms)
            ) + "\n", encoding="utf-8",
        )
    subprocess.run(
        [str(HERE / "closure_sig"), str(P), str(e), str(forms_txt),
         str(sig_txt), "8"], check=True,
    )
    sig = {}
    for line in sig_txt.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        rid, nmod, h = line.split()
        sig[int(rid)] = (int(nmod), h)
    assert len(sig) == n
    keys = sorted(set(sig.values()))
    lab_id = {k: i for i, k in enumerate(keys)}
    class_id = [lab_id[sig[i]] for i in range(n)]
    return {
        "e": e,
        "n_classes": len(keys),
        "classes": keys,
        "class_id": class_id,
        "class_sizes": dict(sorted(Counter(Counter(class_id).values()).items())),
        "sig_sha256": sha256_file(sig_txt),
    }


def build_model(forms, n, cid, proj, actions):
    sig_groups = defaultdict(list)
    for i in range(n):
        s = bytes(cid[actions[g][i]] for g in proj)
        sig_groups[s].append(i)
    blocks = sorted(sig_groups.values(), key=lambda b: (len(b), min(b)))
    block_of = [0] * n
    for bi, b in enumerate(blocks):
        for i in b:
            block_of[i] = bi
    return blocks, block_of


def closure_proj(gens):
    ident = (1, 1, 1)
    seen = {ident}
    st = [ident] + list(gens)
    for g in gens:
        seen.add(g)
    while st:
        x = st.pop()
        for g in gens:
            y = (1, (x[1] * g[1]) % Q, (x[2] * g[2]) % Q)
            if y not in seen:
                seen.add(y)
                st.append(y)
    return sorted(seen)


def label_subgroup(S):
    if len(S) == 1:
        return "1"
    if len(S) == 4:
        return "C2^2"
    g = sorted(x for x in S if x != (1, 1, 1))[0]
    return "C2_line<%d,%d>" % (g[1], g[2])


def audit_one(forms, n, blocks, block_of, actions, G, subset_idx, orbit_of,
              comps):
    # orbit -> orbit size and stabilizers
    orbit_stab = {}
    orbit_blocks = {}
    orbit_block_counts = {}
    for oi, orb in enumerate(comps):
        sizes = set()
        for x in orb:
            stab = sum(1 for g in G if actions[g][x] == x)
            sizes.add(stab)
        assert len(sizes) == 1, ("stabilizer varies on orbit", oi, sizes)
        stab = next(iter(sizes))
        index = len(G) // stab
        assert len(orb) == index, (len(orb), index)
        orbit_stab[oi] = {"stab": stab, "index": index, "orbit_size": len(orb)}
        bc = Counter(block_of[x] for x in orb)
        orbit_blocks[oi] = sorted(bc)
        orbit_block_counts[oi] = dict(bc)

    # block-orbit sizes under H (on full blocks)
    kb = {}
    for bi, blk in enumerate(blocks):
        imgs = {frozenset(actions[g][i] for i in blk) for g in G}
        kb[bi] = len(imgs)

    edges = Counter((block_of[i], orbit_of[i]) for i in subset_idx)
    patterns = Counter()
    weights = Counter()
    ok_L2 = ok_L3 = ok_L4 = 0
    mixed_components = []
    for (bi, oi), w in edges.items():
        st = orbit_stab[oi]
        k = kb[bi]
        assert st["index"] % k == 0, (bi, oi, st, k)
        assert w * k == st["orbit_size"], (bi, oi, w, k, st)
        # all blocks touched by the orbit must have the same intersection size
        counts = set(orbit_block_counts[oi].values())
        assert counts == {w}, (bi, oi, counts, w)
        ok_L2 += 1
        ok_L3 += 1
        patterns[(k, st["orbit_size"], w, st["index"])] += 1
        weights[w] += 1
    # every edge count is consistent; weight_const of a component is now just
    # whether all its edges carry the same w (already captured by
    # incidence_stats). Mark components mixing different (w, index/k).
    # Recompute components from edges to attach mixed information.
    adjB = defaultdict(set)
    adjO = defaultdict(set)
    for bi, oi in edges:
        adjB[bi].add(oi)
        adjO[oi].add(bi)
    seen = set()
    for b0 in sorted({bi for bi, _ in edges}):
        if b0 in seen:
            continue
        stack = [b0]
        cb = {b0}
        co = set()
        seen.add(b0)
        while stack:
            bi = stack.pop()
            for oi in adjB[bi]:
                if oi not in co:
                    co.add(oi)
                    for bj in adjO[oi]:
                        if bj not in cb:
                            cb.add(bj)
                            seen.add(bj)
                            stack.append(bj)
        ws = [edges[(bi, oi)] for bi in cb for oi in adjB[bi]
              if oi in co]
        if len(set(ws)) > 1:
            mixed_components.append({
                "b": len(cb), "o": len(co),
                "weights": sorted(set(ws)),
                "indices": sorted({orbit_stab[oi]["index"] for oi in co}),
                "kb": sorted({kb[bi] for bi in cb}),
            })
        ok_L4 += 1
    return {
        "n_edges": len(edges),
        "edge_weights": {str(k): v for k, v in sorted(weights.items())},
        "patterns_kb_orb_w_index": {
            "%d,%d,%d,%d" % k: v for k, v in sorted(patterns.items())
        },
        "L2_orbit_eq_stab_index": ok_L2 == len(edges),
        "L3_w_times_kb_eq_orbit": ok_L3 == len(edges),
        "blocks_fixed_pointwise": all(
            block_of[actions[g][i]] == block_of[i]
            for g in G for i in range(n)
        ),
        "block_orbit_sizes": dict(sorted(Counter(kb.values()).items())),
        "mixed_components": mixed_components,
    }


def main():
    forms = B.enumerate_forms(P, K, M)
    n = len(forms)
    assert n == 129
    frag = HERE / "p2_forms_e2.txt"
    if not frag.exists():
        frag.write_text(
            "\n".join(
                "%d %s" % (i, " ".join(str(x) for row in H for x in row))
                for i, H in enumerate(forms)
            ) + "\n", encoding="utf-8",
        )
    fidx = {H: i for i, H in enumerate(forms)}
    proj = sorted({
        B.proj_norm(g) for g in itertools.product([1, 3], repeat=3)
    })
    assert len(proj) == 4
    actions = {
        g: [fidx[B.scaled_hnf(H, Q, list(g), M)] for H in forms]
        for g in proj
    }
    sat = sorted(
        i for i, H in enumerate(forms)
        if B.valuaciones_minores(H, P, K, M)[0] == (0, 0, 2)
    )
    assert len(sat) == 28

    subs = [("1", [(1, 1, 1)])]
    for g in [(1, 1, 3), (1, 3, 1), (1, 3, 3)]:
        subs.append((label_subgroup(closure_proj([g])), closure_proj([g])))
    subs.append(("C2^2", proj))
    assert len(subs) == 5
    assert {label for label, _ in subs} == {
        "1", "C2_line<1,3>", "C2_line<3,1>", "C2_line<3,3>", "C2^2"}

    subset_idx = {"universo_129": list(range(n)), "saturado_28": sat}

    out = {
        "meta": {
            "ronda": "R26 corregida",
            "fecha": "2026-12-22",
            "p": P, "K": K, "m": M, "q": Q,
            "anillo_correcto": "Z/p^(K+1) = Z/8 (R6Z, e=3)",
            "anillo_r26_erroneo": "Z/4 (e=2)",
            "depende_de": [
                "R18 convencion anillo Z/p^(K+1) level p^K",
                "R16 R6Z=ZMod(2,3)",
                "R22-R25 corregidas",
            ],
        },
        "modelos": {},
    }

    for e in (E_OK, E_BAD):
        cl = build_classes(forms, e)
        cid = cl["class_id"]
        blocks, block_of = build_model(forms, n, cid, proj, actions)
        sat_blocks = {block_of[i] for i in sat}
        sat_is_block_union = all(
            all(i in sat for i in blk) or all(i not in sat for i in blk)
            for blk in blocks
        )
        model_rec = {
            "e": e,
            "anillo": "Z/%d" % (P ** e),
            "n_classes": cl["n_classes"],
            "class_sizes": cl["class_sizes"],
            "n_blocks": len(blocks),
            "block_sizes": dict(sorted(Counter(len(b) for b in blocks).items())),
            "n_bloques_saturado": len(sat_blocks),
            "saturado_union_de_bloques": sat_is_block_union,
            "sig_sha256": cl["sig_sha256"],
            "subgrupos": [],
        }
        for label, G in subs:
            comps, orbit_of = B.orbit_partition(G, actions, n)
            eq = B.equivariance_test(G, actions, blocks, block_of, n)
            subsets = {}
            audits = {}
            for sname, idxs in subset_idx.items():
                st = B.incidence_stats(set(idxs), block_of, orbit_of)
                st.pop("_components")
                assert st["beta_eq_poly"]
                subsets[sname] = st
                audits[sname] = audit_one(
                    forms, n, blocks, block_of, actions, G, idxs, orbit_of,
                    comps,
                )
                audits[sname]["sat_orbits_homogeneous"] = all(
                    (all(i in sat for i in comp) or all(i not in sat for i in comp))
                    for comp in comps
                )
            model_rec["subgrupos"].append({
                "label": label,
                "G": [list(g) for g in G],
                "orden": len(G),
                "equivariancia_R16": eq,
                "orbit_sizes_129": {
                    str(k): v for k, v in sorted(
                        Counter(len(c) for c in comps).items())
                },
                "subsets": subsets,
                "auditoria": audits,
            })
            assert eq["fraccion_bloques_preservados"] == "1/1"
        out["modelos"][str(e)] = model_rec

    # diagnosticos y comparacion
    ok3 = out["modelos"][str(E_OK)]
    bad2 = out["modelos"][str(E_BAD)]
    pass3 = sorted(
        r["label"] for r in ok3["subgrupos"]
        if r["subsets"]["universo_129"]["all_rectangular"]
        and r["subsets"]["universo_129"]["all_weight_const"]
    )
    pass2 = sorted(
        r["label"] for r in bad2["subgrupos"]
        if r["subsets"]["universo_129"]["all_rectangular"]
        and r["subsets"]["universo_129"]["all_weight_const"]
    )
    assert ok3["n_classes"] == 36 and ok3["n_blocks"] == 70
    assert ok3["n_bloques_saturado"] == 16
    assert ok3["block_sizes"] == {1: 53, 3: 10, 4: 1, 6: 4, 9: 2}
    assert set(pass3) == {"1", "C2_line<1,3>", "C2_line<3,1>",
                          "C2_line<3,3>", "C2^2"}
    assert bad2["n_classes"] == 6 and bad2["n_blocks"] == 6
    assert pass2 == ["1"]
    assert all(
        r["auditoria"]["universo_129"]["L2_orbit_eq_stab_index"]
        and r["auditoria"]["universo_129"]["L3_w_times_kb_eq_orbit"]
        for r in ok3["subgrupos"] + bad2["subgrupos"]
    )
    # en e=2 los bloques son fijos punto a punto (k_b=1) y aparece w=index;
    # en e=3 hay bloques permutados (k_b>1) y la ley refinada es w=index/k_b.
    e2_fixed = all(
        r["auditoria"]["universo_129"]["blocks_fixed_pointwise"]
        for r in bad2["subgrupos"]
    )
    e3_some_permuted = any(
        not r["auditoria"]["universo_129"]["blocks_fixed_pointwise"]
        for r in ok3["subgrupos"]
    )
    assert e2_fixed and e3_some_permuted
    mixed_e3 = all(
        r["subsets"][sn]["all_weight_const"]
        for r in ok3["subgrupos"]
        for sn in ("universo_129", "saturado_28")
    )
    mixed_e2 = sorted({
        tuple(m["weights"]) for r in bad2["subgrupos"]
        for sn in ("universo_129", "saturado_28")
        for m in r["auditoria"][sn]["mixed_components"]
    })
    assert mixed_e3
    assert [list(x) for x in mixed_e2] == [[1, 2], [1, 2, 4], [1, 4]]

    out["veredicto"] = {
        "H_R26_BORDE_P2_EN_E3": "SOSTENIDA (5/5 pasan rect∧wc)",
        "correccion": (
            "La falsacion R26 fue un artefacto de invocar closure_sig con "
            "e=2 (anillo Z/4) en lugar de e=K+1=3 (anillo Z/8, R6Z)."
        ),
        "pasan_e3_129": pass3,
        "pasan_e3_28": sorted(
            r["label"] for r in ok3["subgrupos"]
            if r["subsets"]["saturado_28"]["all_rectangular"]
            and r["subsets"]["saturado_28"]["all_weight_const"]
        ),
        "pasan_e2_129": pass2,
        "pesos_mezclados_e2": [list(x) for x in mixed_e2],
        "pesos_mezclados_e3": [],
        "bloques_fijos_e2": e2_fixed,
        "bloques_permutados_e3": e3_some_permuted,
        "lema": (
            "Para H<=G: |orbit(x)| = |H:Stab_H(x)| y w(b,o) = "
            "|H:Stab_H(x)| / k_b, donde k_b = |H-orbit(b)|. "
            "Asi weight_const falla exactamente cuando una componente mezcla "
            "cocientes |H:Stab|/k_b distintos."
        ),
    }
    (HERE / "resultado_r26_corregida.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=1, sort_keys=True),
        encoding="utf-8",
    )
    lines = []
    lines.append("// R26 CORREGIDA: (2,2,3) level q=4, anillo Z/8 (e=3)")
    lines.append("// e=3 classes=%d blocks=%d sizes=%s sat_blocks=%d"
                 % (ok3["n_classes"], ok3["n_blocks"],
                    ok3["block_sizes"], ok3["n_bloques_saturado"]))
    lines.append("// e=2 classes=%d blocks=%d sizes=%s sat_blocks=%d"
                 % (bad2["n_classes"], bad2["n_blocks"],
                    bad2["block_sizes"], bad2["n_bloques_saturado"]))
    for e_model, name in ((ok3, "e=3 CORRECTO"), (bad2, "e=2 ARTEFACTO")):
        for r in e_model["subgrupos"]:
            a = r["subsets"]["universo_129"]
            s = r["subsets"]["saturado_28"]
            au = r["auditoria"]["universo_129"]
            lines.append(
                "// %-12s %-16s rect=%s wc=%s cbp=%s star=%s beta=%d | sat rect=%s wc=%s | k_b=%s w=%s"
                % (name, r["label"], a["all_rectangular"],
                   a["all_weight_const"], a["all_complete_bipartite"],
                   a["star_forest"], a["beta"],
                   s["all_rectangular"], s["all_weight_const"],
                   au["block_orbit_sizes"], sorted(au["edge_weights"]))
            )
    lines.append("// pasan e=3: %d/5; pasan e=2: %d/5" % (len(pass3), len(pass2)))
    lines.append("// VEREDICTO: %s" % out["veredicto"]["H_R26_BORDE_P2_EN_E3"])
    txt = "\n".join(lines) + "\n"
    (HERE / "salida_r26_corregida.txt").write_text(txt, encoding="utf-8")
    print(txt, end="")


if __name__ == "__main__":
    main()
