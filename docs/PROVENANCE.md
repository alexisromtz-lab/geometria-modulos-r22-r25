# Procedencia y edición pública — R22–R25 corregido

## 1. Sellos originales y corrección `d=5`

Los archivos fuente se cerraron localmente el 2026-12-21/22. Hashes SHA-256
de los `MANIFEST.sha256` originales vigentes:

| ronda | `MANIFEST.sha256` original vigente |
|---|---|
| R22 | `da7457bc883ce73eb5f8f822959b63ef16ff42880143dc8665161031cc8110ce` |
| R23 | `3a78fdd35469ff1673cc1462ce98fb2594c1bf9157222293556ebcfa755c3f39` |
| R24 corregida (`d=5`) | `3f89e7454d2dd671a18ce4ae5be846443c2767e2897c4dfc7b1a1fd2e0f1426f` |
| R25 corregida | `afb86c037bd9a9ee35b6e5123c5ead7ef5863737710960bf9ca506602ff07cca` |

**Cuarentena (no citar):** R24 antigua (`d=3`), manifiesto
`c428c411bc45a33618dd14d89ac6998169a9a687024a1ba9bc92763c043c8069`, y
R25 antigua (`G⊆D`), manifiesto
`820d7e5139c01bf48ccd2f8888d67ad78f6d65ed0ae95191d94a38e384a75b32`. La
R24 antigua pasó `M=3` en vez de `d=5` a `close_record`; sus 17 clases / 1156
bloques y su censo 6/120 son artefactos de dimensión. La R24 corregida usa
`d=5` (validado en p=3 contra las 64 clases selladas; `d=3` divergía en
45/60 muestras).

## 2. Cambios de la edición pública

Para que el paquete sea autocontenido al clonarlo en otra máquina se
aplicaron únicamente cambios de empaquetado, sin modificar los resultados:

1. **Rutas locales → relativas:** en `rondas/r23/sonda_h_ronda23.py`
   (fallback de `clases_r16_445.json`), en
   `rondas/r25/verificar_corolario_mana.py` y
   `rondas/r25/reproducir_censo120.py` (autodetección `../r24` / `../r23`),
   en las notas, `ORIGEN`, `RECONCILIACION` y logs.
2. **R24 corregida:** se incorporan los archivos sellados de la R24 con
   `d=5`: `sonda_h_ronda24.py`, `clases_r16_2607.json`,
   `closure_sig_p5.cpp`, generadores de órbitas/clases,
   `censo120_correcto.json`, `RECONCILIACION_R24_R25.md`, nota, tests y
   salidas. Se omiten copias duplicadas de `LICENSE` en la carpeta de ronda
   (viven en la raíz).
3. **R25 corregida:** nueva ronda que sustituye a la R25 antigua; verifica
   R23 y R24 corregida, incluye `censo120_correcto.json` y un recomputador
   completo (`reproducir_censo120.py`, `CENSO120_OK`).
4. **Metadato R25 regenerado:** `resultado_h_ronda25.json` conserva los
   resultados del criterio y actualiza los metadatos de verificación de
   manifiestos públicos.
5. **Añadidos de publicación:** `README.md`, `LICENSES.md`, `LICENSE`,
   `LICENSE-CC-BY-4.0.txt`, `CITATION.cff`, `.zenodo.json`, `zenodo.md`,
   `RELEASE_NOTES_v1.0.0.md`, `verificar_paquete.py`, `depositar_zenodo.py`,
   `docs/ACTA_PRIORIDAD_20261222.md`, `docs/PROVENANCE.md`, `.gitignore`.
6. **Sellos públicos:** se regeneraron los `MANIFEST.sha256` de cada ronda
   y el `MANIFEST.sha256` raíz para la edición pública.

## 3. Reparto de licencias

- **Código** (`rondas/**/*.py`, `rondas/r24/closure_sig_p5.cpp`,
  `verificar_paquete.py`, `depositar_zenodo.py`): **GPL-3.0-or-later**
  (`LICENSE`).
- **Notas, actas, JSON, salidas y manifiestos**: **CC BY 4.0**
  (`LICENSE-CC-BY-4.0.txt`).
- Atribución: José Alexis Román Martínez (ORCID 0009-0001-9116-075X),
  Platino Labs, `geometria-modulos-r22-r25` v1.0.0.

## 4. Verificación

```bash
python3.12 -B verificar_paquete.py
python3.12 -B verificar_paquete.py --censo-completo   # ~30 s, incluye 120
```

Debe verificar los cuatro manifiestos de ronda, el manifiesto raíz, los
tests y el corolario R25, y terminar en `PAQUETE_OK`; con
`--censo-completo` añade `CENSO120_OK`.
