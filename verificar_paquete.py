#!/usr/bin/env python3.12
# -*- coding: utf-8 -*-
"""Verifica sellos, tests y corolario del paquete público R22-R28 (v1.1.0)."""
from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ROUNDS = ["r22", "r23", "r24", "r25", "r25b", "r26", "r27", "r28"]
TEST_FILES = {
    "r22": "test_ronda22.py",
    "r23": "test_ronda23.py",
    "r24": "test_ronda24.py",
    "r25": "test_ronda25.py",
    "r25b": "test_r25b.py",
    "r26": "test_r26_corregida.py",
    "r27": "test_r27_probe.py",
    "r28": "test_ronda28.py",
}


def run(cmd, cwd, env=None):
    print(">", " ".join(cmd), "  [cwd=%s]" % cwd)
    p = subprocess.run(cmd, cwd=cwd, text=True, capture_output=True, env=env)
    if p.stdout:
        print(p.stdout.rstrip())
    if p.stderr:
        print(p.stderr.rstrip(), file=sys.stderr)
    if p.returncode != 0:
        raise SystemExit("FALLO: %s (rc=%d)" % (" ".join(cmd), p.returncode))
    return p.stdout


def main():
    full_census = "--censo-completo" in sys.argv[1:]
    env = dict(os.environ)
    env["PYTHONHASHSEED"] = "0"
    # 1) manifiestos por ronda
    for r in ROUNDS:
        d = ROOT / "rondas" / r
        run(["shasum", "-a", "256", "-c", "MANIFEST.sha256"], d)
    # 2) manifiesto raíz
    if not (ROOT / "MANIFEST.sha256").exists():
        raise SystemExit("FALLO: falta MANIFEST.sha256 raíz")
    run(["shasum", "-a", "256", "-c", "MANIFEST.sha256"], ROOT)
    # 3) tests unittest de las ocho rondas
    for r in ROUNDS:
        d = ROOT / "rondas" / r
        run(["python3.12", "-B", "-m", "unittest", TEST_FILES[r], "-v"],
            d, env)
    # 4) verificador independiente R25
    r25 = ROOT / "rondas" / "r25"
    out = run(["python3.12", "-B", "verificar_corolario_mana.py"], r25, env)
    if "ALL_CHECKS_PASSED" not in out:
        raise SystemExit("FALLO: R25 no reportó ALL_CHECKS_PASSED")
    if full_census:
        out2 = run(["python3.12", "-B", "reproducir_censo120.py"], r25, env)
        if "CENSO120_OK" not in out2:
            raise SystemExit("FALLO: censo 120 no reportó CENSO120_OK")
    # 5) re-comprobar manifiestos tras R25 (debe ser determinista)
    for r in ROUNDS:
        run(["shasum", "-a", "256", "-c", "MANIFEST.sha256"],
            ROOT / "rondas" / r)
    run(["shasum", "-a", "256", "-c", "MANIFEST.sha256"], ROOT)
    print("PAQUETE_OK" + (" (censo completo)" if full_census else ""))


if __name__ == "__main__":
    main()
