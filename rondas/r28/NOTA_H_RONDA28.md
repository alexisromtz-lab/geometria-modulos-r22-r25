# NOTA H — Ronda 28: `Weyl(A₂)` (`H_MECANISMO`) y cierre quirúrgico de `p=13`

**Fecha:** 2026-12-28
**Dependencias:** R24 corregida (`d=5`), R25 corregida, R25b (órbitas `S₃` en
`P¹(F_p)`), R27 (`p=7`), R26 corregida (borde `p=2`, `e=3`).
**Script principal:** `sonda_p13.py` (requiere `numpy`); datos `resultado_sonda_p13.json`,
`resultado_mecanismo_r27.json`; salida `salida_sonda_p13.txt`.
**Pruebas:** `test_ronda28.py` (5 tests, stdlib, RC 0, 0.06 s).

---

## 0. Enunciado y nomenclatura

**`H_MECANISMO`:** para `(p, K=2, m=3)` con `p` primo impar y
`U = (Z/(p-1))²`, el criterio `rect ∧ weight_const` sobre el grafo
`bloque × órbita` de la parte mansa se cumple **si y sólo si** `H ≤ U` es
invariante bajo `S₃ = Weyl(A₂)` (representación estándar de permutación de
columnas en el módulo de aumento: `σ(a,b)=(b,a)`, `τ(a,b)=(-a,b-a)`).

**Nomenclatura (corregida respecto de la nota R27/R28 previa):** en los
datos sellados `p=3,5,7` y en la sonda `p=13`, **todas** las componentes
medidas son bipartitas completas: `all_complete_bipartite = True` en el
100% de los subgrupos. El campo `all_rectangular` de los JSON se define como
`all_complete_bipartite ∧ all_weight_const`; por eso `rect` también da
`False` cuando falla `weight_const`. El **único criterio discriminante** en
esta serie es `weight_const`; `cbp` no falla en ningún caso medido.

**Borde `p=2` (R26 corregida):** fuera del enunciado impar; con la
convención de anillo `Z/p^{K+1}` (R18), `e=K+1=3`, anillo `Z/8`, el borde da
**5/5** (`rect ∧ wc` en 129 formas y en 28 saturadas). El artefacto `e=2`
(`Z/4`) daba 1/5 con pesos `{1,2}, {1,4}, {1,2,4}` y `cbp=True` con
`wc=False`; ver `rondas/r26/NOTA_H_RONDA26.md`.

---

## 1. Evidencia sellada `p = 3, 5, 7`

| `p` | subgrupos mansas | S₃-invariantes (= pasan) | total con Bockstein | observación |
|---|---|---|---|---|
| 3 | 5 | 2 | 12/30 | coincidencia `GL₂ = S₃` |
| 5 | 15 | 3 | 24/120 | `GL₂-característico = 3 = S₃-invariante` |
| 7 | 30 | 6 | 60/300 | `GL₂-característico = 4`, `S₃-invariante = 6` → separa |

En `p=7` los 6 `S₃`-invariantes son: orden 1, `C₂²` (4), `C₃²` (9),
`L_* = <(2,4)>` (3), `C₂²×L_*` (12), `C₆²` (36); los 24 restantes forman
6 órbitas `S₃` de tamaño 3 y 1 de tamaño 6. En `p=5` los 12 fallos forman
4 órbitas de tamaño 3 con `β`: líneas `C₂`→96, `C₄` canónicas→144, `C₄` no
canónicas→160, `C₄×C₂`→48.

**Mecanismo verificado en `p=5, p=7`:** 3 bloques especiales
`S₃`-estables de tamaño `3·2(p-1)` (24 en p=5; 36 en p=7) más 1 bloque
regular de tamaño `3(p-1)²` (48; 108). En cada bloque especial las formas se
parten en 3 cámaras de `2(p-1)` formas (8; 12), los tres conjugados `S₃` de
`H`. Si `H` no es `S₃`-invariante, las tres cámaras del mismo componente
tienen estabilizadores `H`-distintos ⇒ órbitas de tamaños distintos ⇒
`weight_const` falla en las 3 componentes (pesos mixtos); si `H` es
`S₃`-invariante, `S₃` balancea las cámaras y todas las componentes son
regulares. En ambos primos `β_sat=0` en el estrato saturado
`D_vis=(0,0,2)` (775 formas en p=5; 2793 en p=7) y el corte `rect∧wc`
coincide con el universo.

