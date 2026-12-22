#!/usr/bin/env python3.12
# -*- coding: utf-8 -*-
"""Tests Ronda 25 corregida: criterio caracteristico de la parte mansa."""

import json
import os
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))


class TestRonda25Corregida(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "resultado_h_ronda25.json")) as f:
            cls.j = json.load(f)
        cls.r24 = cls.j["r24_p5_d5"]
        cls.r23 = cls.j["r23_r5"]

    def test_r24_censo120_caracteristico(self):
        r = self.r24
        self.assertEqual(r["n_subgrupos"], 120)
        self.assertEqual(r["n_pasan"], 24)
        self.assertEqual(r["n_fallan"], 96)
        self.assertIs(r["equivalencia_label4_caracteristico"], True)
        self.assertIs(r["independencia_H5"], True)
        self.assertIs(r["consistencia_saturado"], True)
        self.assertIs(r["beta_sat_cero"], True)
        self.assertIs(r["rect_wc_igual_passed"], True)
        self.assertIs(r["H4_orden_consistente"], True)
        self.assertEqual(r["pasados_por_label4"],
                         {"1": 8, "C2^2": 8, "C4^2": 8})
        self.assertEqual(r["pasan_ordenes"], {
            "1": 1, "4": 1, "5": 6, "16": 1, "20": 6, "25": 1,
            "80": 6, "100": 1, "400": 1})

    def test_r23_censo30_caracteristico(self):
        r = self.r23
        self.assertEqual(r["n_subgrupos"], 30)
        self.assertEqual(r["n_pasan"], 12)
        self.assertEqual(r["n_fallan"], 18)
        self.assertIs(r["equivalencia_H2_caracteristico"], True)
        self.assertIs(r["independencia_H3"], True)
        self.assertEqual(r["pasados_por_H2"], {"1": 6, "C2^2": 6})

    def test_unificado_y_sellos(self):
        u = self.j["unificado"]
        self.assertEqual(u["R24_p5_pasan"], "24/120")
        self.assertEqual(u["R23_r5_pasan"], "12/30")
        self.assertTrue(u["R24_equivalencia"])
        self.assertTrue(u["R23_equivalencia"])
        self.assertTrue(u["R24_indep_H5"])
        self.assertTrue(u["R23_indep_H3"])
        self.assertIn("d=3", self.j["meta"]["errata"])
        for v in self.j["meta"]["verificacion_manifiestos"]:
            self.assertEqual(len(v["manifest_sha256"]), 64)
            self.assertEqual(len(v["resultado_sha256"]), 64)


if __name__ == "__main__":
    unittest.main()
