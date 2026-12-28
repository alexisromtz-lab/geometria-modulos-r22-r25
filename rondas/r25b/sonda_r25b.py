#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ronda 25b: desglose por clase R16 del peso w(H4) en (p,K,m)=(5,2,3).

Sobre los datos sellados de R24 corregida (2607 formas HNF en Z/125,
72 clases R16, 2186 bloques R16, P(U_25^3) de orden 400):

1. Verifica el ajuste rango-1 sobre los 24 subgrupos que pasan rect+wc
   (H4 en {1, C2^2=2G, C4^2} x H5 en los 8 subgrupos de C5^2):
       beta(H4,H5) = beta_mansa(H4) + w(H4)*beta_unip(H5)
   y cuenta el residuo de la aditividad ingenua (w=1): 14/24 con delta!=0.
2. Descompone beta por clase R16 de forma canonica: beta_c = ciclos
   soportados en la clase c (subgrafo inducido por los bloques de c), mas
   una correccion de pegado entre clases:
       beta = sum_c beta_c + [(sum_c O_c - O) + (C - sum_c C_c)].
3. Contrasta la hipotesis del peso por clase: se mide el incremento de cada
   clase entre H5=1 y H5 no trivial, en H4=1 y en H4=C2^2.
4. Reporta tambien la atribucion por "chords" de un bosque generador
   (dependiente de la ordenacion) para separar lo canonico de lo de gauge.

