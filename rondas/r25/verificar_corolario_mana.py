#!/usr/bin/env python3.12
# -*- coding: utf-8 -*-
"""Ronda 25 corregida: criterio caracteristico de la parte mansa.

Re-analiza SOLO los JSON sellados:
  - R24 corregida (d=5): censo 120 de P(U_25^3)=C4^2 x C5^2.
  - R23 (R5/Z27): censo 30 de P(U_9^3)=C2^2 x C3^2.

Criterio medido en ambos universos:
  rect∧wc  <=>  H_{p'} es subgrupo caracteristico de la parte mansa
                P(C_{p'}^3), independiente de la parte Bockstein H_p.

R24: H4 in {1, C2^2=2G, C4^2}; 24/120 pasan, H5 arbitrario.
R23: H2 in {1, C2^2} (aqui 2G=1); 12/30 pasan, H3 arbitrario.

La afirmacion vieja G <= D (diagonales) queda invalidada: era artefacto
del cierre con d=3 de la R24 antigua. No se usa en este verificador.
"""
from __future__ import annotations

import hashlib
import json
import os
import subprocess
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT_JSON = HERE / "resultado_h_ronda25.json"


def pick_dir(names):
    for n in names:
        p = (HERE.parent / n).resolve()
        if p.is_dir():
            return p
    raise RuntimeError("no encontrado: %r bajo %s" % (names, HERE.parent))


R24_DIR = pick_dir(["r24", "nota_h_ronda24_frontera_mansa_p5"])
R23_DIR = pick_dir(["r23", "nota_h_ronda23_normalidad_perm3"])


