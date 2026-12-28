# Geometría de módulos R22–R28 · v1.1.0

Paquete de investigación reproducible sobre formas HNF, clases exactas R16,
bloques mínimos, censos de subgrupos, geometría rectangular de componentes y
el criterio `Weyl(A₂)` (`S₃`-invariante) de la parte mansa en
`(p,K,m)=(p,2,3)` para `p = 3, 5, 7, 13`, con el borde `p=2` corregido
(`Z/8`).

**Autor:** José Alexis Román Martínez (Alexis Román) ·
**ORCID:** [0009-0001-9116-075X](https://orcid.org/0009-0001-9116-075X) ·
**Afiliación:** Platino Labs
**Licencia:** código GPL-3.0-or-later; notas, actas, JSON y manifiestos
CC BY 4.0 (ver `LICENSES.md`).
**Repositorio:** <https://github.com/alexisromtz-lab/geometria-modulos-r22-r25>
**DOI conceptual:** [10.5281/zenodo.25541117](https://doi.org/10.5281/zenodo.25541117)
· **DOI v1.0.0 (depositado):** [10.5281/zenodo.25541118](https://doi.org/10.5281/zenodo.25541118)
· **DOI v1.1.0 (publicado):** [10.5281/zenodo.25726478](https://doi.org/10.5281/zenodo.25726478)

## Resultados

| ronda | universo | resultado medido |
|---|---|---|
| **R22** | `R5/Z27`: 445 HNF, 64 clases exactas, 324 bloques | geometría rectangular `K_(b,o)` con peso constante para los grupos simétricos `S³`; frontera asimétrica rompe rectangularidad y peso; `H_RECTANGULAR_SIMETRICO` confirmada en lo medido. |
| **R23** | `R5/Z27`, 30 subgrupos de `P(U_9^3)=C_2^2×C_3^2` | `H_NORMALIDAD_PERM3`: `L_0` y `P(C_2^3)×L_0` rectangulares; el eje 2 rompe, el eje 3 no; en el censo pasan **12/30**, exactamente `H2 ∈ {1, C2^2}` con `H3` arbitrario; se preregistra el held-out `(5,2,3)`. |
| **R24 corregida** | `(5,2,3)` sobre `Z/125`, `d=5`: 2607 HNF, 775 saturadas | **72 clases R16** por firma, **2186 bloques** `{1:2079, 3:6, 4:96, 6:1, 24:3, 48:1}`, **703** bloques tocados por el saturado; censo exhaustivo de **120 subgrupos: 24 pasan / 96 fallan**; condición exacta `H4 ∈ {1, C2^2=2G, C4^2}` (característicos de `C4^2`) y `H5` arbitrario. En 775 saturadas `β=0` y el patrón `rect∧wc` coincide. |
| **R25 corregida** | corolario sobre R23 y R24 corregida | Criterio unificado medido: `rect∧wc ⇔ H_{p'}` característico de la parte mansa. En `(5,2,3)`: 24/120; en R5/Z27: 12/30. |
| **R25b** | desglose por clase R16 en `(5,2,3)` + órbitas `S₃` en `P¹(F_p)` | El `1/6` agregado no es tasa uniforme por clase: `P5F023 → 2/9`, `P5F016 → 1/3`, pegado `−1`; ajuste rango-1 exacto 24/24. Órbitas anarmónicas `S₃`: especial, armónica y equianharmónica (`p≡1 mod 3`). |
| **R26 corregida** | borde `p=2`: `(2,2,3)`, `q=4`, anillo `Z/8` (`e=3`) | 129 formas, 28 saturadas; **36 clases, 70 bloques** `{1:53,3:10,4:1,6:4,9:2}`; **`rect∧wc` pasa 5/5** en 129 y 28; `equivariancia 1/1`, L2/L3/L4, `β=0`. El artefacto `e=2` (`Z/4`) daba 1/5 con pesos `{1,2},{1,4},{1,2,4}`. |
| **R27** | sonda `(7,2,3)` sobre `Z/49`, anillo `Z/343` (`e=3`): 9009 HNF, 1623 órbitas, **69 etiquetas R16** (68 exactas + etiqueta pesada `P7F000`), **7880 bloques**, 2793 saturadas | 7 subgrupos puros de `C₆²`: pasan `rect∧wc` **4/7**, exactamente características `{1,C₂²,C₃²,C₆²}`; las 3 líneas fallan sólo `weight_const` (`cbp=True`). `equivariancia 1/1`, L2/L3, `β_sat=0`. |
| **R28** | `H_MECANISMO` en `p=5,7` + cierre quirúrgico de `(13,2,3)` sobre `Z/169`, anillo `Z/2197` (`e=3`): **95 895 HNF**, 16 311 órbitas, **88 898 bloques**, 30 927 saturadas | 3 bloques especiales de 72 (`S₃`-estables, sin formas pesadas) + 1 regular de 432. Los **9 subgrupos `S₃`-invariantes** (6 `GL₂`-característicos `{1,C₂²,C₄²}×{1,C₃²}` + 3 candidatos extra `{1,C₂²,C₄²}×L_*`, `L_*=<(4,8)>`, órdenes 3,12,48) **pasan `rect∧wc`** en universo y saturado; el control negativo `N=<(1,0)>` falla sólo `weight_const` en exactamente los 3 bloques especiales. Auditorías L2/L3 True; `β_sat=0`. Predicción `H_MECANISMO`: **9/90** (los 9 que pasan verificados; 81 restantes no enumerados). |

### Erratas obligatorias

1. **R24 antigua y R25 antigua (`d=3`):** la R24 anterior llamó
   `close_record(RING, M=3, phis)` con `d=3`; la dimensión correcta es
   `d=5`. Quedan **invalidados** las 17 clases / 1156 bloques, el censo
   6/120 y la equivalencia antigua `rect∧wc ⇔ G ⊆ D`. Ver
   `rondas/r24/RECONCILIACION_R24_R25.md`.
2. **R26 anterior (`e=2`, `Z/4`):** la nota previa del borde `p=2` declaraba
   falsada `H_R26_BORDE_P2` con 1/5 y pesos `{1,2}`, `{1,4}`, `{1,2,4}`. Es
   el artefacto de invocar `closure_sig` con `e=2` (`Z/4`) en vez de la
   convención R18 `e=K+1=3` (`Z/8`). En el modelo correcto pasa **5/5**. Ver
   `rondas/r26/NOTA_H_RONDA26.md`.

### Nomenclatura

En los sellados `p=3,5,7` y en la sonda `p=13`, **todas** las componentes
medidas son bipartitas completas: `all_complete_bipartite = True` en el
100% de los subgrupos. El campo `all_rectangular` de los JSON se define
como `all_complete_bipartite ∧ all_weight_const`; por eso `rect` también da
`False` cuando falla `weight_const`. El criterio discriminante es
**únicamente `weight_const`**.

### Límites declarados

- Los resultados son mediciones exhaustivas en los universos indicados; no
  son teoremas generales para todo `(p,K,m)`.
- En p=5 las 72 clases usan la firma R16 validada exactamente en p=3; el
  backtracking de isomorfismo exacto sobre tablas grandes no se ejecutó.
- En p=13 las clases R16 exactas cubren los 11 265 representantes no
  pesados; los 5 046 pesados llevan etiqueta sintética (los bloques
  especiales y el regular no contienen formas pesadas). La sonda es
  quirúrgica sobre 10 subgrupos (9 `S₃`-invariantes + 1 control negativo);
  no se ejecutó el censo de los 90.
- `H_MECANISMO` es una regularidad medida en `p=3,5,7,13`; quedan abiertos
  la fórmula general de `β` y de `s(p-1)` para todo primo impar y la
  generalización `m≥4` (`H_ANOMALIA_DIVIDE_M`, `q|m`).

## Estructura

```
rondas/r22/   R22: sonda, resultado, nota, origen, tests y manifiesto
rondas/r23/   R23: sonda, resultado, nota, origen, tests y manifiesto
rondas/r24/   R24 corregida (d=5): sonda, clases R16 p=5, C++ generador,
              censo 120, conciliación, nota, tests y sellos
rondas/r25/   R25 corregida: verificador del criterio, recomputador censo 120
rondas/r25b/  R25b: desglose por clase y órbitas S3 en P^1(F_p)
rondas/r26/   R26 corregida: borde p=2 en Z/8 (e=3) y conciliación e=2
rondas/r27/   R27: sonda p=7 (69 etiquetas R16, bloques y acciones; reporte de cierre)
rondas/r28/   R28: H_MECANISMO y cierre quirúrgico p=13 (formas, cid,
              act1/act2, block_of, sonda y nota)
docs/         acta de prioridad, procedencia, nota corta LaTeX/PDF
LICENSE       GPLv3 (código)
LICENSE-CC-BY-4.0.txt  CC BY 4.0 (notas, JSON, manifiestos)
LICENSES.md   reparto exacto de licencias
verificar_paquete.py   verificación de sellos, tests y corolario
depositar_zenodo.py    despacho de depósito (ensayo por defecto; requiere ZENODO_TOKEN)
```

## Reproducción rápida

Requisitos: Python 3.12+, `shasum` (macOS/Linux). Sin dependencias externas
para la verificación; `sonda_p13.py` (opcional, ~8–12 s) requiere `numpy`.

```bash
python3.12 -B verificar_paquete.py
```

Verifica los ocho `MANIFEST.sha256` de ronda, el manifiesto raíz, ejecuta
todos los tests unittest de R22–R28 y vuelve a correr el verificador
independiente de R25; debe terminar en `PAQUETE_OK`.

Recomputación completa del censo 120 de R24 (opcional, ~30 s):

```bash
cd rondas/r25
python3.12 -B reproducir_censo120.py          # CENSO120_OK
```

Sondas opcionales:

```bash
cd rondas/r22 && PYTHONHASHSEED=0 python3.12 -B sonda_h_ronda22.py
cd ../r23 && PYTHONHASHSEED=0 python3.12 -B sonda_h_ronda23.py
cd ../r24 && python3.12 -B sonda_h_ronda24.py
cd ../r25 && python3.12 -B verificar_corolario_mana.py
cd ../r25b && python3.12 -B sonda_r25b.py
cd ../r26 && python3.12 -B sonda_r26_corregida.py
cd ../r27 && python3.12 -B sonda_r27_p7.py
cd ../r28 && python3 -B sonda_p13.py          # requiere numpy
```

## Cita

Ver `CITATION.cff`. Si se usa este paquete, citar la release `v1.1.0` del
repositorio y su DOI de versión `10.5281/zenodo.25726478` (DOI conceptual
`10.5281/zenodo.25541117`; v1.0.0 tiene `10.5281/zenodo.25541118`).

## Procedencia y edición pública

La edición pública conserva los resultados corregidos, adapta sólo
referencias de rutas locales a rutas relativas y añade licencias, cita,
metadatos y verificadores. Los sellos originales, las correcciones y los
cambios exactos están en `docs/PROVENANCE.md`. El acta de autoría/prioridad
está en `docs/ACTA_PRIORIDAD_20261222.md`.