Genera resultado_r25b.json y salida_r25b.txt. Python puro, enteros.
"""
from __future__ import annotations

import importlib.util
import itertools
import json
import math
import os
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT_JSON = HERE / "resultado_r25b.json"
OUT_TXT = HERE / "salida_r25b.txt"


def pick_dir(names):
    for n in names:
        for base in (HERE.parent, HERE.parent / "lanzamiento-corpus" / "publicacion"):
            p = (base / n).resolve()
            if p.is_dir():
                return p
    raise RuntimeError("no encontrado: %r" % (names,))


BASE = pick_dir(["nota_h_ronda24_frontera_mansa_p5", "r24"])
CENSO = BASE / "censo120_correcto.json"


def load_base():
    spec = importlib.util.spec_from_file_location("r24c", BASE / "sonda_h_ronda24.py")
    S = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(S)
    return S


S = load_base()
P, K, M, Q = 5, 2, 3, 25

forms = S.enumerate_forms(P, K, M)
assert len(forms) == 2607
form_index = {H: i for i, H in enumerate(forms)}

with open(BASE / "clases_r16_2607.json", encoding="utf-8") as f:
    cj = json.load(f)
labels = [c["label"] for c in cj["classes"]]
lid = {l: i for i, l in enumerate(labels)}
class_of = {}
for c in cj["classes"]:
    for H in c["members"]:
        class_of[tuple(tuple(int(x) for x in row) for row in H)] = c["label"]
class_id = [lid[class_of[H]] for H in forms]
assert len(labels) == 72

U = [x for x in range(1, 25) if math.gcd(x, 25) == 1]
tame_exp = [pow(7, k, 25) for k in range(4)]
bock_exp = [pow(6, k, 25) for k in range(5)]
proj_reps = sorted({S.proj_norm(g) for g in itertools.product(U, repeat=3)})
actions = {g: [form_index[S.scaled_hnf(H, Q, list(g), M)] for H in forms]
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
block_class = [class_id[b[0]] for b in blocks]
assert all(len({class_id[i] for i in b}) == 1 for b in blocks)

# ------------------------------------------------------------------
# Subgrupos de P(U_25^3) = C4^2 x C5^2
# ------------------------------------------------------------------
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


lines5 = set()
for a in range(5):
    for b in range(5):
        if (a, b) != (0, 0):
            lines5.add(close5([(a, b)]))
lines5 = sorted(lines5, key=lambda s: (len(s), sorted(s)))
assert len(lines5) == 6


def line_kind(S5):
    """Orbita de S3 en P1(F5): especial {0,1,inf} vs generica {2,3,4}."""
    for (a, b) in S5:
        if (a, b) != (0, 0):
            return "especial" if (a == 0 or b == 0 or a == b) else "generica"
    raise AssertionError


H5_items = [("trivial", frozenset([(0, 0)]))]
for k, S5 in enumerate(lines5):
    H5_items.append((line_kind(S5), S5))
H5_items.append(("C5^2", frozenset((a, b) for a in range(5) for b in range(5))))
assert sum(1 for k, _ in H5_items if k == "especial") == 3
assert sum(1 for k, _ in H5_items if k == "generica") == 3

S4_1 = frozenset([(0, 0)])
S4_c2sq = S.closure4([(2, 0), (0, 2)])
S4_c4sq = frozenset((a, b) for a in range(4) for b in range(4))
H4_items = [("1", S4_1), ("C2^2", S4_c2sq), ("C4^2", S4_c4sq)]


def group(S4, S5):
    return sorted({(1, (tame_exp[a1] * bock_exp[b1]) % 25,
                    (tame_exp[a2] * bock_exp[b2]) % 25)
                   for (a1, a2) in S4 for (b1, b2) in S5})


class DSU:
    def __init__(self):
        self.p = {}

    def f(self, x):
        self.p.setdefault(x, x)
        while self.p[x] != x:
            self.p[x] = self.p[self.p[x]]
            x = self.p[x]
        return x

    def u(self, a, b):
        ra, rb = self.f(a), self.f(b)
        if ra == rb:
            return False
        self.p[ra] = rb
        return True


def analyse(G):
    """Analisis completo canonico de un subgrupo G de P(U_25^3)."""
    comps, orbit_of = S.orbit_partition(G, actions, 2607)
    st = S.incidence_stats(set(range(2607)), block_of, orbit_of)
    beta = st["beta"]
    edges = Counter((block_of[i], orbit_of[i]) for i in range(2607))

    # --- descomposicion canonica por clase R16 ---------------------
    forms_by_c = defaultdict(list)
    for i in range(2607):
        forms_by_c[class_id[i]].append(i)
    per_class = {}
    sum_beta_c = 0
    sum_O_c = 0
    sum_C_c = 0
    for c, idx in forms_by_c.items():
        ec = {(block_of[i], orbit_of[i]) for i in idx}
        Bc = {b for b, o in ec}
        Oc = {o for b, o in ec}
        d = DSU()
        for b, o in ec:
            d.u(("B", b), ("O", o))
        Cc = len({d.f(x) for x in d.p})
        beta_c = len(ec) - len(Bc) - len(Oc) + Cc
        sum_beta_c += beta_c
        sum_O_c += len(Oc)
        sum_C_c += Cc
        if beta_c != 0:
            # formas y bloques de la clase, para leer el soporte
            per_class[labels[c]] = {
                "beta_c": beta_c,
                "bloques": len(Bc),
                "orbits": len(Oc),
                "componentes": Cc,
                "aristas": len(ec),
            }

    # --- formas de las componentes del subgrafo inducido de cada clase
    shapes = {}
    adj_all_B = defaultdict(set)
    adj_all_O = defaultdict(set)
    for (b, o) in edges:
        adj_all_B[b].add(o)
        adj_all_O[o].add(b)
    for c, idx in forms_by_c.items():
        if labels[c] not in per_class:
            continue
        blocks_c = [b for b in {block_of[i] for i in idx}]
        seenB = set()
        shp = Counter()
        for b0 in blocks_c:
            if b0 in seenB:
                continue
            cb = {b0}
            co = set()
            seenB.add(b0)
            stack = ["B", b0]
            stk = [("B", b0)]
            while stk:
                t, x = stk.pop()
                if t == "B":
                    for o in adj_all_B[x]:
                        if o not in co:
                            co.add(o)
                            stk.append(("O", o))
                else:
                    for bb in adj_all_O[x]:
                        if block_class[bb] == c and bb not in seenB:
                            seenB.add(bb)
                            cb.add(bb)
                            stk.append(("B", bb))
            e = sum(1 for b in cb for o in co if (b, o) in edges)
            ws = [edges[(b, o)] for b in cb for o in co if (b, o) in edges]
            bc_ = len(cb)
            oc_ = len(co)
            beta_comp = e - bc_ - oc_ + 1
            comp = (bc_, oc_, beta_comp, min(ws), max(ws))
            shp[comp] += 1
        shapes[labels[c]] = {
            "K_b_o_beta_w": {"K_%d_%d_beta%d_w%s" % (b, o, be,
                                                     (str(wmin) if wmin == wmax
                                                      else "%d-%d" % (wmin, wmax))): n
                             for (b, o, be, wmin, wmax), n in sorted(shp.items())}
        }

    # --- terminos de pegado ------------------------------------------
    gluing = beta - sum_beta_c
    shared_orbit_excess = sum_O_c - st["n_orbits"]
    comp_merge = st["C"] - sum_C_c
    assert gluing == shared_orbit_excess + comp_merge, (
        gluing, shared_orbit_excess, comp_merge)

    return {
        "beta": beta,
        "B": st["n_blocks"], "O": st["n_orbits"], "C": st["C"],
        "edge_weights": {str(k): v for k, v in sorted(Counter(edges.values()).items())},
        "sum_beta_c": sum_beta_c,
        "per_class": per_class,
        "shapes": shapes,
        "gluing": gluing,
        "shared_orbit_excess": shared_orbit_excess,
        "component_merge": comp_merge,
        "sum_O_c": sum_O_c,
        "sum_C_c": sum_C_c,
    }


def chord_attribution(S4, S5, order):
    """Atribucion no canonica: chords de un bosque generador por clase."""
    G = group(S4, S5)
    comps, orbit_of = S.orbit_partition(G, actions, 2607)
    ed = sorted({(block_of[i], orbit_of[i]) for i in range(2607)})
    if order == "orb":
        ed = sorted(ed, key=lambda e: (e[1], e[0]))
    elif order == "rev":
        ed = sorted(ed, reverse=True)
    d = DSU()
    ch = Counter()
    for b, o in ed:
        if not d.u(("B", b), ("O", o)):
            ch[labels[block_class[b]]] += 1
    return dict(sorted(ch.items()))


# ------------------------------------------------------------------
# 1. Los 24 subgrupos que pasan rect+wc: ajuste rango-1 y delta ingenuo
# ------------------------------------------------------------------
cells = {}
for h4_lab, S4 in H4_items:
    for h5_lab, S5 in H5_items:
        G = group(S4, S5)
        comps, orbit_of = S.orbit_partition(G, actions, 2607)
        st = S.incidence_stats(set(range(2607)), block_of, orbit_of)
        rec = {
            "H4": h4_lab, "H5": len(S5), "H5_orbita": h5_lab,
            "orden": len(G),
            "beta": st["beta"],
            "passed": bool(st["all_rectangular"] and st["all_weight_const"]),
        }
        cells.setdefault(h4_lab, {}).setdefault(h5_lab, []).append(rec)
        # analisis canonico solo para H4 en {1, C2^2} y C4^2 (24 celdas)
        an = analyse(G)
        rec["_an"] = an

# verificar coincidencia con el censo 120 sellado y simetria de lineas
with open(CENSO, encoding="utf-8") as f:
    censo = json.load(f)
censo_ok = True
for h4_lab, S4 in H4_items:
    for h5_lab, S5 in H5_items:
        recs = cells[h4_lab][h5_lab]
        if len({r["beta"] for r in recs}) != 1 or len({r["passed"] for r in recs}) != 1:
            censo_ok = False
for h4_lab, S4 in H4_items:
    for ord5, h5_labs in ((1, ["trivial"]), (5, ["especial", "generica"]),
                          (25, ["C5^2"])):
        recs = []
        for h5_lab in h5_labs:
            recs.extend(cells[h4_lab][h5_lab])
        got = Counter((len(S4), r["H5"], r["beta"], r["passed"]) for r in recs)
        exp = Counter(
            (row["H4"], row["H5"], row["beta"], row["passed"])
            for row in censo["subgrupos"]
            if row["label4"] == h4_lab and row["H4"] == len(S4)
            and row["H5"] == ord5)
        if got != exp:
            censo_ok = False
            print("// CENSO_DIFF", h4_lab, ord5, "got-exp", dict(got - exp),
                  "exp-got", dict(exp - got))
assert censo_ok, "no coincide con censo120_correcto"

# tabla de celdas por orbita de H5 (valores unicos)
cell_summary = {}
for h4_lab in cells:
    cell_summary[h4_lab] = {}
    for h5_lab in cells[h4_lab]:
        recs = cells[h4_lab][h5_lab]
        r0 = recs[0]
        an = r0["_an"]
        cell_summary[h4_lab][h5_lab] = {
            "orden": r0["orden"],
            "beta": r0["beta"],
            "passed": r0["passed"],
            "per_class": an["per_class"],
            "shapes": an["shapes"],
            "sum_beta_c": an["sum_beta_c"],
            "gluing": an["gluing"],
            "shared_orbit_excess": an["shared_orbit_excess"],
            "component_merge": an["component_merge"],
            "edge_weights": an["edge_weights"],
        }
        # las 3 lineas de la misma orbita deben coincidir celda a celda
        if h5_lab in ("especial", "generica"):
            for r in recs[1:]:
                assert r["beta"] == r0["beta"]
                assert r["_an"]["per_class"] == an["per_class"]
                assert r["_an"]["sum_beta_c"] == an["sum_beta_c"]
                assert r["_an"]["gluing"] == an["gluing"]

# ------------------------------------------------------------------
# 2. Ajuste rango-1 sobre los 24 y delta de la aditividad ingenua
# ------------------------------------------------------------------
rows24 = []
for h4_lab, S4 in H4_items:
    for h5_lab, S5 in H5_items:
        r = cells[h4_lab][h5_lab][0]
        rows24.append(r)
assert len(rows24) == 24

beta_mansa = {h4: cells[h4]["trivial"][0]["beta"] for h4, _ in H4_items}
beta_unip = {h5: cells["1"][h5][0]["beta"] for h5, _ in H5_items}

delta_naive = []
for r in rows24:
    pred = beta_mansa[r["H4"]] + beta_unip[r["H5_orbita"]]
    r["delta_naive"] = r["beta"] - pred
    if r["delta_naive"] != 0:
        delta_naive.append((r["H4"], r["H5"], r["beta"], pred))
assert len(delta_naive) == 14, len(delta_naive)

# estimar w(H4) para cada H4 con H5 no trivial; debe ser constante
w_fit = {}
for h4, _ in H4_items:
    ratios = set()
    for h5, _ in H5_items:
        if beta_unip[h5] == 0:
            continue
        num = cells[h4][h5][0]["beta"] - beta_mansa[h4]
        ratios.add(Fraction(num, beta_unip[h5]))
    assert len(ratios) == 1, (h4, ratios)
    w_fit[h4] = next(iter(ratios))
assert w_fit == {"1": Fraction(1), "C2^2": Fraction(1, 6),
                 "C4^2": Fraction(0)}, w_fit
resid_rango1 = []
for r in rows24:
    pred = beta_mansa[r["H4"]] + w_fit[r["H4"]] * beta_unip[r["H5_orbita"]]
    resid_rango1.append(r["beta"] - pred)
assert all(x == 0 for x in resid_rango1)

# ------------------------------------------------------------------
# 3. Ajuste rango-1 POR CLASE (canonico) y por pegado
# ------------------------------------------------------------------
def canonical_weight(h4_lab, h5_lab, field):
    """w_c = [beta_c(H4,H5)-beta_c(H4,1)] / beta_c(1,H5)."""
    def get(rec):
        if field == "per_class":
            return {k: v["beta_c"] for k, v in rec["per_class"].items()}
        return rec[field]
    a = get(cell_summary[h4_lab][h5_lab])
    b = get(cell_summary[h4_lab]["trivial"])
    u = get(cell_summary["1"][h5_lab])
    if field == "per_class":
        out = {}
        for k in set(a) | set(b) | set(u):
            av = a.get(k, 0)
            bv = b.get(k, 0)
            uv = u.get(k, 0)
            if uv == 0:
                assert av == bv, (h4_lab, h5_lab, k, av, bv)
                continue
            out[k] = Fraction(av - bv, uv)
        return out
    if u == 0:
        assert a == b
        return None
    return Fraction(a - b, u)


per_class_weights = {}
for h4_lab in ("C2^2",):
    for h5_lab in ("especial", "generica", "C5^2"):
        wc = canonical_weight(h4_lab, h5_lab, "per_class")
        per_class_weights["%s|%s" % (h4_lab, h5_lab)] = {
            k: str(v) for k, v in sorted(wc.items())}
        # mismo peso en las 3 lineas de la orbita y en C5^2
assert per_class_weights["C2^2|especial"] == per_class_weights["C2^2|generica"]
assert per_class_weights["C2^2|especial"] == per_class_weights["C2^2|C5^2"]

# gluing weights
glue_weights = {}
for h5_lab in ("especial", "generica", "C5^2"):
    a = cell_summary["C2^2"][h5_lab]["gluing"]
    b = cell_summary["C2^2"]["trivial"]["gluing"]
    u = cell_summary["1"][h5_lab]["gluing"]
    glue_weights[h5_lab] = str(Fraction(a - b, u))
assert len(set(glue_weights.values())) == 1

# incrementos por clase clave (H4=1 -> C2^2) y suma global
key_classes = ["P5F023", "P5F016", "P5F018", "P5F031", "P5F057"]
increments = {}
for h5_lab in ("especial", "generica"):
    inc = {}
    for k in key_classes:
        a1 = cell_summary["1"][h5_lab]["per_class"].get(k, {"beta_c": 0})["beta_c"]
        a2 = cell_summary["C2^2"][h5_lab]["per_class"].get(k, {"beta_c": 0})["beta_c"]
        b2 = cell_summary["C2^2"]["trivial"]["per_class"].get(k, {"beta_c": 0})["beta_c"]
        inc[k] = {"beta_c_H4_1": a1, "beta_c_C2_triv": b2,
                  "beta_c_C2": a2, "incremento": a2 - b2}
    inc["gluing"] = {
        "beta_gluing_H4_1": cell_summary["1"][h5_lab]["gluing"],
        "beta_gluing_C2_triv": cell_summary["C2^2"]["trivial"]["gluing"],
        "beta_gluing_C2": cell_summary["C2^2"][h5_lab]["gluing"],
        "incremento": cell_summary["C2^2"][h5_lab]["gluing"]
        - cell_summary["C2^2"]["trivial"]["gluing"],
    }
    inc["total_global"] = {
        "beta_H4_1": cell_summary["1"][h5_lab]["beta"],
        "beta_C2_triv": cell_summary["C2^2"]["trivial"]["beta"],
        "beta_C2": cell_summary["C2^2"][h5_lab]["beta"],
        "incremento": cell_summary["C2^2"][h5_lab]["beta"]
        - cell_summary["C2^2"]["trivial"]["beta"],
    }
    increments[h5_lab] = inc

# comprobaciones del mecanismo
for h5_lab in ("especial", "generica"):
    inc = increments[h5_lab]
    tot = inc["total_global"]["incremento"]
    assert tot == (inc["P5F023"]["incremento"] + inc["P5F016"]["incremento"]
                   + inc["gluing"]["incremento"])
assert increments["especial"]["total_global"]["incremento"] == 16
assert increments["generica"]["total_global"]["incremento"] == 24

# ------------------------------------------------------------------
# 4. Atribucion de gauge (chords de un bosque generador)
# ------------------------------------------------------------------
chord_gauge = {}
for h4_lab, S4 in [("1", S4_1), ("C2^2", S4_c2sq)]:
    for h5_lab, S5 in [("trivial", frozenset([(0, 0)])),
                       ("especial", lines5[0]), ("generica", lines5[3])]:
        chord_gauge["%s|%s" % (h4_lab, h5_lab)] = {
            "blk": chord_attribution(S4, S5, "blk"),
            "orb": chord_attribution(S4, S5, "orb"),
            "rev": chord_attribution(S4, S5, "rev"),
        }

# ------------------------------------------------------------------
# Salida
# ------------------------------------------------------------------
result = {
    "meta": {
        "ronda": "25b",
        "fecha": "2026-12-22",
        "tema": "desglose por clase R16 del peso w(H4) en (5,2,3)",
        "base": "R24 corregida (d=5, 72 clases, 2186 bloques)",
        "universo": {"p": 5, "K": 2, "m": 3, "q": 25, "n_forms": 2607,
                     "n_clases_r16": 72, "n_bloques_R16": 2186},
    },
    "verificacion_censo120": censo_ok,
    "ajuste_24": {
        "beta_mansa_por_H4": beta_mansa,
        "beta_unip_por_H5": beta_unip,
        "w_por_H4": {k: str(v) for k, v in w_fit.items()},
        "residuo_rango1_cero_en_24": True,
        "delta_aditividad_ingenua_no_cero": len(delta_naive),
        "delta_aditividad_ingenua_total": 24,
        "delta_naive_ejemplos": delta_naive[:6],
    },
    "desglose_canonico": {
        "identidad": "beta = sum_c beta_c + gluing; gluing = (sum_c O_c - O) + (C - sum_c C_c)",
        "celdas": {h4: {h5: {k: v for k, v in rec.items() if k != "shapes"}
                        for h5, rec in cell_summary[h4].items()}
                   for h4 in cell_summary},
        "shapes_clases_activas": {
            "%s|%s" % (h4, h5): cell_summary[h4][h5]["shapes"]
            for h4 in ("1", "C2^2") for h5 in cell_summary[h4]
            if cell_summary[h4][h5]["shapes"]},
        "pesos_por_clase_C2^2": per_class_weights,
        "peso_pegado_C2^2": glue_weights,
        "incrementos": increments,
        "atribucion_gauge_chords": chord_gauge,
    },
    "conclusion": {
        "hipotesis_apaga_5_6_clases": False,
        "hipotesis_divide_por_6_por_clase": False,
        "mismo_soporte_H4_1_y_C2^2": ["P5F016", "P5F023"],
        "clases_nuevas_mansas_C2^2": ["P5F018", "P5F031", "P5F057"],
        "pesos_canonicos_por_clase_C2": {
            "P5F023": "2/9", "P5F016": "1/3", "P5F018": "0",
            "P5F031": "0", "P5F057": "0", "gluing": "-1"},
        "descomposicion_del_1_6": "1/6 = (2/9)*(3/4); P5F016 (+1/16) y pegado (-1/16) se cancelan",
        "lectura": ("El 1/6 no es una tasa uniforme por clase: es una mezcla "
                    "ponderada de pesos por clase (2/9 en P5F023 que aporta 3/4 "
                    "de beta_unip, 1/3 en P5F016 que aporta 3/16, -1 en el pegado "
                    "que aporta 1/16). Los dos ultimos se cancelan. C2^2 no apaga "
                    "5/6 de las clases ni divide cada aporte por 6: conserva las "
                    "mismas dos clases sensibles a H5 y anade tres clases mansas "
                    "(P5F018, P5F031, P5F057) con aporte constante 3."),
    },
}

with open(OUT_JSON, "w", encoding="utf-8") as f:
    json.dump(result, f, ensure_ascii=False, indent=1)

lines = []
lines.append("// R25b: desglose por clase R16 del peso w(H4) en (5,2,3)")
lines.append("// censo120 coincide: %s" % censo_ok)
lines.append("// beta_mansa(H4)=%s  beta_unip(H5)=%s" % (beta_mansa, beta_unip))
lines.append("// w(H4)=%s ; residuo rango-1 = 0 en 24/24; delta ingenua != 0 en %d/24"
             % ({k: str(v) for k, v in w_fit.items()}, len(delta_naive)))
for h4 in ("1", "C2^2"):
    for h5 in ("trivial", "especial", "generica", "C5^2"):
        r = cell_summary[h4][h5]
        pc = {k: v["beta_c"] for k, v in sorted(r["per_class"].items())}
        lines.append("// %-4s x %-8s beta=%-4d sum_beta_c=%-4d gluing=%-3d per_class=%s"
                     % (h4, h5, r["beta"], r["sum_beta_c"], r["gluing"], pc))
lines.append("// pesos canonicos por clase (C2^2): %s" % per_class_weights["C2^2|especial"])
lines.append("// peso pegado (C2^2): %s" % glue_weights["especial"])
for h5 in ("especial", "generica"):
    inc = increments[h5]
    lines.append("// incrementos C2^2 (%-8s): P5F023=%d P5F016=%d gluing=%d total=%d"
                 % (h5, inc["P5F023"]["incremento"], inc["P5F016"]["incremento"],
                    inc["gluing"]["incremento"], inc["total_global"]["incremento"]))
lines.append("// shapess P5F023 H4=1|generica: %s"
             % cell_summary["1"]["generica"]["shapes"].get("P5F023"))
lines.append("// shapes P5F023 C2^2|generica: %s"
             % cell_summary["C2^2"]["generica"]["shapes"].get("P5F023"))
OUT_TXT.write_text("\n".join(lines) + "\n", encoding="utf-8")

print("\n".join(lines))
