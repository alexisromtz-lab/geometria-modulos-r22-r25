#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ronda 24: frontera mansa en (p,K,m)=(5,2,3) y clases R16.

Sobre R5/Z125 (2607 HNF, 72 clases R16, 2186 bloques, 775 saturadas
D_vis=(0,0,2)):

1. Reproduce clases R16 de p=5 a partir de `clases_r16_2607.json`
   (firma exacta `(n_modules, iso_sig_fixed)`; en p=3 la misma firma
   reproduce las 64 clases exactas de R16).
2. Construye el grupo proyectivo P(U_25^3) = U_25^2 de orden 400
   (U_25 = C4 x C5; la diagonal Delta(U_25) actua trivialmente).
3. Calcula bloques R16 por firma de clase sobre los 400 representantes
   proyectivos (equivalente a las 20^3=8000 triplas por la diagonal
   trivial) y el grafo bloque x orbita (B,O,V,E,C,beta,rect,wc,star).
4. Censo de los 15 subgrupos de la parte mansa P(C4^3) = C4^2:
   {1}, lineas C2 (3), lineas C4 (6), C2^2 (1), C4xC2 (3), C4^2 (1).
5. Testigos con parte Bockstein C5^2 no trivial: P(C5^3), y productos
   S x P(C5^3) para S en {C2_line, C2^2, C4_line, C4xC2}, mas el grupo
   completo P(U_25^3). Contrasta independencia de rect+wc respecto de S_5.
6. Verifica que el conjunto que pasa rect+wc coincide con los subgrupos
   caracteristicos de C4^2 ({1}, 2G=C2^2 y G=C4^2), y que rect+wc es
   invariante bajo la parte Bockstein (aunque beta no lo es).

