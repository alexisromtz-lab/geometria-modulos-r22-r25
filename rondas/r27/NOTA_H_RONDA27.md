# NOTA H — Ronda 27: sonda `(p,K,m)=(7,2,3)` y separación `GL₂` vs `S₃`

**Fecha:** 2026-12-22 (ejecución); 2026-12-28 (integrada a v1.1.0)
**Dependencias:** R24 corregida (`d=5`), R25 corregida, R26 corregida (borde
`p=2` con `e=3`, `Z/8`).
**Preregistro:** `PRERREGISTRO_R27.md` (antes de correr la sonda).
**Script:** `sonda_r27_p7.py`; datos `resultado_r27_probe.json`,
`salida_r27_probe.txt`; `base_geometria.py`; datos `p7_forms.txt`,
`p7_blocks.txt`, `p7_actions.bin`, `p7_probe_elems.txt`.
**Pruebas:** `test_r27_probe.py` (stdlib, RC 0).

---

## 0. Universo

- `(p,K,m)=(7,2,3)`, `q=p^K=49`, anillo `Z/343` (`e=3`), `d=5`.
- **9009 formas HNF**; 1623 órbitas de permutación de columnas
  (`{1:9, 2:9, 3:216, 6:1389}`); **69 etiquetas R16**
  (68 clases exactas sobre 1188 reps no pesadas + 1 etiqueta sintética
  `P7F000` para las 435 reps CUT); **7880 bloques** `{1:7689, 3:6, 6:181, 36:3, 108:1}`.
- Grupo proyectivo `P(U₄₉³) = U₄₉²` de orden `42² = 1764` (`U₄₉ ≅ C₆ × C₇`).
- Parte mansa `C₆² ≅ C₂² × C₃²`; parte Bockstein `C₇²`.
- Estrato saturado `D_vis=(0,0,2)`: **2793 formas**.

**Cruce de integridad 72 vs 69.** Una corrida previa con
`closure_sig_fast5.cpp`/`fast5_timed` (que heredaba `Key = array<uint8_t,25>`)
reportó 72 clases; ese generador trunca las entradas de módulo (N=343>255) y
la etiqueta de las 435 reps pesadas se vuelve inestable. La versión correcta
(`Key` `uint16_t`, validada contra `nonheavy_sig.txt` y `p=5` 20/20) da
**68 clases exactas** sobre las 1188 reps no pesadas (`p7_nonheavy_sig.txt`
1149 + `p7_cut150.log` 39) y, con la etiqueta sintética única `P7F000` para
las 435 reps CUT, **69 etiquetas**. La partición de bloques con ambas
versiones es **idéntica** (7880 bloques y tamaños `{1:7689,3:6,6:181,36:3,108:1}`);
la sonda R27 recalificada con las 69 etiquetas da el mismo veredicto 4/7.
`resultado_mecanismo_r27.json` (R28) usa el mismo esquema u16/sellado
`r26-p7-sonda`, no el `uint8_t`.

---

## 1. Sonda preregistrada (7 subgrupos puros de `C₆²`)

Características: `1` (1), `C₂²=3G` (4), `C₃²=2G` (9), `C₆²=G` (36).
Líneas representativas: `C₂_line=<(3,0)>` (2), `C₃_line=<(2,0)>` (3),
`C₆_line=<(1,0)>` (6).

### Predicciones preregistradas

1. `equivariancia_R16 = 1/1` en los 7 subgrupos.
2. `all_complete_bipartite = True` en los 7 (también en saturado).
3. `all_weight_const` (y `rect`) pasa exactamente en las 4 características y
   falla en las 3 líneas: **4/7 pasan, 3/7 fallan**.
4. Leyes L2/L3 en todas las aristas.
5. Sin pesos 4 ni mezclas `{1,2,4}` (`|U₄₉|=42` no tiene orden 4).
6. Consistencia universo/saturado.

### Resultado medido

| subgrupo | orden | `rect∧wc` univ | `cbp` univ | `beta` univ | `rect∧wc` sat | `beta` sat |
|---|---:|---|---|---:|---|---:|
| `1` | 1 | True | True | 0 | True | 0 |
| `C₂²` | 4 | True | True | 180 | True | 0 |
| `C₃²` | 9 | True | True | 120 | True | 0 |
| `C₆²` | 36 | True | True | 0 | True | 0 |
| `C₂_line` | 2 | False | True | 300 | False | 0 |
| `C₃_line` | 3 | False | True | 400 | False | 0 |
| `C₆_line` | 6 | False | True | 500 | False | 0 |

- **4/7 pasan `rect∧wc`** exactamente las 4 características; las 3 líneas
  fallan **sólo `weight_const`** (`cbp=True`).
- `equivariancia_R16=1/1` en los 7; auditorías L2 y L3 True en los 7;
  `beta_sat=0` en los 7; consistencia universo/saturado exacta.
- En las líneas que fallan hay 3 componentes mixtas sobre los 3 bloques
  especiales de 36 formas (los bloques `S₃`-estables), con pesos mixtos
  `{1,2}`, `{1,3}`, `{1,6}` y componentes de bloque 1 / 24/20/16 órbitas.
- **Lectura:** en `p=7`, `GL₂`-característicos = 4 (`{1,C₂²,C₃²,C₆²}`) pero
  `S₃`-invariantes = 6 (añaden `L_*=<(2,4)>` orden 3 y `C₂²×L_*` orden 12).
  La sonda de 7 confirma que los 4 características pasan y las 3 líneas
  fallan; la extensión a los 6 `S₃`-invariantes (con los 2 extra) y el censo
  completo 300 quedan en el sellado `p7_full300.json` / nota R28.

---

## 2. Límites

- Sonda sobre 7 de los 30 subgrupos mansos; no se ejecutó el censo de 300
  en esta ronda (la sonda completa `p7_full300.json` del sellado R26 usa
  el esquema de 69 etiquetas).
- Mediciones exactas en `(7,2,3)`; no teorema general.
- `closure_sig_fast5_timed` (con `Key` `uint8_t`) es solo diagnóstico del
  artefacto 72; la referencia correcta es `closure_sig_fast5_u16.cpp` y las
  firmas exactas de las 1188 reps no pesadas en `p7_reps_sig_e3_u16.txt`.
  La corrida exacta de las 435 formas pesadas queda innecesaria (singleton).

---

## 3. Reproducción

```bash
python3.12 -B sonda_r27_p7.py
python3.12 -B -m unittest test_r27_probe.py -v
shasum -a 256 -c MANIFEST.sha256
```

`sonda_r27_p7.py` lee `p7_forms.txt`, `p7_blocks.txt`, `p7_actions.bin`,
`p7_probe_elems.txt` y `base_geometria.py` de esta carpeta.
