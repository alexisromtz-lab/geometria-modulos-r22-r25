#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pruebas de R25b: invariantes del desglose por clase R16 (5,2,3)."""
from __future__ import annotations

import json
import unittest
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
R = json.loads((HERE / "resultado_r25b.json").read_text(encoding="utf-8"))


class TestR25b(unittest.TestCase):
    def test_censo_y_fit_rango1(self):
        self.assertTrue(R["verificacion_censo120"])
        a = R["ajuste_24"]
        self.assertEqual(a["beta_mansa_por_H4"], {"1": 0, "C2^2": 48, "C4^2": 0})
        self.assertEqual(a["beta_unip_por_H5"],
                         {"trivial": 0, "especial": 96, "generica": 144,
                          "C5^2": 144})
        self.assertEqual(a["w_por_H4"], {"1": "1", "C2^2": "1/6", "C4^2": "0"})
        self.assertTrue(a["residuo_rango1_cero_en_24"])
        self.assertEqual(a["delta_aditividad_ingenua_no_cero"], 14)
        self.assertEqual(a["delta_aditividad_ingenua_total"], 24)

    def test_identidad_canonica_por_clase(self):
        celdas = R["desglose_canonico"]["celdas"]
        esperado = {
            ("1", "trivial"): 0, ("1", "especial"): 96,
            ("1", "generica"): 144, ("1", "C5^2"): 144,
            ("C2^2", "trivial"): 48, ("C2^2", "especial"): 64,
            ("C2^2", "generica"): 72, ("C2^2", "C5^2"): 72,
        }
        for (h4, h5), beta in esperado.items():
            rec = celdas[h4][h5]
            self.assertEqual(rec["beta"], beta)
            self.assertEqual(rec["beta"],
                             rec["sum_beta_c"] + rec["gluing"])
            self.assertEqual(rec["gluing"],
                             rec["shared_orbit_excess"] + rec["component_merge"])

    def test_soporte_y_clases(self):
        celdas = R["desglose_canonico"]["celdas"]
        pc = lambda h4, h5: {k: v["beta_c"] for k, v in
                             celdas[h4][h5]["per_class"].items()}
        self.assertEqual(pc("1", "especial"),
                         {"P5F016": 18, "P5F023": 72})
        self.assertEqual(pc("1", "generica"),
                         {"P5F016": 27, "P5F023": 108})
        self.assertEqual(pc("C2^2", "trivial"),
                         {"P5F018": 3, "P5F023": 15,
                          "P5F031": 3, "P5F057": 3})
        self.assertEqual(pc("C2^2", "especial"),
                         {"P5F016": 6, "P5F018": 3, "P5F023": 31,
                          "P5F031": 3, "P5F057": 3})
        self.assertEqual(pc("C2^2", "generica"),
                         {"P5F016": 9, "P5F018": 3, "P5F023": 39,
                          "P5F031": 3, "P5F057": 3})
        # el soporte H5-sensible es el mismo en H4=1 y C2^2
        self.assertEqual(set(pc("1", "generica")), {"P5F016", "P5F023"})
        self.assertEqual(set(pc("C2^2", "generica")) - {"P5F018", "P5F031",
                                                         "P5F057"},
                         {"P5F016", "P5F023"})

    def test_pesos_por_clase_y_cancelacion(self):
        d = R["desglose_canonico"]
        self.assertEqual(d["pesos_por_clase_C2^2"]["C2^2|especial"],
                         {"P5F016": "1/3", "P5F023": "2/9"})
        self.assertEqual(d["pesos_por_clase_C2^2"]["C2^2|generica"],
                         d["pesos_por_clase_C2^2"]["C2^2|especial"])
        self.assertEqual(d["pesos_por_clase_C2^2"]["C2^2|C5^2"],
                         d["pesos_por_clase_C2^2"]["C2^2|especial"])
        self.assertEqual(d["peso_pegado_C2^2"]["especial"], "-1")
        for h5 in ("especial", "generica"):
            inc = d["incrementos"][h5]
            self.assertEqual(inc["P5F016"]["incremento"]
                             + inc["gluing"]["incremento"], 0)
            tot = inc["total_global"]["incremento"]
            self.assertEqual(tot, inc["P5F023"]["incremento"])
            self.assertEqual(Fraction(inc["P5F023"]["incremento"],
                                      inc["P5F023"]["beta_c_H4_1"]),
                             Fraction(2, 9))
        # 1/6 = (2/9)*(3/4), con P5F016 (+1/16) y pegado (-1/16) cancelados
        self.assertEqual(Fraction(2, 9) * Fraction(3, 4), Fraction(1, 6))
        self.assertEqual(Fraction(18, 96), Fraction(3, 16))
        self.assertEqual(Fraction(6, 96), Fraction(1, 16))

    def test_shapes_y_gauge(self):
        sh = R["desglose_canonico"]["shapes_clases_activas"]
        self.assertEqual(sh["1|generica"]["P5F023"]["K_b_o_beta_w"],
                         {"K_5_4_beta12_w1": 9})
        self.assertEqual(sh["1|especial"]["P5F023"]["K_b_o_beta_w"],
                         {"K_1_4_beta0_w1": 15, "K_5_4_beta12_w1": 6})
        self.assertEqual(sh["C2^2|generica"]["P5F023"]["K_b_o_beta_w"],
                         {"K_5_2_beta4_w2": 3, "K_10_2_beta9_w2": 3})
        g = R["desglose_canonico"]["atribucion_gauge_chords"]
        # la atribucion por chords coincide en blk/orb, pero no con rev
        self.assertEqual(g["1|generica"]["blk"], g["1|generica"]["orb"])
        self.assertNotEqual(g["1|generica"]["blk"], g["1|generica"]["rev"])
        # en el gauge blk la tasa 1/6 si es exacta por clase
        for k in ("P5F023", "P5F016"):
            d1 = g["1|generica"]["blk"][k]
            d0 = g["C2^2|trivial"]["blk"][k]
            dt = g["C2^2|generica"]["blk"][k]
            self.assertEqual(Fraction(dt - d0, d1), Fraction(1, 6))


if __name__ == "__main__":
    unittest.main()