Python puro; int/Fraction; cero floats en invariantes algebraicos.
"""

import itertools
import json
import os
import time
from collections import Counter, defaultdict, deque
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_JSON = os.path.join(HERE, "resultado_h_ronda24.json")
CLASES_JSON = os.path.join(HERE, "clases_r16_2607.json")

P, K, M, Q = 5, 2, 3, 25


def egcd(a, b):
    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r != 0:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
        old_t, t = t, old_t - q * t
    if old_r < 0:
        old_r, old_s, old_t = -old_r, -old_s, -old_t
    return old_r, old_s, old_t


def row_hnf(rows, d):
    A = [[int(x) for x in r] for r in rows if any(x != 0 for x in r)]
    m = len(A)
    r = 0
    for j in range(d):
        if r >= m:
            break
        i = r
        while i < m and A[i][j] == 0:
            i += 1
        if i == m:
            continue
        A[r], A[i] = A[i], A[r]
        for i in range(r + 1, m):
            if A[i][j] == 0:
                continue
            a, b = A[r][j], A[i][j]
            g, s, t = egcd(a, b)
            oldr, oldi = A[r], A[i]
            newr = [s * oldr[k] + t * oldi[k] for k in range(d)]
            c1 = (-b) // g
            c2 = a // g
            newi = [c1 * oldr[k] + c2 * oldi[k] for k in range(d)]
            A[r], A[i] = newr, newi
        if A[r][j] < 0:
            A[r] = [-x for x in A[r]]
        pv = A[r][j]
        for i in range(r):
            if A[i][j] != 0:
                q = A[i][j] // pv
                if q != 0:
                    A[i] = [A[i][k] - q * A[r][k] for k in range(d)]
        r += 1
    out = [row for row in A if any(x != 0 for x in row)]
    if len(out) != d:
        raise ValueError("row_hnf: rango insuficiente %d != %d" % (len(out), d))
    return tuple(tuple(row) for row in out)


def canonical_hnf(H, q):
    d = len(H)
    rows = [[int(x) % q for x in r] for r in H]
    I = [[q if i == j else 0 for j in range(d)] for i in range(d)]
    return row_hnf(rows + I, d)


def enumerate_forms(p, K, m):
    q = p ** K
    divs = [p ** i for i in range(K + 1)]
    out = []
    for diag in itertools.product(divs, repeat=m):
        ranges = [range(diag[j]) for j in range(m) for i in range(j)]
        for vals in itertools.product(*ranges):
            H = [[0] * m for _ in range(m)]
            it = iter(vals)
            for j in range(m):
                H[j][j] = diag[j]
                for i in range(j):
                    H[i][j] = next(it)
            Ht = tuple(tuple(r) for r in H)
            if canonical_hnf(Ht, q) == Ht:
                out.append(Ht)
    out.sort()
    return out


def det_int(A):
    n = len(A)
    if n == 0:
        return 1
    if n == 1:
        return int(A[0][0])
    A = [[int(x) for x in row] for row in A]
    sign = 1
    prev = 1
    for k in range(n - 1):
        if A[k][k] == 0:
            piv = None
            for i in range(k + 1, n):
                if A[i][k] != 0:
                    piv = i
                    break
            if piv is None:
                return 0
            A[k], A[piv] = A[piv], A[k]
            sign = -sign
        pv = A[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] * pv - A[i][k] * A[k][j]) // prev
        prev = pv
    return sign * A[n - 1][n - 1]


def vp_exact(x, p):
    x = abs(int(x))
    if x == 0:
        return None
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


def valuaciones_minores(H, p, K, m):
    A = [[int(x) for x in r] for r in H]
    exact_D = [0]
    for k in range(1, m + 1):
        best = None
        for rs in itertools.combinations(range(m), k):
            for cs in itertools.combinations(range(m), k):
                minor = [[A[r][c] for c in cs] for r in rs]
                v = vp_exact(det_int(minor), p)
                if v is not None and (best is None or v < best):
                    best = v
        if best is None:
            best = 0
        exact_D.append(best)
    exps = tuple(exact_D[k] - exact_D[k - 1] for k in range(1, m + 1))
    dvis = tuple(min(x, K) for x in exact_D[1:])
    return dvis, exps


def scaled_hnf(H, q, vec, m):
    Mu = [[(H[r][c] * vec[c]) % q for c in range(m)] for r in range(m)]
    return canonical_hnf(Mu, q)


def mul_triple(a, b):
    return tuple((a[i] * b[i]) % Q for i in range(3))


def proj_norm(g):
    inv = pow(g[0] % Q, -1, Q)
    return (1, (g[1] * inv) % Q, (g[2] * inv) % Q)


def orbit_partition(G, actions, n_forms):
    orbit_of = [-1] * n_forms
    comps = []
    for start in range(n_forms):
        if orbit_of[start] != -1:
            continue
        oi = len(comps)
        comp = {start}
        orbit_of[start] = oi
        stack = [start]
        while stack:
            x = stack.pop()
            for g in G:
                y = actions[g][x]
                if orbit_of[y] == -1:
                    orbit_of[y] = oi
                    comp.add(y)
                    stack.append(y)
        comps.append(comp)
    order = sorted(range(len(comps)),
                   key=lambda i: (len(comps[i]), min(comps[i])))
    remap = {old: new for new, old in enumerate(order)}
    comps_sorted = [comps[i] for i in order]
    orbit_of = [remap[o] for o in orbit_of]
    return comps_sorted, orbit_of


def incidence_stats(subset, block_of, orbit_of):
    edges = Counter((block_of[i], orbit_of[i]) for i in subset)
    blocks_sub = sorted({block_of[i] for i in subset})
    orbits_sub = sorted({orbit_of[i] for i in subset})
    adjB = defaultdict(set)
    adjO = defaultdict(set)
    for (bi, oi) in edges:
        adjB[bi].add(oi)
        adjO[oi].add(bi)
    seenB = set()
    components = []
    for b0 in blocks_sub:
        if b0 in seenB:
            continue
        dq = deque([("B", b0)])
        cb = {b0}
        co = set()
        seenB.add(b0)
        while dq:
            typ, idx = dq.popleft()
            if typ == "B":
                for oi in adjB[idx]:
                    if oi not in co:
                        co.add(oi)
                        dq.append(("O", oi))
            else:
                for bi in adjO[idx]:
                    if bi not in cb:
                        cb.add(bi)
                        seenB.add(bi)
                        dq.append(("B", bi))
        ws = [edges[(bi, oi)] for bi in cb for oi in adjB[bi]
              if oi in co]
        b, o = len(cb), len(co)
        e_comp = len(ws)
        complete = (e_comp == b * o)
        weight_const = (min(ws) == max(ws)) if ws else False
        beta_comp = e_comp - (b + o) + 1
        forms_comp = sorted(
            i for i in subset
            if block_of[i] in cb and orbit_of[i] in co)
        components.append({
            "b": b, "o": o, "edges": e_comp, "weight_sum": sum(ws),
            "weight_min": min(ws) if ws else None,
            "weight_max": max(ws) if ws else None,
            "weight_const": weight_const,
            "complete_bipartite": complete,
            "star": min(b, o) == 1,
            "beta": beta_comp,
            "blocks": sorted(cb),
            "orbits": sorted(co),
            "forms": forms_comp,
        })
    V = len(blocks_sub) + len(orbits_sub)
    E = len(edges)
    C = len(components)
    beta = E - V + C
    poly = sum((c["b"] - 1) * (c["o"] - 1) for c in components)
    types = Counter((c["b"], c["o"],
                     c["weight_min"] if c["weight_const"] else "mixed")
                    for c in components)
    nonstar = [c for c in components if not c["star"]]
    all_rectangular = all(c["complete_bipartite"] and c["weight_const"]
                          for c in components)
    star_forest = all(c["star"] for c in components)
    hist_b_o = Counter((c["b"], c["o"]) for c in components)
    hist_w = Counter(c["weight_min"] for c in components
                     if c["weight_const"])
    out = {
        "n_blocks": len(blocks_sub),
        "n_orbits": len(orbits_sub),
        "V": V, "E": E, "C": C,
        "beta": beta,
        "beta_poly": poly,
        "beta_eq_poly": beta == poly,
        "all_rectangular": all_rectangular,
        "all_weight_const": all(c["weight_const"] for c in components),
        "all_complete_bipartite": all(c["complete_bipartite"]
                                      for c in components),
        "star_forest": star_forest,
        "n_nonstar_components": len(nonstar),
        "component_types": {
            "K_%d_%d_w_%s" % (b, o, w): cnt
            for (b, o, w), cnt in sorted(types.items(),
                                         key=lambda x: str(x[0]))
        },
        "hist_b_o": {"%d,%d" % k: v
                     for k, v in sorted(hist_b_o.items())},
        "hist_component_weights": {str(k): v
                                   for k, v in sorted(hist_w.items())},
        "edge_weights": {str(k): v for k, v in
                         sorted(Counter(edges.values()).items())},
        "sum_weights": sum(edges.values()),
        "_components": components,
    }
    return out


def equivariance_test(G, actions, blocks, block_of, n_forms):
    total_pairs = 0
    preserved_pairs = 0
    img_size_hist = Counter()
    max_img = 1
    ruptured_examples = []
    for g in G:
        act = actions[g]
        for bi, blk in enumerate(blocks):
            imgs = {block_of[act[i]] for i in blk}
            total_pairs += 1
            img_size_hist[len(imgs)] += 1
            if len(imgs) == 1:
                preserved_pairs += 1
            else:
                max_img = max(max_img, len(imgs))
                if len(ruptured_examples) < 5:
                    ruptured_examples.append({
                        "g": list(g), "block": bi,
                        "block_size": len(blk),
                        "image_blocks": sorted(imgs),
                    })
    total_pairs_forms = 0
    preserved_pairs_forms = 0
    for g in G:
        act = actions[g]
        for blk in blocks:
            for i, x in enumerate(blk):
                bx = block_of[act[x]]
                for y in blk[i + 1:]:
                    total_pairs_forms += 1
                    if block_of[act[y]] == bx:
                        preserved_pairs_forms += 1
    frac = Fraction(preserved_pairs, total_pairs)
    return {
        "elementos_grupo": len(G),
        "bloques_total": len(blocks),
        "pares_bloque_g_total": total_pairs,
        "pares_bloque_g_preservados": preserved_pairs,
        "fraccion_bloques_preservados": "%d/%d" % (frac.numerator,
                                                   frac.denominator),
        "tasa_ruptura": "%d/%d" % ((total_pairs - preserved_pairs),
                                   total_pairs),
        "max_bloques_imagen": max_img,
        "hist_tamano_imagen": {str(k): v for k, v in
                               sorted(img_size_hist.items())},
        "pares_dentro_bloque_total": total_pairs_forms,
        "pares_dentro_bloque_preservados": preserved_pairs_forms,
        "rupturas_ejemplos": ruptured_examples,
    }


# --- subgrupos de C4^2 en coordenadas Z/4 x Z/4 -------------------------

def add4(x, y):
    return ((x[0] + y[0]) % 4, (x[1] + y[1]) % 4)


def mul4(k, x):
    return ((k * x[0]) % 4, (k * x[1]) % 4)


def closure4(gens):
    idg = (0, 0)
    seen = {idg}
    stack = [idg]
    for g in gens:
        stack.append(g)
        seen.add(g)
    while stack:
        x = stack.pop()
        for g in gens:
            y = add4(x, g)
            if y not in seen:
                seen.add(y)
                stack.append(y)
    return frozenset(seen)


def all_subgroups_c4sq():
    allpts = [(a, b) for a in range(4) for b in range(4)]
    subs = {frozenset([(0, 0)])}
    frontier = [frozenset([(0, 0)])]
    while frontier:
        S = frontier.pop()
        for g in allpts:
            if g in S:
                continue
            T = closure4(set(S) | {g})
            if T not in subs:
                subs.add(T)
                frontier.append(T)
    return sorted(subs, key=lambda S: (len(S), sorted(S)))


def subgroup_type_c4sq(S):
    n = len(S)
    if n == 1:
        return "1"
    if n == 2:
        return "C2_line"
    if n == 4:
        if all(mul4(2, x) == (0, 0) for x in S):
            return "C2^2"
        return "C4_line"
    if n == 8:
        return "C4xC2"
    if n == 16:
        return "C4^2"
    return "ord%d" % n


def subgroup_label_c4sq(S):
    typ = subgroup_type_c4sq(S)
    if typ in ("1", "C2^2", "C4^2"):
        return typ
    if typ == "C2_line":
        g = sorted(x for x in S if x != (0, 0))[0]
        return "C2_line<%d,%d>" % g
    if typ == "C4_line":
        order4 = [x for x in S if x != (0, 0) and mul4(2, x) != (0, 0)]
        # elegir representante lexicografico del generador modulo signo
        cands = []
        for g in order4:
            ng = mul4(3, g)
            cands.append(min(g, ng))
        g = sorted(set(cands))[0]
        return "C4_line<%d,%d>" % g
    if typ == "C4xC2":
        pts = sorted(S)
        cands = []
        for a, b in itertools.combinations(pts, 2):
            if closure4([a, b]) == S:
                cands.append(tuple(sorted((a, b))))
        ((a, b), (c, d)) = sorted(cands)[0]
        return "C4xC2<%d,%d;%d,%d>" % (a, b, c, d)
    return typ


def all_characteristic_subgroups_c4sq():
    """Subgrupos fijados por todas las matrices GL2(Z/4)."""
    mats = []
    for a, b, c, d in itertools.product(range(4), repeat=4):
        if (a * d - b * c) % 2 == 1:
            mats.append(((a, b), (c, d)))
    subs = all_subgroups_c4sq()
    char = []
    for S in subs:
        ok = True
        for (a, b), (c, d) in mats:
            img = frozenset(((a * x + b * y) % 4,
                             (c * x + d * y) % 4) for x, y in S)
            if img != S:
                ok = False
                break
        if ok:
            char.append(S)
    return char, len(mats)


def main():
    t0 = time.time()
    forms = enumerate_forms(P, K, M)
    n_forms = len(forms)
    assert n_forms == 2607, n_forms
    form_index = {H: i for i, H in enumerate(forms)}

    # ------------------------------------------------------------------
    # 1. Clases R16 de p=5
    # ------------------------------------------------------------------
    with open(CLASES_JSON) as f:
        cj = json.load(f)
    labels = [c["label"] for c in cj["classes"]]
    label_to_id = {lab: i for i, lab in enumerate(labels)}
    class_of = {}
    for c in cj["classes"]:
        for H in c["members"]:
            Ht = tuple(tuple(int(x) for x in row) for row in H)
            class_of[Ht] = c["label"]
    assert len(labels) == 72, len(labels)
    assert set(class_of) == set(forms)
    assert all(len(c["members"]) == c["size"] for c in cj["classes"])
    class_id = [label_to_id[class_of[H]] for H in forms]
    class_sizes = Counter(len(c["members"]) for c in cj["classes"])

    # Estrato saturado D_vis = (0,0,2)
    dvis_of = {}
    sat = set()
    for i, H in enumerate(forms):
        dv, _ = valuaciones_minores(H, P, K, M)
        dvis_of[i] = dv
        if dv == (0, 0, 2):
            sat.add(i)
    assert len(sat) == 775, len(sat)

    # ------------------------------------------------------------------
    # 2. Grupo proyectivo P(U_25^3) y acciones
    # ------------------------------------------------------------------
    import math
    U = [x for x in range(1, Q) if math.gcd(x, Q) == 1]
    assert len(U) == 20
    tame_exp = [pow(7, k, Q) for k in range(4)]   # 7^0..7^3 = 1,7,24,18
    bock_exp = [pow(6, k, Q) for k in range(5)]   # 6^0..6^4 = 1,6,11,16,21
    assert len(set(tame_exp)) == 4 and len(set(bock_exp)) == 5
    decomp_table = {}
    for a, ta in enumerate(tame_exp):
        for b, bo in enumerate(bock_exp):
            u = (ta * bo) % Q
            assert u not in decomp_table
            decomp_table[u] = (a, b)
    assert len(decomp_table) == 20
    assert sorted(decomp_table) == U

    diag_trivial = True
    for H in forms:
        for d in U:
            if scaled_hnf(H, Q, [d, d, d], M) != H:
                diag_trivial = False
                break
        if not diag_trivial:
            break
    assert diag_trivial

    # La accion sobre HNF depende solo de la triple proyectiva.
    proj_reps = sorted({proj_norm(g)
                        for g in itertools.product(U, repeat=3)})
    assert len(proj_reps) == 400, len(proj_reps)
    actions = {}
    for g in proj_reps:
        actions[g] = [form_index[scaled_hnf(H, Q, list(g), M)]
                      for H in forms]
    kernel_proj = [g for g in proj_reps
                   if g != (1, 1, 1)
                   and all(actions[g][i] == i for i in range(n_forms))]
    assert not kernel_proj

    # ------------------------------------------------------------------
    # 3. Bloques R16 y grafo bloque x orbita
    # ------------------------------------------------------------------
    sig_groups = defaultdict(list)
    sig_of_form = {}
    for i in range(n_forms):
        sig = bytes(class_id[actions[g][i]] for g in proj_reps)
        sig_groups[sig].append(i)
        sig_of_form[i] = sig
    blocks = list(sig_groups.values())
    blocks.sort(key=lambda b: (len(b), min(b)))
    block_of = [0] * n_forms
    for bi, b in enumerate(blocks):
        for i in b:
            block_of[i] = bi
    assert len(blocks) == 2186, len(blocks)
    block_sizes = Counter(len(b) for b in blocks)
    assert dict(block_sizes) == {1: 2079, 3: 6, 4: 96, 6: 1, 24: 3, 48: 1}
    sat_blocks = sorted({block_of[i] for i in sat})
    assert len(sat_blocks) == 703, len(sat_blocks)

    subset_idx = {
        "universo_2607": list(range(n_forms)),
        "saturado_775": sorted(sat),
    }

    def analyze_group(S):
        G = sorted(S)
        comps, orbit_of = orbit_partition(G, actions, n_forms)
        eq = equivariance_test(G, actions, blocks, block_of, n_forms)
        assert eq["fraccion_bloques_preservados"] == "1/1"
        subsets_out = {}
        for sname, sidx in subset_idx.items():
            st = incidence_stats(set(sidx), block_of, orbit_of)
            st.pop("_components")
            assert st["beta_eq_poly"]
            subsets_out[sname] = st
        sat_orbit_homog = all(
            (all(i in sat for i in comp) or all(i not in sat for i in comp))
            for comp in comps)
        return {
            "orden_efectivo": len(G),
            "orbit_sizes_2607": {str(k): v for k, v in
                                 sorted(Counter(len(c) for c in comps).items())},
            "sat_orbits_homogeneous": sat_orbit_homog,
            "equivariancia_R16": eq,
            "subsets": subsets_out,
        }

    # ------------------------------------------------------------------
    # 4. Subgrupos puros de P(C4^3) = C4^2
    # ------------------------------------------------------------------
    subs4 = all_subgroups_c4sq()
    assert len(subs4) == 15, len(subs4)
    assert Counter(subgroup_type_c4sq(S) for S in subs4) == {
        "1": 1, "C2_line": 3, "C4_line": 6, "C2^2": 1,
        "C4xC2": 3, "C4^2": 1}

    def coords_to_triple(x):
        return (1, tame_exp[x[0]], tame_exp[x[1]])

    pure_groups = {}
    pure_records = []
    for S4 in subs4:
        S = set(coords_to_triple(x) for x in S4)
        assert S <= set(proj_reps)
        typ = subgroup_type_c4sq(S4)
        lab = subgroup_label_c4sq(S4)
        rec = analyze_group(S)
        rec.update({
            "tipo": typ,
            "label": lab,
            "coords_Z4^2": [list(x) for x in sorted(S4)],
            "tame_proj": [list(x) for x in sorted(S4)],
        })
        pure_groups[S4] = rec
        pure_records.append(rec)

    # ------------------------------------------------------------------
    # 5. Testigos con parte Bockstein C5^2 no trivial
    # ------------------------------------------------------------------
    B_set = set((1, b1, b2) for b1 in bock_exp for b2 in bock_exp)
    assert len(B_set) == 25 and B_set <= set(proj_reps)

    def product_set(S4, Bset=B_set):
        out = set()
        for x in S4:
            t = coords_to_triple(x)
            for b in Bset:
                out.add(tuple((t[i] * b[i]) % Q for i in range(3)))
        return out

    def tame_proj_coords(S):
        out = set()
        for g in S:
            a1, _ = decomp_table[g[1]]
            a2, _ = decomp_table[g[2]]
            out.add((a1, a2))
        return frozenset(out)

    def bock_proj_coords(S):
        out = set()
        for g in S:
            _, b1 = decomp_table[g[1]]
            _, b2 = decomp_table[g[2]]
            out.add((b1, b2))
        return frozenset(out)

    # subgrupos concretos usados como testigos
    S_c2 = closure4([(2, 0)])
    S_c2sq = closure4([(2, 0), (0, 2)])
    S_c4 = closure4([(1, 0)])
    S_c4c2 = closure4([(1, 0), (0, 2)])
    full_T = frozenset((a, b) for a in range(4) for b in range(4))

    testigo_defs = [
        ("B_puro=P(C5^3)", frozenset([(0, 0)]), "C5^2 puro (H4=1, H5=C5^2)"),
        ("C2_line_x_C5^2", S_c2, "L_C2(2,0) x C5^2"),
        ("C2^2_x_C5^2", S_c2sq, "C2^2 x C5^2"),
        ("C4_line_x_C5^2", S_c4, "L_C4(1,0) x C5^2"),
        ("C4xC2_x_C5^2", S_c4c2, "C4xC2 x C5^2"),
        ("P_U25_full", full_T, "P(C4^3) x P(C5^3) = P(U25^3)"),
    ]
    witness_records = []
    independence_checks = []
    for name, S4, desc in testigo_defs:
        S = product_set(S4)
        assert len(S) == len(S4) * 25, (name, len(S))
        if name == "P_U25_full":
            assert S == set(proj_reps)
        else:
            assert S <= set(proj_reps)
        rec = analyze_group(S)
        tp = tame_proj_coords(S)
        bp = bock_proj_coords(S)
        # comparar con el subgrupo puro de la misma proyeccion mansa
        assert tp in pure_groups, (name, tp)
        pref = pure_groups[tp]
        same_all = ((rec["subsets"]["universo_2607"]["all_rectangular"]
                     and rec["subsets"]["universo_2607"]["all_weight_const"])
                    == (pref["subsets"]["universo_2607"]["all_rectangular"]
                        and pref["subsets"]["universo_2607"]["all_weight_const"]))
        same_sat = ((rec["subsets"]["saturado_775"]["all_rectangular"]
                     and rec["subsets"]["saturado_775"]["all_weight_const"])
                    == (pref["subsets"]["saturado_775"]["all_rectangular"]
                        and pref["subsets"]["saturado_775"]["all_weight_const"]))
        assert same_all and same_sat, (name, tp)
        independence_checks.append({
            "testigo": name,
            "tame_proj_coords": [list(x) for x in sorted(tp)],
            "bockstein_proj_coords": [list(x) for x in sorted(bp)],
            "mismo_rect_wc_que_tame_puro_2607": same_all,
            "mismo_rect_wc_que_tame_puro_775": same_sat,
            "beta_2607_testigo": rec["subsets"]["universo_2607"]["beta"],
            "beta_2607_tame_puro": pref["subsets"]["universo_2607"]["beta"],
            "beta_cambia_con_bockstein": (rec["subsets"]["universo_2607"]["beta"]
                                          != pref["subsets"]["universo_2607"]["beta"]),
        })
        rec.update({
            "label": name,
            "descripcion": desc,
            "tame_proj_coords": [list(x) for x in sorted(tp)],
            "bockstein_proj_coords": [list(x) for x in sorted(bp)],
        })
        witness_records.append(rec)

    # ------------------------------------------------------------------
    # 6. Frontera: rect+wc vs subgrupos caracteristicos
    # ------------------------------------------------------------------
    char_subs, n_gl2 = all_characteristic_subgroups_c4sq()
    char_labels = sorted(subgroup_label_c4sq(S) for S in char_subs)
    pass_pure = sorted(
        rec["label"] for rec in pure_records
        if rec["subsets"]["universo_2607"]["all_rectangular"]
        and rec["subsets"]["universo_2607"]["all_weight_const"])
    fail_pure = sorted(
        rec["label"] for rec in pure_records if rec["label"] not in pass_pure)
    assert pass_pure == char_labels, (pass_pure, char_labels)
    assert len(pass_pure) == 3 and len(fail_pure) == 12
    # consistencia 2607 vs 775 en todos los grupos medidos
    all_groups = pure_records + witness_records
    rect_consistent = all(
        (rec["subsets"]["universo_2607"]["all_rectangular"]
         and rec["subsets"]["universo_2607"]["all_weight_const"])
        == (rec["subsets"]["saturado_775"]["all_rectangular"]
            and rec["subsets"]["saturado_775"]["all_weight_const"])
        for rec in all_groups)
    assert rect_consistent
    sat_beta_zero = all(
        rec["subsets"]["saturado_775"]["beta"] == 0 for rec in all_groups)
    assert sat_beta_zero
    all_indep = all(x["mismo_rect_wc_que_tame_puro_2607"]
                    and x["mismo_rect_wc_que_tame_puro_775"]
                    for x in independence_checks)
    assert all_indep
    beta_changed = [x for x in independence_checks
                    if x["beta_cambia_con_bockstein"]]

    result = {
        "meta": {
            "ronda": 24,
            "fecha": "2026-12-22",
            "tema": "frontera mansa p=5, clases R16 y bloques en (5,2,3)",
            "depende_de": ["ronda23", "ronda22", "ronda16"],
        },
        "universo_523": {
            "p": P, "K": K, "m": M, "q": Q,
            "n_forms": n_forms,
            "n_clases_r16": len(labels),
            "class_sizes": {str(k): v for k, v in
                            sorted(class_sizes.items())},
            "D_vis_hist": {"|".join(map(str, k)): v for k, v in
                           sorted(Counter(dvis_of.values()).items(),
                                  key=lambda kv: str(kv[0]))},
            "saturado_775": len(sat),
            "diag_Delta_U25_trivial": diag_trivial,
            "proj_U25_orden": len(proj_reps),
            "proj_kernel_no_trivial": len(kernel_proj) == 0,
            "n_bloques_R16": len(blocks),
            "block_sizes": {str(k): v for k, v in
                            sorted(block_sizes.items())},
            "n_bloques_saturado": len(sat_blocks),
        },
        "grupos_puros_C4_2": pure_records,
        "testigos_bockstein": witness_records,
        "resumen_frontera": {
            "grupo_manso": "P(C4^3) = C4^2",
            "subgrupos_puros_totales": len(subs4),
            "pasan_rect_y_wc": pass_pure,
            "fallan_rect_o_wc": fail_pure,
            "n_pasan": len(pass_pure),
            "n_fallan": len(fail_pure),
            "subgrupos_caracteristicos_C4_2": char_labels,
            "n_GL2_Z4": n_gl2,
            "pasan_igual_a_caracteristicos": pass_pure == char_labels,
            "regla_observada": ("En (5,2,3), sobre P(C4^3)=C4^2, rect+wc pasa "
                                "exactamente en {1, 2G=C2^2, G=C4^2} (los "
                                "subgrupos caracteristicos de C4^2) y falla en "
                                "las 12 restantes: 3 lineas C2, 6 lineas C4 y "
                                "3 subgrupos C4xC2."),
            "testigos_bockstein_independencia_rect_wc": independence_checks,
            "independencia_rect_wc_respecto_S5": all_indep,
            "falsador_independencia_encontrado": not all_indep,
            "beta_no_es_independiente": len(beta_changed) > 0,
            "beta_cambia_ejemplos": [
                {"testigo": x["testigo"],
                 "beta_testigo": x["beta_2607_testigo"],
                 "beta_tame_puro": x["beta_2607_tame_puro"]}
                for x in beta_changed
            ],
            "rect_y_wc_consistentes_2607_775": rect_consistent,
            "beta_saturado_775_siempre_cero": sat_beta_zero,
            "prediccion_H_FRONTERA_MANSA_P5": (
                "rect+wc depende solo de la proyeccion mansa H_{p-1} <= "
                "P(C4^3)=C4^2; en los testigos con H5 no trivial no se hallo "
                "falsador."),
            "refinamiento": ("El conjunto que pasa no es solo {1,C4^2}: "
                             "incluye tambien el subgrupo de 2-torsion "
                             "completo C2^2=2G, que es caracteristico en C4^2."),
        },
    }
    with open(OUT_JSON, "w") as f:
        json.dump(result, f, ensure_ascii=False, indent=1)

    # ------------------------------------------------------------------
    # salida legible
    # ------------------------------------------------------------------
    print("// forms=%d classes=%d sat=%d blocks=%d block_sizes=%s"
          % (n_forms, len(labels), len(sat), len(blocks),
             dict(sorted(block_sizes.items()))), flush=True)
    for rec in pure_records:
        a = rec["subsets"]["universo_2607"]
        s = rec["subsets"]["saturado_775"]
        print("// PURE %-22s ord=%-2d B=%d O=%d beta=%d rect=%s wc=%s star=%s | sat B=%d O=%d beta=%d rect=%s wc=%s"
              % (rec["label"], rec["orden_efectivo"],
                 a["n_blocks"], a["n_orbits"], a["beta"],
                 a["all_rectangular"], a["all_weight_const"], a["star_forest"],
                 s["n_blocks"], s["n_orbits"], s["beta"],
                 s["all_rectangular"], s["all_weight_const"]), flush=True)
    for rec in witness_records:
        a = rec["subsets"]["universo_2607"]
        s = rec["subsets"]["saturado_775"]
        print("// TEST %-22s ord=%-3d B=%d O=%d beta=%d rect=%s wc=%s star=%s | sat B=%d O=%d beta=%d rect=%s wc=%s"
              % (rec["label"], rec["orden_efectivo"],
                 a["n_blocks"], a["n_orbits"], a["beta"],
                 a["all_rectangular"], a["all_weight_const"], a["star_forest"],
                 s["n_blocks"], s["n_orbits"], s["beta"],
                 s["all_rectangular"], s["all_weight_const"]), flush=True)
    print("// pasan rect+wc:", pass_pure, flush=True)
    print("// caracteristicos:", char_labels, flush=True)
    print("// independencia rect+wc respecto S5:", all_indep, flush=True)
    print("// beta cambia con S5 en %d testigos" % len(beta_changed), flush=True)
    print("// escrito %s en %.1f s" % (OUT_JSON, time.time() - t0), flush=True)

    # verificaciones internas duras
    assert pass_pure == ["1", "C2^2", "C4^2"]
    assert all_indep and rect_consistent and sat_beta_zero


if __name__ == "__main__":
    main()
