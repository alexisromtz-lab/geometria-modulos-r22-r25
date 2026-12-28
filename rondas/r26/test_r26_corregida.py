#!/usr/bin/env python3.12
# -*- coding: utf-8 -*-
"""Tests exactos de la R26 corregida (anillo Z/8, e=3) y auditoria de pesos."""
from __future__ import annotations

import json
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent


class TestR26Corregida(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.j = json.loads(
            (HERE / "resultado_r26_corregida.json").read_text(encoding="utf-8")
        )

    def test_universo_y_convencion(self):
        m = self.j["meta"]
        self.assertEqual((m["p"], m["K"], m["m"], m["q"]), (2, 2, 3, 4))
        self.assertIn("Z/8", m["anillo_correcto"])
        self.assertIn("Z/4", m["anillo_r26_erroneo"])

    def test_modelo_correcto_e3(self):
        e3 = self.j["modelos"]["3"]
        self.assertEqual(e3["anillo"], "Z/8")
        self.assertEqual(e3["n_classes"], 36)
        self.assertEqual(e3["n_blocks"], 70)
        self.assertEqual(e3["n_bloques_saturado"], 16)
        self.assertEqual(
            e3["block_sizes"],
            {"1": 53, "3": 10, "4": 1, "6": 4, "9": 2},
        )

    def test_modelo_artefacto_e2(self):
        e2 = self.j["modelos"]["2"]
        self.assertEqual(e2["anillo"], "Z/4")
        self.assertEqual(e2["n_classes"], 6)
        self.assertEqual(e2["n_blocks"], 6)
        self.assertEqual(
            e2["block_sizes"],
            {"1": 1, "5": 1, "11": 1, "16": 1, "30": 1, "66": 1},
        )

    def test_prediccion_sostenida_en_e3(self):
        v = self.j["veredicto"]
        self.assertIn("SOSTENIDA", v["H_R26_BORDE_P2_EN_E3"])
        self.assertEqual(len(v["pasan_e3_129"]), 5)
        self.assertEqual(len(v["pasan_e3_28"]), 5)
        self.assertEqual(v["pasan_e2_129"], ["1"])
        self.assertEqual(v["pesos_mezclados_e3"], [])
        self.assertEqual(v["pesos_mezclados_e2"], [[1, 2], [1, 2, 4], [1, 4]])
        self.assertTrue(v["bloques_fijos_e2"])
        self.assertTrue(v["bloques_permutados_e3"])

    def test_lema_estabilizadores_y_bloques(self):
        for ename, model in self.j["modelos"].items():
            for r in model["subgrupos"]:
                self.assertEqual(
                    r["equivariancia_R16"]["fraccion_bloques_preservados"],
                    "1/1",
                    (ename, r["label"]),
                )
                for sn in ("universo_129", "saturado_28"):
                    a = r["auditoria"][sn]
                    self.assertTrue(a["L2_orbit_eq_stab_index"], (ename, r["label"], sn))
                    self.assertTrue(a["L3_w_times_kb_eq_orbit"], (ename, r["label"], sn))
                    self.assertTrue(a["sat_orbits_homogeneous"])

    def test_e3_todos_rectangulares_y_peso_constante(self):
        for r in self.j["modelos"]["3"]["subgrupos"]:
            for sn in ("universo_129", "saturado_28"):
                s = r["subsets"][sn]
                self.assertTrue(s["all_rectangular"])
                self.assertTrue(s["all_weight_const"])
                self.assertTrue(s["all_complete_bipartite"])
                self.assertTrue(s["star_forest"])
                self.assertEqual(s["beta"], 0)
                self.assertEqual(r["auditoria"][sn]["mixed_components"], [])


if __name__ == "__main__":
    unittest.main()
