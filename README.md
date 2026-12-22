# Geometría de módulos R22–R25 · v1.0.0

Paquete de investigación reproducible sobre formas HNF, clases exactas R16,
bloques mínimos, censo de subgrupos y el criterio característico de la parte
mansa en `(5,2,3)` y `R5/Z27`.

**Autor:** José Alexis Román Martínez (Alexis Román) ·
**ORCID:** [0009-0001-9116-075X](https://orcid.org/0009-0001-9116-075X) ·
**Afiliación:** Platino Labs
**Licencia:** código GPL-3.0-or-later; notas, actas, JSON y manifiestos
CC BY 4.0 (ver `LICENSES.md`).
**Repositorio:** <https://github.com/alexisromtz-lab/geometria-modulos-r22-r25>
**DOI Zenodo (v1.0.0):** [10.5281/zenodo.25541118](https://doi.org/10.5281/zenodo.25541118)
· **DOI conceptual:** [10.5281/zenodo.25541117](https://doi.org/10.5281/zenodo.25541117)

## Resultados

| ronda | universo | resultado medido |
|---|---|---|
| **R22** | `R5/Z27`: 445 HNF, 64 clases exactas, 324 bloques | geometría rectangular `K_(b,o)` con peso constante para los grupos simétricos `S^3`; frontera asimétrica rompe rectangularidad y peso; `H_RECTANGULAR_SIMETRICO` confirmada en lo medido. |
| **R23** | `R5/Z27`, 30 subgrupos de `P(U_9^3)=C_2^2×C_3^2` | `H_NORMALIDAD_PERM3`: `L_0` y `P(C_2^3)×L_0` rectangulares; el eje 2 rompe, el eje 3 no; en el censo pasan **12/30**, exactamente `H2 ∈ {1, C2^2}` con `H3` arbitrario; se preregistra el held-out `(5,2,3)`. |
| **R24 corregida** | `(5,2,3)` sobre `Z/125`, `d=5`: 2607 HNF, 775 saturadas | **72 clases R16** por firma `(n_modules, iso_sig_fixed)` (validación exacta en p=3: reproduce las 64 clases selladas de R16; en p=5 no se ejecutó backtracking exacto sobre `P5F071`, límite declarado), **2186 bloques** `{1:2079, 3:6, 4:96, 6:1, 24:3, 48:1}`, **703** bloques tocados por el saturado; censo exhaustivo de **120 subgrupos: 24 pasan / 96 fallan**; condición exacta `H4 ∈ {1, C2^2=2G, C4^2}` (subgrupos característicos de `C4^2`) y `H5` arbitrario. En 775 saturadas `β=0` para los 120 y el patrón `rect∧wc` coincide. La frontera 2-primaria de R23 queda sostenida y refinada en este universo. |
| **R25 corregida** | corolario sobre los censos sellados R23 y R24 corregida | En `(5,2,3)`: 24/120 pasan, exactamente `H4` característico de `C4^2`, independiente de `H5`. En R5/Z27: 12/30 pasan, exactamente `H2 ∈ {1,C2^2}` (característicos de `C2^2`), independiente de `H3`. Criterio unificado medido: `rect∧wc ⇔ H_{p'}` característico de la parte mansa `P(C_{p'}^3)`. |

### Errata obligatoria (R24 antigua y R25 antigua)

La R24 anterior (`nota_h_ronda24_heldout_p5_523`) llamó
`close_record(RING, M=3, phis)` con `d=3`; la dimensión correcta del modelo
R5 es `d=5` (R16 la usa y reproduce las 64 clases exactas de p=3). Por eso
quedan **invalidados** y no deben citarse:

- las 17 clases / 1156 bloques de la R24 antigua;
- el censo 6/120 “sólo diagonales”;
- la equivalencia antigua `rect∧wc ⇔ G ⊆ D` de la R25 antigua.

La conciliación completa y la evidencia están en
`rondas/r24/RECONCILIACION_R24_R25.md`. En p=3, `d=5` reproduce las clases
selladas y `d=3` diverge en 45/60 clases muestreadas.

### Límites declarados

- Los resultados son mediciones exhaustivas en los universos indicados; no
  son teoremas generales para todo `(p,K,m)`.
- En p=5 las 72 clases usan la firma R16 validada exactamente en p=3; el
  backtracking de isomorfismo exacto sobre tablas grandes de p=5 no se
  ejecutó en esta ronda.
- R25 acota el criterio característico a R5/Z27 (30 subgrupos) y a
  `(5,2,3)` (120 subgrupos); no se lanza `p=7` ni se generaliza.

## Estructura

```
rondas/r22/   sonda, resultado JSON, nota, origen, tests y manifiesto
rondas/r23/   sonda, resultado JSON, nota, origen, tests y manifiesto
rondas/r24/   R24 corregida (d=5): sonda, clases R16 p=5, C++ generador,
              censo 120 corregido, conciliación, nota, tests y sellos
rondas/r25/   R25 corregida: verificador del criterio, recomputador del
              censo 120, resultado, nota, tests y sellos
docs/         acta de prioridad, procedencia y errata
LICENSE       GPLv3 (código)
LICENSE-CC-BY-4.0.txt  CC BY 4.0 (notas, JSON, manifiestos)
LICENSES.md   reparto exacto de licencias
verificar_paquete.py   verificación de sellos, tests y corolario
depositar_zenodo.py    despacho de depósito (ensayo por defecto; requiere ZENODO_TOKEN)
```

## Reproducción rápida

Requisitos: Python 3.12+, `shasum` (macOS/Linux). Sin dependencias externas
para la verificación; `reproducir_censo120.py` usa `multiprocessing` (`fork`).

```bash
python3.12 -B verificar_paquete.py
```

Ese comando verifica los cuatro `MANIFEST.sha256`, el manifiesto raíz,
ejecuta todos los tests unittest de R22–R25 y vuelve a correr el verificador
independiente de R25; debe terminar en `PAQUETE_OK`.

Recomputación completa del censo 120 de R24 corregida (opcional, ~30 s en 8
núcleos):

```bash
cd rondas/r25
python3.12 -B reproducir_censo120.py    # CENSO120_OK
```

Reproducción completa de las sondas (opcional; R24 corregida tarda ~44 s con
C++ ya compilado / ~3 s los tests):

```bash
cd rondas/r22 && PYTHONHASHSEED=0 python3.12 -B sonda_h_ronda22.py
cd ../r23 && PYTHONHASHSEED=0 python3.12 -B sonda_h_ronda23.py
cd ../r24 && python3.12 -B sonda_h_ronda24.py
cd ../r25 && python3.12 -B verificar_corolario_mana.py
```

## Cita

Ver `CITATION.cff`. Si se usa este paquete, citar la release `v1.0.0` del
repositorio y el DOI de Zenodo cuando esté depositado.

## Procedencia y edición pública

La edición pública conserva los resultados corregidos, adapta sólo
referencias de rutas locales a rutas relativas y añade licencias, cita,
metadatos y verificadores. Los sellos originales, la corrección `d=5` y los
cambios exactos están en `docs/PROVENANCE.md`. El acta de autoría/prioridad
está en `docs/ACTA_PRIORIDAD_20261222.md`.
