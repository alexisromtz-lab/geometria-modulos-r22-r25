#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tests autocontenidos de la Ronda 24 (p=5,K=2,m=3)."""

import json
import os
import unittest
from collections import Counter

import sonda_h_ronda24 as S

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "resultado_h_ronda24.json")
CLS = os.path.join(HERE, "clases_r16_2607.json")


class TestRonda24(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(RES) as f:
            cls.res = json.load(f)
        with open(CLS) as f:
            cls.cls = json.load(f)
        cls.forms = S.enumerate_forms(S.P, S.K, S.M)

    def test_formas_y_clases_2607_72(self):
        self.assertEqual(len(self.forms), 2607)
        self.assertEqual(self.cls["n_forms"], 2607)
        self.assertEqual(self.cls["n_classes"], 72)
        self.assertEqual(self.res["universo_523"]["n_clases_r16"], 72)
        members = set()
        for c in self.cls["classes"]:
            self.assertEqual(len(c["members"]), c["size"])
            for H in c["members"]:
                Ht = tuple(tuple(int(x) for x in row) for row in H)
                self.assertIn(Ht, set(self.forms))
                members.add(Ht)
        self.assertEqual(len(members), 2607)

    def test_saturado_775(self):
        sat = 0
        for H in self.forms:
            dv, _ = S.valuaciones_minores(H, S.P, S.K, S.M)
            if dv == (0, 0, 2):
                sat += 1
        self.assertEqual(sat, 775)
        self.assertEqual(self.res["universo_523"]["saturado_775"], 775)
        self.assertTrue(self.res["universo_523"]["diag_Delta_U25_trivial"])

    def test_bloques_2186_y_703(self):
        u = self.res["universo_523"]
        self.assertEqual(u["n_bloques_R16"], 2186)
        self.assertEqual(u["block_sizes"],
                         {"1": 2079, "3": 6, "4": 96, "6": 1,
                          "24": 3, "48": 1})
        self.assertEqual(u["n_bloques_saturado"], 703)
        self.assertEqual(u["proj_U25_orden"], 400)
        self.assertTrue(u["proj_kernel_no_trivial"])

    def test_quince_subgrupos_puros(self):
        recs = self.res["grupos_puros_C4_2"]
        self.assertEqual(len(recs), 15)
        self.assertEqual(Counter(r["tipo"] for r in recs),
                         {"1": 1, "C2_line": 3, "C4_line": 6, "C2^2": 1,
                          "C4xC2": 3, "C4^2": 1})
        fr = self.res["resumen_frontera"]
        self.assertEqual(fr["subgrupos_puros_totales"], 15)
        self.assertEqual(fr["n_pasan"], 3)
        self.assertEqual(fr["n_fallan"], 12)
        self.assertEqual(fr["pasan_rect_y_wc"], ["1", "C2^2", "C4^2"])

    def test_caracteristicos_C4_2(self):
        char, ng = S.all_characteristic_subgroups_c4sq()
        labs = sorted(S.subgroup_label_c4sq(x) for x in char)
        self.assertEqual(labs, ["1", "C2^2", "C4^2"])
        self.assertEqual(ng, 96)
        fr = self.res["resumen_frontera"]
        self.assertEqual(fr["subgrupos_caracteristicos_C4_2"], labs)
        self.assertTrue(fr["pasan_igual_a_caracteristicos"])
        self.assertEqual(fr["n_GL2_Z4"], 96)

    def test_betas_puros_distintos(self):
        betas = {}
        for r in self.res["grupos_puros_C4_2"]:
            betas[r["label"]] = r["subsets"]["universo_2607"]["beta"]
        self.assertEqual(betas["1"], 0)
        self.assertEqual(betas["C2^2"], 48)
        self.assertEqual(betas["C4^2"], 0)
        self.assertEqual(betas["C2_line<2,0>"], 96)
        self.assertEqual(betas["C4_line<1,0>"], 144)
        self.assertEqual(betas["C4xC2<0,2;1,0>"], 48)
        # pesos constantes en C2^2 aunque beta != 0
        for r in self.res["grupos_puros_C4_2"]:
            a = r["subsets"]["universo_2607"]
            if r["tipo"] in ("1", "C2^2", "C4^2"):
                self.assertTrue(a["all_rectangular"])
                self.assertTrue(a["all_weight_const"])
            else:
                self.assertFalse(a["all_rectangular"])
                self.assertFalse(a["all_weight_const"])

    def test_testigos_bockstein_independencia(self):
        w = {r["label"]: r for r in self.res["testigos_bockstein"]}
        self.assertEqual(w["B_puro=P(C5^3)"]["subsets"]["universo_2607"]["beta"],
                         144)
        self.assertTrue(w["B_puro=P(C5^3)"]["subsets"]["universo_2607"]
                        ["all_rectangular"])
        self.assertEqual(w["C2^2_x_C5^2"]["subsets"]["universo_2607"]["beta"],
                         72)
        self.assertTrue(w["C2^2_x_C5^2"]["subsets"]["universo_2607"]
                        ["all_rectangular"])
        self.assertFalse(w["C2_line_x_C5^2"]["subsets"]["universo_2607"]
                         ["all_rectangular"])
        self.assertEqual(w["P_U25_full"]["orden_efectivo"], 400)
        fr = self.res["resumen_frontera"]
        self.assertTrue(fr["independencia_rect_wc_respecto_S5"])
        self.assertFalse(fr["falsador_independencia_encontrado"])
        self.assertTrue(fr["beta_no_es_independiente"])
        for c in fr["testigos_bockstein_independencia_rect_wc"]:
            self.assertTrue(c["mismo_rect_wc_que_tame_puro_2607"])
            self.assertTrue(c["mismo_rect_wc_que_tame_puro_775"])

    def test_equivariancia_y_saturado(self):
        fr = self.res["resumen_frontera"]
        self.assertTrue(fr["rect_y_wc_consistentes_2607_775"])
        self.assertTrue(fr["beta_saturado_775_siempre_cero"])
        for r in (self.res["grupos_puros_C4_2"]
                  + self.res["testigos_bockstein"]):
            self.assertEqual(r["equivariancia_R16"]
                             ["fraccion_bloques_preservados"], "1/1")
            eq = r["equivariancia_R16"]
            self.assertEqual(eq["pares_bloque_g_preservados"],
                             eq["pares_bloque_g_total"])
            self.assertTrue(eq["tasa_ruptura"].startswith("0/"))
            for s in ("universo_2607", "saturado_775"):
                self.assertTrue(r["subsets"][s]["beta_eq_poly"])


if __name__ == "__main__":
    unittest.main()
