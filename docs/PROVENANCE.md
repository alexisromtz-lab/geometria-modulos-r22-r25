# Procedencia y edición pública — R22–R28 (v1.1.0)

## 1. Sellos originales y corrección `d=5`

Los archivos fuente de R22–R25 se cerraron localmente el 2026-12-21/22.
Hashes SHA-256 de los `MANIFEST.sha256` originales vigentes (v1.0.0):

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

## 2. Cambios de la edición pública v1.0.0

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

## 3. Añadidos y cambios de v1.1.0 (2026-12-28)

- **R25b:** incorporada desde `archivo-frio/nota_h_ronda25b_peso_sobrevivencia_p5`
  (nota `NOTA_R25B.md`, `sonda_r25b.py`, `orbitas_s3_p1.py`,
  `resultado_r25b.json`, `salida_r25b.txt`, `test_r25b.py`). Sólo lectura de
  R24 corregida; añade el desglose por clase y las órbitas anharmónicas `S₃`.
- **R26 corregida:** incorporada desde `investigacion-geometria-modulos-r26-correccion`
  (`CORRECCION_R26_E3.md`, `sonda_r26_corregida.py`, `base_geometria.py`,
  `closure_sig.cpp`, `p2_forms_e2/e3.txt`, `p2_sig_e2/e3.txt`,
  `resultado_r26_corregida.json`, `salida_r26_corregida.txt`,
  `test_r26_corregida.py`). Se añade la nota conciliadora
  `NOTA_H_RONDA26.md` y la nota previa `NOTA_R26_ANTERIOR_SUPERADA.md`
  (con aviso de que sus números 1/5 y `{1,2},{1,4},{1,2,4}` son del
  artefacto `e=2`, `Z/4`). La causa es la convención R18 `e=K+1=3` (`Z/8`).
- **R27:** incorporada desde `investigacion-geometria-modulos-r27-p7`
  (sonda p=7, datos `p7_*`, `resultado_r27_probe.json`, notas y tests).
  Se convirtió `test_r27_probe.py` a `unittest.TestCase` (antes era script;
  `unittest` devolvía rc=5 sin tests) sin cambiar sus aserciones.
- **R28:** cierre quirúrgico de `p=13` (2026-12-28) y nota de mecanismo
  `H_MECANISMO`. Se incorporan datos y scripts de
  `investigacion-geometria-modulos-r27-p13` y `investigacion-geometria-modulos-r27-r28`,
  con rutas relativas adaptadas: `sonda_p13.py` y `build_cid_acts.py` /
  `prep_p13_orbits.py` / `check_blocks.py` usan `../r24`; los datos de
  p=13 se leen como `.bin` crudos (`p13_cid.bin`, `p13_act1.bin`,
  `p13_act2.bin`, `p13_block_of.bin`). Se añade `test_ronda28.py`
  (stdlib, sin `numpy`) que ejercita el JSON, los binarios y las
  auditorías L2/L3. `sonda_p13.py` requiere `numpy` para re-ejecutarse.
- **Metadatos y documentación:** `README.md`, `CITATION.cff`, `.zenodo.json`,
  `zenodo.md`, `LICENSES.md`, `RELEASE_NOTES_v1.1.0.md`,
  `verificar_paquete.py` (8 rondas), `depositar_zenodo.py`
  (`geometria-modulos-r22-r25-v1.1.0.tar.gz`) y esta procedencia actualizados
  a v1.1.0, junto con `docs/nota_corta_r22_r28.tex` (+ PDF), el borrador
  extendido `docs/ARTICULO_GEOMETRIA_MODULOS_v1.1.0.tex`, el correo técnico
  `docs/CORREO_TECNICO_v1.1.0.md` y la nota de integridad
  `docs/VERIFICACION_INTEGRIDAD_v1.1.0.md`. La versión `v1.0.0` (`10.5281/zenodo.25541118`, DOI conceptual
  `10.5281/zenodo.25541117`) queda intacta en el historial de git.
- **Manifiestos nuevos v1.1.0:**
  R25b `aae80e8ac1eebb7cf6c70cd8997c8753b0511b0f36966646e84f7b9b7feeda67`,
  R26 `e1b59d6889db471d30d770bfdd8c9819ff04e28f09e681af0eac24f0cf8fd5e7`,
  R27 `d56498bad5fcefc48965d62f78904891245f4bbee6f7b2db0490d903f8e4aa2c`,
  R28 `37c445dbb03c7d4e029bace693fd37010f2fea660fc4f8b192a9b3e5bac36ed8`.
- **Estado:** v1.1.0 publicada en Zenodo (registro `25726478`, DOI
  `10.5281/zenodo.25726478`) y en GitHub (tag/release `v1.1.0`). El DOI
  conceptual `10.5281/zenodo.25541117` se mantiene.

## 4. Reparto de licencias

- **Código** (`rondas/**/*.py`, `rondas/**/*.cpp`,
  `verificar_paquete.py`, `depositar_zenodo.py`): **GPL-3.0-or-later**
  (`LICENSE`).
- **Notas, actas, JSON, salidas, binarios de datos y manifiestos**:
  **CC BY 4.0** (`LICENSE-CC-BY-4.0.txt`).
- Atribución: José Alexis Román Martínez (ORCID 0009-0001-9116-075X),
  Platino Labs, `geometria-modulos-r22-r25` v1.1.0.

## 5. Verificación

```bash
python3.12 -B verificar_paquete.py
python3.12 -B verificar_paquete.py --censo-completo   # ~30 s, incluye 120
```

Debe verificar los ocho manifiestos de ronda, el manifiesto raíz, los tests
R22–R28 y el corolario R25, y terminar en `PAQUETE_OK`; con
`--censo-completo` añade `CENSO120_OK`.
