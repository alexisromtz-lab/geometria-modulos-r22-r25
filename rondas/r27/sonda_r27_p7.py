#!/usr/bin/env python3.12
import json
from array import array
from collections import Counter, defaultdict
from fractions import Fraction
import base_geometria as B

HERE = __import__("pathlib").Path(__file__).resolve().parent
P, K, M = 7, 2, 3
Q = P ** K
N_RING = P ** (K + 1)
SUBSETS = ("universo", "saturado")


def load_forms():
    forms = []
    with open(HERE / "p7_forms.txt") as f:
        for line in f:
            p = line.split()
            if not p:
                continue
            v = [int(x) for x in p[1:10]]
            forms.append([v[0:3], v[3:6], v[6:9]])
    return forms


def load_blocks():
    with open(HERE / "p7_blocks.txt") as f:
        nb = int(f.readline())
        sizes = [int(x) for x in f.readline().split()]
        block_of = [int(f.readline()) for _ in range(len(sizes) and 0)]
    # re-read cleanly because number of forms is known from forms file
    return nb, sizes


def load_blocks_full(n_forms):
    with open(HERE / "p7_blocks.txt") as f:
        nb = int(f.readline())
        sizes = [int(x) for x in f.readline().split()]
        assert len(sizes) == nb
        block_of = [int(f.readline()) for _ in range(n_forms)]
    assert all(0 <= b < nb for b in block_of)
    blocks = [[] for _ in range(nb)]
    for i, b in enumerate(block_of):
        blocks[b].append(i)
    for x in blocks:
        x.sort()
    assert [len(x) for x in blocks] == sizes
    return block_of, blocks, sizes


def load_actions(n_forms):
    elems = []
    with open(HERE / "p7_probe_elems.txt") as f:
        for line in f:
            p = line.split()
            if p:
                elems.append(p[0])
    raw = open(HERE / "p7_actions.bin", "rb").read()
    ne, n = array("I", raw[:8])
    assert n == n_forms and ne == len(elems), (ne, n, len(elems), n_forms)
    vals = array("I")
    vals.frombytes(raw[8:])
    assert len(vals) == ne * n
    actions = {}
    for ei, eid in enumerate(elems):
        a1, a2 = map(int, eid.split("_"))
        actions[(a1, a2)] = vals[ei * n:(ei + 1) * n]
    return actions


def subgroup_elems(kind):
    if kind == "1":
        return [(0, 0)]
    if kind == "C2^2":
        return [(3 * x, 3 * y) for x in range(2) for y in range(2)]
    if kind == "C3^2":
        return [(2 * x, 2 * y) for x in range(3) for y in range(3)]
    if kind == "C6^2":
        return [(a, b) for a in range(6) for b in range(6)]
    if kind == "C2_line":
        return [(0, 0), (3, 0)]
    if kind == "C3_line":
        return [(0, 0), (2, 0), (4, 0)]
    if kind == "C6_line":
        return [(k, 0) for k in range(6)]
    raise ValueError(kind)


def audit_weights(G, actions, block_of, orbit_of, orbits, subset):
    """Verify w(block,orbit)=|H:Stab(x)| / k_b and orbit size = index."""
    edges = Counter((block_of[i], orbit_of[i]) for i in subset)
    ok_l2 = True
    ok_l3 = True
    rows = []
    # group forms by orbit under subset members (orbit is homogeneous for all cases)
    for (bi, oi), w in edges.items():
        forms_in_edge = [i for i in subset if block_of[i] == bi and orbit_of[i] == oi]
        x = forms_in_edge[0]
        # orbit may include forms outside subset if non-homogeneous; restrict
        O = [i for i in orbits[oi] if i in subset]
        y = O[0]
        stab = sum(1 for g in G if actions[g][y] == y)
        idx = len(G) // stab
        blocks_orb = {block_of[actions[g][y]] for g in G}
        kb = len(blocks_orb)
        orbit_size = len(O)
        if orbit_size != idx:
            ok_l2 = False
        if w * kb != orbit_size:
            ok_l3 = False
        # all forms in intersection have same stab size
        for z in forms_in_edge:
            sz = sum(1 for g in G if actions[g][z] == z)
            if sz != stab:
                ok_l2 = False
        rows.append({
            "block": bi, "orbit": oi, "weight": w,
            "orbit_size": orbit_size, "stab": stab,
            "index": idx, "k_b": kb,
        })
    return {
        "ok_L2_orbit_size_eq_index": ok_l2,
        "ok_L3_weight_eq_index_over_kb": ok_l3,
        "n_edges": len(rows),
        "ejemplos": rows[:5],
    }


def summarize(stats, subset_name):
    comps = stats["component_types"]
    cbp = stats["all_complete_bipartite"]
    wc = stats["all_weight_const"]
    star = stats["star_forest"]
    rect = bool(cbp and wc)
    return {
        "subset": subset_name,
        "all_complete_bipartite": cbp,
        "all_weight_const": wc,
        "all_rectangular": rect,
        "all_star_forest": star,
        "beta": stats["beta"],
        "component_types": comps,
        "edge_weights_hist": stats["edge_weights"],
        "hist_component_weights": stats["hist_component_weights"],
        "n_blocks": stats["n_blocks"],
        "n_orbits": stats["n_orbits"],
        "V": stats["V"], "E": stats["E"], "C": stats["C"],
    }


