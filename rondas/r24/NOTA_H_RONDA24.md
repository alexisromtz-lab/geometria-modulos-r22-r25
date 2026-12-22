# NOTA H — Ronda 24

Fecha: 2026-12-22
Tema: frontera mansa en `(p,K,m)=(5,2,3)`, clases R16 de `p=5`, bloques y
censo de subgrupos puros de `P(C4^3) = C4^2`, con testigos Bockstein.

Dependencias: Rondas 23, 22, 16.
Script: `sonda_h_ronda24.py` (`python3.12 -B`, int/Fraction, cero floats
en invariantes algebraicos).
Entrada de clases: `clases_r16_2607.json` (72 clases R16, 2607 formas).
Generador C++ de clases: `closure_sig_p5.cpp`.
Datos: `resultado_h_ronda24.json`.
Pruebas: `test_ronda24.py` (8 tests, RC 0, 1.6 s).
Sellado durable: `MANIFEST.sha256` + `ORIGEN_RONDA24.txt`.

---

## 0. Resumen de cierre

- Universo `(5,2,3)` sobre `R5/Z125`: **2607 HNF**, **72 clases R16**,
  **2186 bloques R16**, **775 formas saturadas** `D_vis=(0,0,2)`.
- La diagonal `Delta(U_25)` actúa trivialmente sobre las 2607 formas; el
  grupo proyectivo `P(U_25^3) = U_25^2` tiene orden **400** y núcleo
  proyectivo trivial. La firma de bloques sobre los 400 representantes
  proyectivos equivale a la firma sobre las `20^3 = 8000` triplas.
- Tamaños de bloque: `{1:2079, 3:6, 4:96, 6:1, 24:3, 48:1}`; el estrato
  saturado corta **703 bloques**.
- **Hallazgo de frontera:** en los 15 subgrupos de `P(C4^3)=C4^2`,
  `rect + wc` pasa exactamente en
  `{1, C2^2 = 2G, C4^2}`, que son los **subgrupos característicos** de
  `C4^2` (verificado con las 96 matrices de `GL_2(Z/4)`), y falla en los
  12 restantes: 3 líneas `C2`, 6 líneas `C4` y 3 subgrupos `C4xC2`.
- Esto refina la lectura de R23 (“trivial o lleno”): en `C4^2` aparece un
  tercer subgrupo que pasa, `C2^2 = 2G`, que es el subgrupo de 2-torsión
  completo. El criterio medido es “subgrupo característico de la parte
  mansa”, no sólo los extremos.
- **Independencia respecto de la parte Bockstein:** en los 6 testigos con
  `H_5` no trivial (`P(C5^3)` puro, cuatro productos `S x C5^2` y el grupo
  completo `P(U_25^3)`), `rect + wc` coincide siempre con el del subgrupo
  puro de la misma proyección mansa, tanto en 2607 como en 775 saturadas.
  No se halló falsador de independencia para `rect + wc`.
- `beta` **no** es independiente de la parte Bockstein: cambia en 5 de los
  6 testigos (por ejemplo, `P(C5^3)` puro tiene `beta=144` mientras su
  proyección mansa trivial tiene `beta=0`).
- En las 775 saturadas, `beta=0` para todos los grupos medidos y
  `rect + wc` coincide con el universo 2607 en los 21 grupos (15 puros +
  6 testigos); `equivariancia_R16 = 1/1` en todos ellos.

---

## 1. Clases R16 de `(5,2,3)` y bloques

### 1.1 Método y verificación

Las clases R16 de `p=5` se definen por la firma `(n_modules, iso_sig_fixed)`
del cierre de submódulos de Howell, igual que R16. Para hacer viable el
cálculo se implementó en C++ exacto el mismo `FastModuleOps` (HNF entera,
suma, intersección por módulo dual, multiplicación por `pi=p` y `pi`-acción)
con acumulación de los descriptores de `iso_sig_fixed` durante el cierre:

- `prueba_p3`: sobre las **445** formas de `(3,2,3)` el solver C++ agrupó
  las formas en **exactamente las 64 clases R16** ya selladas, con los
  mismos tamaños de clase `{6:20, 3:14, 1:9, 12:7, 18:5, 9:5, 2:2, 24:1,
  27:1}` y sin separar ni mezclar ninguna clase. Tiempo: ~5.4 s con 8 hilos.
- Para `p=5`, las 2607 formas se reducen primero a **505 órbitas** de
  permutación de columnas (la clase R16 es invariante por permutación de
  columnas: permuta los generadores `S_phi` y la HNF induce un automorfismo
  de las coordenadas `V`). El solver C++ calculó la firma de las 505
  representantes y éstas se agruparon en **72 clases**:
  `P5F000`…`P5F071`.