**Órbitas anarmónicas (R25b, `orbitas_s3_p1.py`):** `S₃` sobre `P¹(F_p)`
tiene órbitas: especial `{0,1,∞}` (tamaño 3); armónica `{-1,2,1/2}`
(tamaño 3, estabilizador `C₂`); equianharmónica (tamaño 2, estabilizador
`C₃`, aparece si `p≡1 mod 3`, p. ej. p=7 `{3,5}` y p=13 `{4,10}`);
genérica (tamaño 6, cuando hay). En `p=5` hay especial + armónica; en `p=7`
y `p=13` aparece la equianharmónica.

---

## 2. Cierre quirúrgico de `p=13` (medido 2026-12-28)

Universo `(p,K,m)=(13,2,3)`: `q=169`, anillo `Z/2197` (`e=3`),
**95 895 formas HNF**, 16 311 órbitas de permutación de columnas
(`{1:9, 2:9, 3:630, 6:15663}`), grupo `W = P(U₁₆₉³) = U₁₆₉²` de orden
`156² = 24 336` (generador `g=2`). Parte mansa `C₁₂² ≅ C₄² × C₃²`;
`GL₂`-característicos: 6 = `{1, C₂², C₄²} × {1, C₃²}`; `S₃`-invariantes: 9
(los 6 más `{1, C₂², C₄²} × L_*`, `L_* = <(4,8)>` anti-diagonal).

### 2.1 Clases R16 y bloques

- 11 265 representantes de permutación de columnas no pesados: firmas R16
  exactas con `closure_sig_fast13_stream` (`e=3`, `Key` `uint16_t`) ⇒ **68 clases exactas**.
- 5 046 representantes pesados: familia `diag(1,1,169)` con
  `a₀₂≠0, a₁₂≠0, a₀₂+a₁₂≠1 mod 169`; se les asigna la etiqueta sintética
  única 68 (69 etiquetas, mismo esquema que el sellado `p=7` de 69
  etiquetas). Límite declarado: no se calculó la clase R16 exacta de las
  formas pesadas; los bloques especiales no contienen ninguna de ellas.
- `block_of` reconstruido sobre las 95 895 formas (hash 64-bit + verificación
  exacta de colisiones): **88 898 bloques**, tamaños
  `{1: 88311, 3: 6, 6: 1, 12: 576, 72: 3, 432: 1}`.
  - **3 bloques especiales de 72** (`3·2(p-1)`): índices 34 845, 66 195,
    82 338; `S₃`-estables, cada uno con una sola clase exacta (33, 48, 13) y
    sin formas pesadas.
  - **1 bloque regular de 432** (`3(p-1)²`): índice 45 926, clase 64.
- Equivariancia R16 verificada en `act1`, `act2` y en 6 elementos de `W`:
  la imagen de cada bloque es un bloque y la aplicación inducida es
  biyectiva.
- Estrato saturado `D_vis=(0,0,2)`: **30 927 formas** (histograma
  `D_vis`: `0|0|0:1, 0|0|1:183, 0|0|2:30927, 0|1|2:33489, 0|2|2:30927,
  1|2|2:367, 2|2|2:1`).

### 2.2 Subgrupos evaluados y veredicto

Se evaluaron 10 subgrupos (sin censo de 90): los 3 candidatos extra
`{1,C₂²,C₄²} × L_*` (órdenes 3, 12, 48), los 6 `GL₂`-característicos
(controles positivos; junto con los 3 extra forman los 9 `S₃`-invariantes),
y el control negativo `N = <(1,0)>` (línea no fija por `S₃`, orden 12).

| subgrupo | tipo | orden | `β` univ | `rect∧wc` univ | `rect∧wc` sat | `β` sat |
|---|---|---:|---:|---|---|---:|
| `1` | GL₂-car | 1 | 0 | True | True | 0 |
| `C₂²` | GL₂-car | 4 | 1440 | True | True | 0 |
| `C₄²` | GL₂-car | 16 | 864 | True | True | 0 |
| `C₃²` | GL₂-car | 9 | 1152 | True | True | 0 |
| `C₂²×C₃²` | GL₂-car | 36 | 480 | True | True | 0 |
| `C₄²×C₃²` | GL₂-car | 144 | 0 | True | True | 0 |
| `L_*` | extra | 3 | 4224 | True | True | 0 |
| `C₂²×L_*` | extra | 12 | 2400 | True | True | 0 |
| `C₄²×L_*` | extra | 48 | 1056 | True | True | 0 |
| `N=<(1,0)>` | control negativo | 12 | 3872 | **False** | **False** | 0 |

