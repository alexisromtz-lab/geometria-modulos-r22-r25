# NOTA H — Ronda 25 corregida

Fecha: 2026-12-22
Tema: criterio característico de la parte mansa en R5/Z27 y `(5,2,3)`;

**Errata obligatoria:** la R25 anterior (`G ⊆ D`, diagonales) queda
invalidada. Re-analizaba el JSON de la R24 antigua que llamó
`close_record(RING, M=3, phis)` con `d=3`; la dimensión correcta del modelo
R5 es `d=5` (R16 la usa y reproduce las 64 clases selladas de p=3). R25
antigua no debe citarse.

## 1. Criterio medido

En los dos censos exhaustivos medidos:

> `rect ∧ wc  ⇔  H_{p'} es subgrupo característico de la parte mansa
> P(C_{p'}^3)`, con la parte Bockstein `H_p` arbitraria.

### R24 corregida (`(5,2,3)` sobre `Z/125`, `d=5`)

- Universo 2607 HNF, 775 saturadas; 72 clases R16 por firma
  `(n_modules, iso_sig_fixed)`; 2186 bloques R16.
- `P(U_25^3) = C4^2 × C5^2`; 15 subgrupos de `C4^2` × 8 de `C5^2` = **120**.
- Pasan `rect∧wc`: **24/120**; fallan **96/120**.
- Condición exacta: `H4 ∈ {1, C2^2 = 2G, C4^2 = G}` (los 3 subgrupos
  característicos de `C4^2`, verificados con las 96 matrices de `GL_2(Z/4)`),
  con `H5` arbitrario entre los 8 subgrupos de `C5^2`.
- Órdenes de los 24 que pasan:
  `{1:1, 4:1, 16:1, 5:6, 20:6, 80:6, 25:1, 100:1, 400:1}`.
- Universo 2607 y saturado 775 coinciden en `rect∧wc` en los 120 grupos;
  en las 775 saturadas `β=0` para todos los 120.

### R23 (`R5/Z27`, `d=5` de R16)

- `P(U_9^3) = C2^2 × C3^2`; 5 subgrupos de `C2^2` × 6 de `C3^2` = **30**.
- Pasan `rect∧wc`: **12/30**; coinciden exactamente con
  `H2 ∈ {1, C2^2}` (en `C2^2`, `2G=1`; característicos `{1,G}`),
  con `H3` arbitrario.
- Fallan **18/30** (`H2` línea/orden 2, no característico).

### Lectura unificada

En ambos universos la propiedad depende sólo de que la componente mansa
(`p'=4` para p=5; `p'=2` para p=3) sea característica, y no de la componente
Bockstein (`p`); en `C4^2` aparece el caso intermedio `2G ≅ C2^2` que en
`C2^2` degenera a `1`. Es una regularidad medida en estos dos censos, no un
teorema general para todo `(p,K,m)`.

## 2. Reproducción

```bash
python3.12 -B verificar_corolario_mana.py    # ALL_CHECKS_PASSED
python3.12 -B -m unittest test_ronda25.py -v # 3 tests, RC 0
python3.12 -B reproducir_censo120.py         # CENSO120_OK (~recomputa 120)
(cd ../r24 && python3.12 -B -m unittest test_ronda24.py -v)
shasum -a 256 -c MANIFEST.sha256
```

`reproducir_censo120.py` rehace desde cero los 120 grupos a partir de las 72
clases R16 y las 2186 firmas de bloque de R24 corregida, y compara byte a
valor con `censo120_correcto.json`.

## 3. Límites

- Sólo se afirma R5/Z27 (30) y `(5,2,3)` (120); no se lanza `p=7` ni se
  generaliza.
- En p=5 las 72 clases usan la firma R16; la validación exacta contra 64
  clases de R16 es sobre p=3. El backtracking de isomorfismo exacto sobre
  `P5F071` (325 formas, hasta 2787 módulos) no se ejecutó en esta ronda.
- La R24 antigua (`nota_h_ronda24_heldout_p5_523`) queda cuarentenada como
  medición con `d=3`; no debe citarse.