- La clase mayor es `P5F071` con `n_modules=2787`, 62 órbitas y **325
  formas** (análoga de la clase grande `R5F063` de `p=3`, que tenía 27
  formas y `n_modules=521`). Las demás clases tienen `n_modules <= 190`.
- Tamaños de clase (en formas): `{12:12, 3:10, 6:7, 1:6, 9:5, 48:5,
  36:4, 90:3, 180:3, 45:3, 18:2, 24:2, 60:2, 135:2, 150:1, 30:1, 15:1,
  13:1, 4:1, 325:1}` (suma 2607).

Límite epistémico declarado: en `p=3` la firma coincide exactamente con
las 64 clases refinadas por isomorfismo exacto (0 colisiones); en `p=5` se
define la clase por la firma R16 y no se re-ejecutó el backtracking exacto
de isomorfismo sobre tablas de hasta 2787 módulos. La partición de `p=3`
es la validación dura del criterio; si se exigiera una auditoría de
colisiones en `p=5`, quedaría como paso posterior (requiere materializar
tablas cuadráticas grandes).

### 1.2 Estrato saturado y bloques

- `D_vis` (cap `K=2`) en las 2607 formas:
  `(0,1,2):961, (0,0,2):775, (0,2,2):775, (1,2,2):63, (0,0,1):31,
  (0,0,0):1, (2,2,2):1`.
- Saturado `D_vis=(0,0,2)`: **775 formas**, que tocan **703 bloques**.
- Bloques R16 (firma de las 72 clases sobre los 400 representantes
  proyectivos): **2186 bloques**, tamaños
  `{1:2079, 3:6, 4:96, 6:1, 24:3, 48:1}`.
- `equivariancia_R16 = 1/1` (`tasa_ruptura = 0/|G|*2186`) para los 21
  grupos medidos; `beta = beta_poly` en todos los casos.

---

## 2. Censo de los 15 subgrupos puros de `P(C4^3) = C4^2`

`U_25 = C4 (mansa, <7>) x C5 (Bockstein, <6>)`. La parte mansa
`P(C4^3) = C4^2` tiene 15 subgrupos: 1 trivial, 3 líneas `C2`, 6 líneas
`C4`, 1 `C2^2`, 3 `C4xC2` y el total `C4^2`.

| tipo | nº | orden | beta (2607) | rect | wc | star (2607) | beta (775) | rect/wc (775) |
|---|---:|---:|---:|---|---|---|---:|---|
| `1` | 1 | 1 | 0 | True | True | True | 0 | True/True |
| `C2_line` | 3 | 2 | 96 | False | False | False | 0 | False/False |
| `C4_line` | 6 | 4 | 144 (3 líneas) / 160 (3 líneas) | False | False | False | 0 | False/False |
| `C2^2` | 1 | 4 | 48 | True | True | False | 0 | True/True |
| `C4xC2` | 3 | 8 | 48 | False | False | False | 0 | False/False |
| `C4^2` | 1 | 16 | 0 | True | True | True | 0 | True/True |

Observaciones exactas:

- Pasan `rect + wc`: `{1, C2^2, C4^2}` (3 de 15). Fallan 12 de 15.
- Los 3 subgrupos que pasan coinciden exactamente con los **subgrupos
  característicos** de `C4^2`: `0`, `2G ≅ C2^2` y `G=C4^2`. Se comprobó
  enumerando las **96** matrices invertibles de `GL_2(Z/4)` y viendo qué
  subgrupos quedan fijos conjuntamente.
- En particular, `C2^2` pasa con `beta=48` y `star_forest=False`: es un
  grafo rectangular no bosque de estrellas (`K_{b,o}` con `b,o>1`), por lo
  que “trivial o lleno” de R23 era insuficiente en `C4^2`; el criterio
  correcto medido es “característico en la parte mansa”.
- En el estrato saturado (775), los 15 grupos tienen `beta=0`; los que
  pasan `rect+wc` son los mismos `{1, C2^2, C4^2}`, y todos tienen
  `star_forest=True` en saturadas (la no-star de `C2^2` en 2607 se debe a
  componentes no saturadas).

---

## 3. Testigos con parte Bockstein `C5^2` no trivial

Se probaron 6 grupos con `H_5 ≠ 1`: `P(C5^3)` puro y los productos
`S x C5^2` para `S` en `{C2_line, C2^2, C4_line, C4xC2}`, más el grupo
completo `P(U25^3) = C4^2 x C5^2`.