- Los **9 `S₃`-invariantes pasan** `rect ∧ wc` (`cbp=wc=True`) en universo
  y saturado; los 3 candidatos extra confirman la extensión a `p=13`.
- `N = <(1,0)>` falla **sólo `weight_const`** (`cbp=True`) en ambos
  estratos: exactamente 3 componentes mixtas en el universo, sobre los 3
  bloques especiales (`b=1, o=28, pesos {1,12}`), y 1 en el saturado
  (bloque 66 195, `b=1, o=28, pesos {1,12}`).
- Auditorías exactas **L2** (`|Orb| = |H:Stab|`) y **L3**
  (`w·k_B = |Orb|`, con `k_B = |H·B|`) True en todas las aristas de los
  10 subgrupos; `β_eq_poly=True` en todos; `β_sat=0` en los 10.
- **Veredicto:** `H_MECANISMO` predice **9/90**; la sonda verifica
  empíricamente los **9 que pasan** (incluidos los 3 candidatos extra) y
  que el control negativo falla con el mecanismo previsto. Los 81 subgrupos
  restantes no se enumeraron (no se abrió censo de 90): su fallo es la
  predicción del criterio, no una medición de esta ronda.

---

## 3. Límites y abierto

- La sonda `p=13` es quirúrgica sobre 10 subgrupos (9 `S₃`-invariantes +
  1 control negativo). No se ejecutó el censo de 90 ni se midieron los 81
  restantes; `9/90` se afirma como corte del criterio con los 9 que pasan
  verificados y el control negativo fallando.
- Clases R16 exactas de las 5 046 familias pesadas de `p=13` no calculadas
  (etiqueta sintética 68); los 3 bloques especiales y el regular no las
  contienen. Los tamaños de bloque reproducen el patrón `p=5,7`.
- `H_MECANISMO` es una regularidad medida en `p=3,5,7,13`; no se reclama
  teorema general para todo `(p,K,m)`.
- Fórmula general de `β` y de `s(p-1)` para todo primo impar: abierto.
- Generalización `m ≥ 4` y predicción `H_ANOMALIA_DIVIDE_M` (`q|m`):
  abierta, no ejecutada.
- En `p=5`, las 72 clases usan la firma R16 validada en p=3; no se ejecutó
  backtracking de isomorfismo exacto sobre tablas grandes (límite heredado).
- La clave de `closure_sig_fast13_stream.cpp` se fijó en `uint16_t`. La
  corrida completa de los 11 265 reps no pesados con `uint16_t` reproduce
  exactamente las mismas 68 clases y las mismas firmas que la corrida previa
  (0 diferencias en las 11 265 firmas): el truncado `uint8_t` no alteró las
  clases ni `block_of` en `p=13`.

---

## 4. Reproducción

```bash
# Sonda p=13 (requiere numpy; ~8-12 s)
python3 -B sonda_p13.py                     # resultado_sonda_p13.json
python3.12 -B -m unittest test_ronda28.py -v # 5 tests, RC 0

# Reconstrucción completa desde formas (opcional)
g++ -O3 -std=c++17 genforms_p13.cpp -o genforms_p13 && ./genforms_p13 > p13_forms.txt
python3 -B prep_p13_orbits.py               # p13_colperm_reps.txt, map, forms_indexed
python3 -B split_heavy.py                   # p13_nonsig_reps.txt, heavy_reps.json
g++ -O3 -march=native -std=c++17 -pthread closure_sig_fast13_stream.cpp -o closure_sig_fast13_stream
./closure_sig_fast13_stream 13 3 p13_nonsig_reps.txt p13_nonsig_sig.txt 8
python3 -B build_cid_acts.py                # cid, act1, act2
g++ -O3 -march=native -std=c++17 -pthread p13_build_blocks.cpp -o p13_build_blocks
./p13_build_blocks 6                        # p13_block_of.bin, p13_blocks.txt
python3 -B check_blocks.py                  # equivariancia, S3, bloques especiales
shasum -a 256 -c MANIFEST.sha256
```

Datos del cierre (incluidos en esta carpeta): `p13_forms_indexed.txt`,
`p13_colperm_map.json`, `p13_nonsig_reps.txt`, `p13_nonsig_sig_all.txt`,
`p13_heavy_reps.json`, `p13_cid.bin`, `p13_act1.bin`, `p13_act2.bin`,
`p13_block_of.bin`, `resultado_sonda_p13.json`, `salida_sonda_p13.txt`,
`resultado_mecanismo_r27.json`.