def sha256_file(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def verify_manifest(d):
    p = subprocess.run(["shasum", "-a", "256", "-c", "MANIFEST.sha256"],
                       cwd=d, text=True, capture_output=True)
    if p.returncode != 0:
        raise RuntimeError("MANIFEST.sha256 no verifica en %s:\n%s\n%s"
                           % (d, p.stdout, p.stderr))
    return {
        "dir": d.name,
        "manifest_sha256": sha256_file(d / "MANIFEST.sha256"),
        "resultado_sha256": sha256_file(
            d / ("resultado_h_ronda24.json" if d == R24_DIR
                 else "resultado_h_ronda23.json")),
    }


def load_json(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def analyze_r24():
    j = load_json(R24_DIR / "censo120_correcto.json")
    rows = j["subgrupos"]
    pass_labels = {"1", "C2^2", "C4^2"}
    # 1) equivalencia exacta sobre los 120
    eq = all(bool(r["passed"]) == (r["label4"] in pass_labels) for r in rows)
    # 2) independencia de H5: para cada label4, los 8 H5 tienen el mismo passed
    by4 = {}
    for r in rows:
        by4.setdefault(r["label4"], []).append(r)
    indep_h5 = all(len({x["passed"] for x in rs}) == 1 for rs in by4.values())
    # 3) consistencia con saturado y beta_sat=0
    sat_same = all(r["passed"] == r["passed_sat"] for r in rows)
    sat_beta_zero = all(r["beta_sat"] == 0 for r in rows)
    # 4) rect y wc coinciden con passed, y coinciden entre si (en los 120)
    rw = all(r["rect"] == r["passed"] and r["wc"] == r["passed"] for r in rows)
    passed = [r for r in rows if r["passed"]]
    orders = dict(sorted(Counter(r["ord"] for r in passed).items()))
    h4_order_by_label = {"1": 1, "C2^2": 4, "C4^2": 16}
    h4_ok = all(r["H4"] == h4_order_by_label[r["label4"]]
                for r in rows if r["label4"] in pass_labels)
    h5_counts_all = Counter(r["H5"] for r in rows)
    return {
        "n_subgrupos": len(rows),
        "n_pasan": len(passed),
        "n_fallan": len(rows) - len(passed),
        "pasados_por_label4": dict(sorted(Counter(r["label4"]
                                                   for r in passed).items())),
        "pasan_ordenes": {str(k): v for k, v in orders.items()},
        "H5_ordenes_todos": {str(k): v for k, v in
                             sorted(h5_counts_all.items())},
        "equivalencia_label4_caracteristico": eq,
        "independencia_H5": indep_h5,
        "consistencia_saturado": sat_same,
        "beta_sat_cero": sat_beta_zero,
        "rect_wc_igual_passed": rw,
        "H4_orden_consistente": h4_ok,
        "H4_subgrupos_caracteristicos": ["1", "C2^2=2G", "C4^2=G"],
    }


def analyze_r23():
    j = load_json(R23_DIR / "resultado_h_ronda23.json")
    rows = j["censo_subgrupos_30"]["subgrupos"]
    pass_h2 = {"1", "C2^2"}
    eq = all(bool(r["rect_445"] and r["wc_445"]) == (r["H2"] in pass_h2)
             for r in rows)
    by2 = {}
    for r in rows:
        by2.setdefault(r["H2"], []).append(r)
    indep_h3 = all(len({(x["rect_445"] and x["wc_445"]) for x in rs}) == 1
                   for rs in by2.values())
    passed = [r for r in rows if r["rect_445"] and r["wc_445"]]
    return {
        "n_subgrupos": len(rows),
        "n_pasan": len(passed),
        "n_fallan": len(rows) - len(passed),
        "pasados_por_H2": dict(sorted(Counter(r["H2"] for r in passed).items())),
        "equivalencia_H2_caracteristico": eq,
        "independencia_H3": indep_h3,
        "H2_subgrupos_caracteristicos": ["1", "C2^2=G (2G=1)"],
    }


def main():
    v24 = verify_manifest(R24_DIR)
    v23 = verify_manifest(R23_DIR)
    r24 = analyze_r24()
    r23 = analyze_r23()
    ok = (r24["n_subgrupos"] == 120 and r24["n_pasan"] == 24
          and r24["n_fallan"] == 96
          and r24["equivalencia_label4_caracteristico"]
          and r24["independencia_H5"]
          and r24["consistencia_saturado"]
          and r24["beta_sat_cero"]
          and r24["rect_wc_igual_passed"]
          and r24["H4_orden_consistente"]
          and r23["n_subgrupos"] == 30 and r23["n_pasan"] == 12
          and r23["n_fallan"] == 18
          and r23["equivalencia_H2_caracteristico"]
          and r23["independencia_H3"])
    out = {
        "meta": {
            "ronda": 25,
            "fecha": "2026-12-22",
            "tema": "criterio caracteristico de la parte mansa (R24 d=5 y R23)",
            "depende_de": ["ronda24_corregida_d5", "ronda23"],
            "errata": ("La R25 antigua (G<=D) dependia del JSON R24 con d=3; "
                       "queda invalidada. Esta version usa R24 d=5."),
            "verificacion_manifiestos": [v24, v23],
        },
        "r24_p5_d5": r24,
        "r23_r5": r23,
        "unificado": {
            "criterio": ("rect∧wc ⇔ H_{p'} caracteristico en P(C_{p'}^3); "
                         "H_p arbitrario"),
            "R24_p5_pasan": "%d/%d" % (r24["n_pasan"], r24["n_subgrupos"]),
            "R23_r5_pasan": "%d/%d" % (r23["n_pasan"], r23["n_subgrupos"]),
            "R24_equivalencia": r24["equivalencia_label4_caracteristico"],
            "R23_equivalencia": r23["equivalencia_H2_caracteristico"],
            "R24_indep_H5": r24["independencia_H5"],
            "R23_indep_H3": r23["independencia_H3"],
        },
    }
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print("// R25 corregida: criterio caracteristico de la parte mansa")
    print("// R24 p=5:", json.dumps(r24, ensure_ascii=False))
    print("// R23 R5/Z27:", json.dumps(r23, ensure_ascii=False))
    print("// unificado:", json.dumps(out["unificado"], ensure_ascii=False))
    print("// ALL_CHECKS_PASSED" if ok else "// CHECKS_FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