| testigo | orden | proyección mansa | beta testigo | beta mansa pura | rect/wc testigo | rect/wc mansa pura |
|---|---:|---|---:|---:|---|---|
| `P(C5^3)` puro | 25 | `1` | 144 | 0 | True/True | True/True |
| `C2_line x C5^2` | 50 | `C2_line` | 160 | 96 | False/False | False/False |
| `C2^2 x C5^2` | 100 | `C2^2` | 72 | 48 | True/True | True/True |
| `C4_line x C5^2` | 100 | `C4_line` | 168 | 144 | False/False | False/False |
| `C4xC2 x C5^2` | 200 | `C4xC2` | 56 | 48 | False/False | False/False |
| `P(U25^3)` completo | 400 | `C4^2` | 0 | 0 | True/True | True/True |

- `rect + wc` coincide con el subgrupo puro de su proyección mansa en las
  2607 formas y en las 775 saturadas para los 6 testigos.
- No se encontró falsador de independencia de `rect + wc` respecto de la
  parte Bockstein `H_5`.
- `beta` sí cambia con `H_5` en 5 de los 6 testigos (en el grupo completo
  ambos beta son 0). Por tanto la independencia observada es de la
  propiedad `rect + wc`, no del invariante `beta` completo.
- En saturadas, los 6 testigos tienen `beta=0` y `rect/wc` igual que su
  proyección mansa; `star_forest=True` en todos los testigos saturados.

En síntesis: la frontera observada en `(5,2,3)` es
`H_{p-1}` característico en `P(C4^3)=C4^2` (con `rect+wc` independiente de
`H_p`); `C2^2=2G` es el caso intermedio que R23 no podía ver en `C2^2`
porque allí `2G=0`.

---

## 4. Actualización del contrato `h_gate_v1` (sólo diseño)

Con este held-out, el gate de `merge-lattice-governor` debe registrar,
además de `beta`, `rect`, `peso_constante`,
`fraccion_bloques_equivariantes`, `subgrupos_invariantes_roto`:

- `caracteristica_mansa`: booleano, si la proyección mansa del subgrupo es
  característica en el toro mansa (`C4^2` en `(5,2,3)`);
- `clasificacion` propuesta: `"star" | "rect_controlado" | "ruptura_grupo"`
  donde `"ruptura_grupo"` incluye `rect/wc=False` y
  `"rect_controlado"` incluye `rect/wc=True` con `beta>0`.
- El campo `beta` queda etiquetado como dependiente de `H_p` (no debe
  usarse solo para predecir rectangularidad en `p=5`).
No se modifica código de producto ni se crean commits en esta ronda.

---

## 5. Reproducción

```
g++ -O3 -march=native -std=c++17 -pthread closure_sig_p5.cpp -o closure_sig_p5
./closure_sig_p5 5 3 p5_colperm_reps.txt p5_reps_sig.txt 8
# (procedencia opcional) preparar_reps_p5.py reconstruye las 505 órbitas;
# construir_clases_r16_2607.py reconstruye clases_r16_2607.json
python3.12 -B construir_clases_r16_2607.py
python3.12 -B sonda_h_ronda24.py
python3.12 -B -m unittest test_ronda24.py -v
shasum -a 256 -c MANIFEST.sha256
```

Esta corrida: `sonda_h_ronda24.py` terminó en **36.8 s** (incluye
construcción de la tabla de acciones de 400×2607), 8 tests OK en 1.6 s,
RC 0. No se modificaron repositorios de producto.

---

## 6. Conexiones abiertas

- **Frontera característica:** confirmar si “subgrupo característico de la
  parte mansa” es una ley general para `(p,2,3)` o una regularidad de
  `p=3,5`. Falsador natural: `p=7` (`P(C6^3)`, 6-primaria) o cambiar `K`.
- **Colisiones de firma R16 en `p=5`:** auditoría exacta de isomorfismo
  para `P5F071` (`n=2787`, 325 formas) si se necesita elevar la firma a
  teorema; la validación actual es la partición exacta de `p=3`.
- **Anatomía de `P5F071` y de las 36/48 celdas críticas:** repetir la
  anatomía de celdas de R23 sobre las componentes no rectangulares de
  `C2_line` y `C4_line` en `p=5`.
- **`beta` y Bockstein:** clasificar cómo cambia `beta` al cruzar con
  `C5^2` (144 vs 0 en `P(C5^3)` puro); candidato a invariante del cociente
  Bockstein sobre la componente rectangular.
