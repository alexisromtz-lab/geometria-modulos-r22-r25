# Verificación de integridad v1.1.0 — cruce 72 vs 69 y p=13

## 1. R27 en p=7: 72 vs 69 etiquetas R16

- El reporte de cierre R26/R27 anotó **72 clases R16** en `p=7` con 9009
  formas y 7880 bloques. Esa cifra procede de una corrida con
  `closure_sig_fast5.cpp` que conservaba `Key = array<uint8_t,25>`: con
  `N = p^{K+1} = 343 > 255` las entradas de módulo se truncan en las claves
  internas y la corrida completa de las 1623 reps produce 4 clases espurias
  sobre el sector pesado (68 exactas + 4 = 72).
- La versión `Key` `uint16_t` (validada contra los sellos de `p=5` 20/20 y
  contra `nonheavy_sig.txt`) da:
  - **68 clases exactas** sobre 1188 reps no pesadas (`p7_nonheavy_sig.txt`
    1149 reps + `p7_cut150.log` 39 exactas);
  - **1 etiqueta sintética `P7F000`** para las 435 reps CUT, que son bloques
    singleton;
  - **69 etiquetas R16** en total.
- La partición de bloques es **idéntica byte a byte** entre ambas corridas:
  **7880 bloques** con tamaños
  `{1:7689, 3:6, 6:181, 36:3, 108:1}` (misma partición, no sólo mismos
  tamaños). Con las 69 etiquetas, la sonda de los 7 subgrupos de `C_6^2`
  reproduce el mismo veredicto: **4/7** pasan `rect ∧ wc` exactamente
  `1, C2^2, C3^2, C6^2`; las 3 líneas fallan sólo `weight_const`.
- `resultado_mecanismo_r27.json` (R28) se apoya en el sellado
  `r26-p7-sonda` (`closure_sig_p7.cpp` con `Key` `uint16_t`), no en la
  corrida `uint8_t`: sus bloques especiales (24 en p=5, 36 en p=7) y la
  regularidad del mecanismo son compatibles con la partición correcta.
  El fuente `rondas/r28/closure_sig_fast13_stream.cpp` se corrigió también
  a `uint16_t`; la muestra de 300 reps no pesadas coincide con las firmas
  selladas.

## 2. p=13: sonda quirúrgica

- Universo `(13,2,3)`: 95 895 formas, 88 898 bloques
  `{1:88311, 3:6, 6:1, 12:576, 72:3, 432:1}`, 30 927 saturadas.
- 3 bloques especiales de 72 (`34845, 66195, 82338`), `S_3`-estables, sin
  formas pesadas y con una sola clase exacta cada uno; 1 regular de 432
  (`45926`).
- Veredicto: los **9** subgrupos `S_3`-invariantes
  (`1, C2^2, C4^2, C3^2, C2^2xC3^2, C4^2xC3^2, L_*, C2^2xL_*, C4^2xL_*`)
  pasan `rect ∧ wc` en universo y saturado; el control negativo
  `N=<(1,0)>` falla sólo `weight_const` en exactamente los 3 bloques
  especiales (pesos `{1,12}`). Auditorías L2/L3 True en las 10 sondas;
  `β_sat = 0`.
- `check_blocks.py`: equivariancia de bloques correcta para `act1`, `act2` y
  seis elementos de `W`; los 3 bloques especiales y el regular son
  `S_3`-estables (12 órbitas de tamaño 6 en cada especial; 2 de tamaño 3 +
  12 de tamaño 6 en el regular).

## 3. Estado externo

La release v1.1.0 está publicada en GitHub (tag/release `v1.1.0`) y en Zenodo
(registro `25726478`, DOI `10.5281/zenodo.25726478`). El ORCID
`0009-0001-9116-075X` ya está incorporado en los metadatos de este paquete.
