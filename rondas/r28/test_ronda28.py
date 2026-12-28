#!/usr/bin/env python3.12
# -*- coding: utf-8 -*-
"""Pruebas de R28: mecanismo S3 en p=5,7 y cierre quirurgico de p=13.

Sin dependencias externas: JSON + binarios crudos (.bin) leidos con array.
"""
from __future__ import annotations

import json
import unittest
from array import array
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
PASS9 = ["1", "C2^2", "C4^2", "C3^2", "C2^2xC3^2", "C4^2xC3^2",
         "L_*", "C2^2xL_*", "C4^2xL_*"]
NEG = "N=<(1,0)>"
SPECIAL = [34845, 66195, 82338]


class TestRonda28(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.R = json.loads((HERE / "resultado_sonda_p13.json").read_text())

    def test_meta_universo_y_bloques(self):
        m = self.R["meta"]
        self.assertEqual((m["p"], m["K"], m["m"], m["q"], m["anillo"], m["e"]),
                         (13, 2, 3, 169, 2197, 3))
        self.assertEqual(m["n_forms"], 95895)
        self.assertEqual(m["n_blocks"], 88898)
        self.assertEqual(m["block_sizes_hist"],
                         {"1": 88311, "3": 6, "6": 1, "12": 576,
                          "72": 3, "432": 1})
        self.assertEqual(m["saturado"], 30927)
        self.assertEqual(m["dvis_hist"]["0|0|2"], 30927)
        self.assertEqual(m["n_exact_classes"], 68)
        self.assertEqual(m["n_classes"], 69)

    def test_veredicto_s3(self):
        v = self.R["veredicto"]
        self.assertEqual(v["pasan_universo"], PASS9)
        self.assertEqual(v["pasan_saturado"], PASS9)
        self.assertEqual(v["pasan_ambos"], PASS9)
        self.assertEqual(v["fallan_universo"], [NEG])
        self.assertEqual(v["fallan_saturado"], [NEG])
        # los 6 GL2-caracteristicos + los 3 candidatos extra = 9 S3-invariantes
        subs = self.R["subgrupos"]
        self.assertEqual(sorted(subs), sorted(PASS9 + [NEG]))
        self.assertEqual(subs[NEG]["orden"], 12)

    def test_auditorias_y_mecanismo(self):
        subs = self.R["subgrupos"]
        for name in PASS9 + [NEG]:
            r = subs[name]
            self.assertTrue(r["auditoria_L2_orbit_size_eq_index"], name)
            self.assertTrue(r["auditoria_L3_weight_eq_index_over_kb"], name)
            for sn in ("universo", "saturado"):
                s = r["subsets"][sn]
                self.assertTrue(s["all_complete_bipartite"], (name, sn))
                self.assertTrue(s["beta_eq_poly"], (name, sn))
            if name in PASS9:
                for sn in ("universo", "saturado"):
                    s = r["subsets"][sn]
                    self.assertTrue(s["all_weight_const"], (name, sn))
                    self.assertTrue(s["all_rectangular"], (name, sn))
            else:
                for sn in ("universo", "saturado"):
                    s = r["subsets"][sn]
                    self.assertFalse(s["all_weight_const"])
                    self.assertFalse(s["all_rectangular"])
                    mc = s["mixed_components"]
                    if sn == "universo":
                        self.assertEqual(s["n_mixed_components"], 3)
                        self.assertEqual({tuple(x["blocks_u_first"]) for x in mc},
                                         {(b,) for b in SPECIAL})
                    else:
                        self.assertEqual(s["n_mixed_components"], 1)
                        self.assertEqual({tuple(x["blocks_u_first"]) for x in mc},
                                         {(66195,)})
                    for x in mc:
                        self.assertEqual(x["weights"], [1, 12])
                        self.assertEqual((x["b"], x["o"]), (1, 28))
        # beta_sat = 0 en las 10 sondas
        for name in PASS9 + [NEG]:
            self.assertEqual(subs[name]["subsets"]["saturado"]["beta"], 0, name)

    def test_block_of_binario_y_equivarianza(self):
        n = 95895
        block_of = array("i")
        with open(HERE / "p13_block_of.bin", "rb") as f:
            block_of.fromfile(f, n)
        self.assertEqual(len(block_of), n)
        self.assertTrue(all(0 <= b < 88898 for b in block_of))
        sizes = [0] * 88898
        for b in block_of:
            sizes[b] += 1
        self.assertEqual(dict(Counter(sizes)),
                         {1: 88311, 3: 6, 6: 1, 12: 576, 72: 3, 432: 1})
        special = [b for b, s in enumerate(sizes) if s == 72]
        self.assertEqual(special, SPECIAL)
        # formas de los bloques especiales: una sola clase, sin etiqueta pesada 68
        cid = array("B")
        with open(HERE / "p13_cid.bin", "rb") as f:
            cid.fromfile(f, n)
        self.assertEqual(len(cid), n)
        for b in SPECIAL:
            classes = {cid[i] for i in range(n) if block_of[i] == b}
            self.assertEqual(len(classes), 1, b)
            self.assertNotIn(68, classes)
        # equivariancia R16 bajo los generadores act1, act2 (y biyeccion de bloques)
        for fn in ("p13_act1.bin", "p13_act2.bin"):
            act = array("i")
            with open(HERE / fn, "rb") as f:
                act.fromfile(f, n)
            self.assertEqual(len(act), n)
            img = [-1] * 88898
            for i in range(n):
                b = block_of[i]
                bi = block_of[act[i]]
                if img[b] == -1:
                    img[b] = bi
                else:
                    self.assertEqual(img[b], bi, (fn, i))
            self.assertEqual(len(set(img)), 88898, fn)

    def test_mecanismo_json(self):
        mech = json.loads((HERE / "resultado_mecanismo_r27.json").read_text())
        self.assertEqual(mech["p13_sonda_quirurgica"]["bloques"], 88898)
        self.assertEqual(mech["p13_sonda_quirurgica"]["bloques_especiales_72"],
                         SPECIAL)
        self.assertTrue(mech["p13_sonda_quirurgica"]["auditoria_L2_L3"])
        self.assertIn("9/90", mech["p13_sonda_quirurgica"]["veredicto"])


if __name__ == "__main__":
    unittest.main()
