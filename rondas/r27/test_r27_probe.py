import json
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent


class TestR27Probe(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = json.loads((HERE / "resultado_r27_probe.json").read_text())
        cls.meta = cls.d["meta"]
        cls.v = cls.d["veredicto_probe"]
        cls.chars = ["1", "C2^2", "C3^2", "C6^2"]
        cls.lines = ["C2_line", "C3_line", "C6_line"]

    def test_meta(self):
        self.assertEqual(self.meta["n_forms"], 9009)
        self.assertEqual(self.meta["n_classes_r16"], 69)
        self.assertEqual(self.meta["n_bloques"], 7880)
        self.assertEqual(self.meta["tamano_saturado"], 2793)

    def test_veredicto_clases_y_lineas(self):
        self.assertEqual(self.v["rect_ambos"], self.chars)
        self.assertEqual(self.v["wc_ambos"], self.chars)
        self.assertEqual(self.v["cbp_ambos"], self.chars + self.lines)
        self.assertTrue(all(x == "1/1" for x in self.v["equivariancia_1_1"].values()))
        self.assertTrue(all(self.v["auditoria_L2_L3"].values()))

    def test_subconjuntos_saturados(self):
        for name in self.chars + self.lines:
            s = self.d["subgrupos"][name]["subsets"]["saturado"]
            self.assertIs(s["all_complete_bipartite"], True)
            self.assertIs(s["all_star_forest"], True)
            self.assertEqual(s["beta"], 0)
            if name in self.chars:
                self.assertIs(s["all_weight_const"], True)
                self.assertIs(s["all_rectangular"], True)
            else:
                self.assertIs(s["all_weight_const"], False)
                self.assertIs(s["all_rectangular"], False)


if __name__ == "__main__":
    unittest.main()