def main():
    n_forms = 9009
    forms = load_forms()
    assert len(forms) == n_forms
    block_of, blocks, block_sizes = load_blocks_full(n_forms)
    actions = load_actions(n_forms)

    dvis = [B.valuaciones_minores(H, P, K, M) for H in forms]
    idx_univ = set(range(n_forms))
    idx_sat = {i for i, v in enumerate(dvis) if v[0] == (0, 0, 2)}
    assert len(idx_sat) == 2793, len(idx_sat)

    all_elems = {(a, b) for a in range(6) for b in range(6)}
    lab = [
        ("1", "caracteristica"),
        ("C2^2", "caracteristica"),
        ("C3^2", "caracteristica"),
        ("C6^2", "caracteristica"),
        ("C2_line", "linea"),
        ("C3_line", "linea"),
        ("C6_line", "linea"),
    ]
    out = {
        "meta": {
            "P": P, "K": K, "m": M, "q": Q, "anillo": N_RING,
            "e_closure_sig": 3, "n_forms": n_forms,
            "n_representantes_colperm": 1623,
            "n_classes_r16": 69, "n_bloques": len(blocks),
            "tam_bloques_hist": {str(k): v for k, v in sorted(Counter(block_sizes).items())},
            "tamano_universo": len(idx_univ), "tamano_saturado": len(idx_sat),
            "dvis_hist": {str(k): v for k, v in Counter(dvis).items()},
            "preregistro": "PRERREGISTRO_R27.md",
        },
        "subgrupos": {},
    }
    for name, typ in lab:
        G = subgroup_elems(name)
        # verify all elements exist
        assert all(g in actions for g in G), (name, [g for g in G if g not in actions])
        acts = {g: actions[g] for g in G}
        orbits, orbit_of = B.orbit_partition(G, acts, n_forms)
        eq = B.equivariance_test(G, acts, blocks, block_of, n_forms)
        rec = {"tipo": typ, "orden": len(G), "elementos": [list(g) for g in G],
               "equivariancia_R16": eq, "subsets": {}}
        for sname, idx in (("universo", idx_univ), ("saturado", idx_sat)):
            stats = B.incidence_stats(idx, block_of, orbit_of)
            stats.pop("_components", None)
            summ = summarize(stats, sname)
            if sname == "saturado":
                summ["auditoria_pesos"] = audit_weights(G, acts, block_of, orbit_of, orbits, idx)
            rec["subsets"][sname] = summ
        out["subgrupos"][name] = rec

    def pass_set(key):
        return [name for name, _ in lab
                if out["subgrupos"][name]["subsets"]["universo"][key]
                and out["subgrupos"][name]["subsets"]["saturado"][key]]

    out["veredicto_probe"] = {
        "rect_ambos": pass_set("all_rectangular"),
        "wc_ambos": pass_set("all_weight_const"),
        "cbp_ambos": pass_set("all_complete_bipartite"),
        "equivariancia_1_1": {
            name: out["subgrupos"][name]["equivariancia_R16"]["fraccion_bloques_preservados"]
            for name, _ in lab
        },
        "auditoria_L2_L3": {
            name: (out["subgrupos"][name]["subsets"]["saturado"]["auditoria_pesos"]
                   ["ok_L2_orbit_size_eq_index"]
                   and out["subgrupos"][name]["subsets"]["saturado"]["auditoria_pesos"]
                   ["ok_L3_weight_eq_index_over_kb"])
            for name, _ in lab
        },
    }
    (HERE / "resultado_r27_probe.json").write_text(json.dumps(out, indent=2, ensure_ascii=False))

    lines = []
    lines.append("SONDA R27 (7,2,3): 4 caracteristicas + 3 lineas representativas de C6^2")
    lines.append(f"Formas HNF: {n_forms}; clases R16: 72; bloques R16: {len(blocks)}; "
                 f"universo: 9009; saturado D_vis=(0,0,2): {len(idx_sat)}")
    lines.append("Predicciones preregistradas: cbp=True y wc=True exactamente en las 4 "
                 "caracteristicas; las 3 lineas fallan wc (4/7 pasan rect).")
    lines.append("")
    for name, typ in lab:
        r = out["subgrupos"][name]
        u = r["subsets"]["universo"]
        s = r["subsets"]["saturado"]
        lines.append(f"[{name}] ({typ}, |H|={r['orden']}) equiv R16={r['equivariancia_R16']['fraccion_bloques_preservados']}")
        for sn, x in (("universo", u), ("saturado", s)):
            lines.append(f"  {sn}: rect={x['all_rectangular']} (cbp={x['all_complete_bipartite']}, "
                         f"wc={x['all_weight_const']}), star={x['all_star_forest']}, "
                         f"beta={x['beta']}, pesos={x['edge_weights_hist']}")
            lines.append(f"    V={x['V']} E={x['E']} C={x['C']} B={x['n_blocks']} O={x['n_orbits']}")
            lines.append(f"    comp={x['component_types']}")
        au = s.get("auditoria_pesos")
        if au:
            lines.append(f"  auditoria L2={au['ok_L2_orbit_size_eq_index']} "
                         f"L3={au['ok_L3_weight_eq_index_over_kb']} edges={au['n_edges']}")
        lines.append("")
    lines.append("VEREDICTO PROBE:")
    lines.append(f"  rect ambos subsets: {out['veredicto_probe']['rect_ambos']}")
    lines.append(f"  wc ambos subsets: {out['veredicto_probe']['wc_ambos']}")
    lines.append(f"  cbp ambos subsets: {out['veredicto_probe']['cbp_ambos']}")
    lines.append(f"  equivariancia: {out['veredicto_probe']['equivariancia_1_1']}")
    lines.append(f"  auditoria L2&L3: {out['veredicto_probe']['auditoria_L2_L3']}")
    (HERE / "salida_r27_probe.txt").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
