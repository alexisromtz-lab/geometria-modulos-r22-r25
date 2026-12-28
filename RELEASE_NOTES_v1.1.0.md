# `geometria-modulos-r22-r25` v1.1.0 — R22 a R28 corregidas

## Añadido en v1.1.0

- **R25b (desglose por clase R16 en `(5,2,3)` + órbitas `S₃` en `P¹(F_p)`):**
  el `1/6` agregado no es una tasa uniforme por clase (`P5F023 → 2/9`,
  `P5F016 → 1/3`, pegado `−1`; ajuste rango-1 exacto en 24/24). Órbitas
  anarmónicas de `S₃ = Weyl(A₂)`: especial `{0,1,∞}`, armónica
  `{-1,2,1/2}` y equianharmónica de tamaño 2 si `p≡1 mod 3` (`p=7,13`).
- **R26 corregida (borde `p=2`, anillo `Z/8`, `e=3`):** 129 formas, 28
  saturadas; 36 clases, 70 bloques `{1:53,3:10,4:1,6:4,9:2}`; **5/5** pasan
  `rect∧wc` en 129 y en 28; `equivariancia 1/1`; auditorías L2/L3/L4;
  `β=0`. **Conciliación:** la nota R26 anterior (1/5, pesos `{1,2},{1,4},
  {1,2,4}`) es el artefacto `e=2` (`Z/4`); con la convención R18 (`e=3`,
  `Z/8`) la hipótesis `H_R26_BORDE_P2` queda **sostenida 5/5**.
- **R27 (sonda `(7,2,3)`):** 9009 formas, 1623 órbitas, 69 etiquetas R16 (68 exactas +
  etiqueta pesada `P7F000`), 7880 bloques `{1:7689,3:6,6:181,36:3,108:1}`, 2793 saturadas. En los 7
  subgrupos puros de `C₆²` pasan `rect∧wc` **4/7** (sólo las 4
  características; las 3 líneas fallan únicamente `weight_const`).
- **R28 (`H_MECANISMO` + cierre quirúrgico `p=13`):**
  - Mecanismo en `p=5,7`: 3 bloques especiales `S₃`-estables de `3·2(p-1)`
    formas (24/36) y 1 regular de `3(p-1)²` (48/108); las 3 cámaras de
    `2(p-1)` formas explican el fallo de `weight_const` cuando `H` no es
    `S₃`-invariante.
  - `p=13`: 95 895 formas, 16 311 órbitas, 68 clases exactas + etiqueta
    sintética pesada (69), **88 898 bloques** `{1:88311,3:6,6:1,12:576,
    72:3,432:1}`; 3 bloques especiales de 72 (34 845, 66 195, 82 338),
    `S₃`-estables, sin formas pesadas; 1 regular de 432 (45 926); 30 927
    saturadas.
  - Los **9 subgrupos `S₃`-invariantes** (6 `GL₂`-característicos +
    3 candidatos extra `{1,C₂²,C₄²}×L_*`, `L_*=<(4,8)>`) **pasan
    `rect∧wc`** en universo y saturado; el control negativo `N=<(1,0)>`
    falla sólo `weight_const`, con 3 componentes mixtas sobre los 3
    bloques especiales (`b=1,o=28,pesos {1,12}`). Auditorías L2/L3 True;
    `β_sat=0`.
  - Predicción `H_MECANISMO`: **9/90** (los 9 que pasan verificados; los
    81 restantes no enumerados; sonda quirúrgica sin censo de 90).

## Nomenclatura (aclaración)

En `p=3,5,7,13` todas las componentes medidas son bipartitas completas
(`all_complete_bipartite=True` en el 100% de los subgrupos); el campo
`all_rectangular` de los JSON es `cbp ∧ wc`, así que `rect` también falla
cuando falla `wc`. El único criterio discriminante es `weight_const`.

## Erratas (sin cambios respecto de v1.0.0)

- R24 antigua (`d=3`) y R25 antigua (`G⊆D`) quedan validadas como erróneas
  y no deben citarse; detalle en `rondas/r24/RECONCILIACION_R24_R25.md`.
- R26 anterior (`e=2`, `Z/4`) queda **superada** por la corrección `e=3`
  (`Z/8`); ver `rondas/r26/NOTA_H_RONDA26.md`.

## Abierto (no reclamado como cerrado)

- Fórmula general de `β` y de `s(p-1)` para todo primo impar.
- Generalización `m ≥ 4` y predicción `H_ANOMALIA_DIVIDE_M` (`q | m`).
- Censo completo de los 90 subgrupos de `C₁₂²` en `p=13` (sólo se corrió la
  sonda de 9 `S₃`-invariantes + 1 control negativo).
- Clases R16 exactas de las 5 046 familias pesadas de `p=13`.
- Backtracking exacto de isomorfismo en p=5 sobre `P5F071` (límite
  heredado de v1.0.0).

## Verificación

- `python3.12 -B verificar_paquete.py` → `PAQUETE_OK` (8 manifiestos de
  ronda, manifiesto raíz, tests R22–R28, verificador R25).
- `cd rondas/r25 && python3.12 -B reproducir_censo120.py` → `CENSO120_OK`.
- Licencia dual: código GPL-3.0-or-later (`LICENSE`); notas, actas, JSON y
  manifiestos CC BY 4.0 (`LICENSE-CC-BY-4.0.txt`).

## Estado de publicación

- Publicada el 2026-12-28 en Zenodo (registro `25726478`) con DOI de versión
  `10.5281/zenodo.25726478` bajo el DOI conceptual `10.5281/zenodo.25541117`;
  GitHub tag/release `v1.1.0`. `v1.0.0` permanece depositada con DOI
  `10.5281/zenodo.25541118`.
