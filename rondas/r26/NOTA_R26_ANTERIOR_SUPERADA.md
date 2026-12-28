> **NOTA SUPERADA — ARTEFACTO `e=2` (`Z/4`).** Este texto declaraba falsada
> `H_R26_BORDE_P2` con 1/5 y pesos `{1,2}`, `{1,4}`, `{1,2,4}`. Esos números se
> reprodujeron al invocar `closure_sig` con `e=2` (anillo `Z/4`) en vez de la
> convención R18 `e=K+1=3` (`Z/8`). En el modelo correcto `e=3` el borde pasa
> **5/5**. Ver la nota autoritativa `NOTA_H_RONDA26.md` y `CORRECCION_R26_E3.md`.

# Nota R26 — borde `p=2`: `(p,K,m)=(2,2,3)` sobre `Z/4`, `d=5`

**Fecha:** 2026-12-22
**Estado:** hipótesis **preregistrada y FALSADA**; resultado sellado localmente.
**Preregistro:** `PRERREGISTRO_R26.md` (sha256 en `resultado_r26_p2.json`).
**Dependencias:** R22–R25 corregidas (`geometria-modulos-r22-r25`, DOI `10.5281/zenodo.25541118`); censo de formas R18.

## 0. Resultado en una línea

En `(2,2,3)` sobre `Z/4`, `P(U_4^3)=C_2^2` tiene 5 subgrupos; **sólo 1/5 pasa `rect∧wc`** (el trivial), no 5/5 como predecía `H_R26_BORDE_P2`. La predicción queda **falsada** en este borde.

## 1. Universo y descriptivos

- `129` formas HNF (`Z/4`, `d=5`); `28` saturadas `D_vis=(0,0,2)`.
- **6 clases R16** con tamaños `{1:1, 5:1, 11:1, 16:1, 30:1, 66:1}`.
- **6 bloques R16** con los mismos tamaños; `2` bloques tocan el estrato saturado.
- Grupo proyectivo `P(U_4^3)=C_2^2` (4 elementos, núcleo proyectivo trivial).
- Equivariancia R16 `1/1` en los 5 subgrupos; `beta=0` y `beta_eq_poly=True` en todos los casos (129 y 28).
- `rect∧wc` coincide entre 129 y 28 en los 5 grupos.

| subgrupo | orden | rect 129 | wc 129 | rect 28 | wc 28 | star | `beta` |
|---|---:|---|---|---|---|---|---:|
| `1` | 1 | True | True | True | True | True | 0 |
| `C2_line<1,3>` | 2 | False | False | False | False | True | 0 |
| `C2_line<3,1>` | 2 | False | False | False | False | True | 0 |
| `C2_line<3,3>` | 2 | False | False | False | False | True | 0 |
| `C2^2` | 4 | False | False | False | False | True | 0 |

## 2. Mecanismo de la falsación

En los 4 subgrupos no triviales **`all_complete_bipartite=True` y `star_forest=True`**; todas las componentes son estrellas `K_{1,o}`. Lo que falla es únicamente **`all_weight_const=False`**: dentro de una misma componente estrella conviven pesos distintos (`1`, `2`, `4`):

- `C2_line<1,3>` (129): `K_1_26_w_mixed`, `K_1_58_w_mixed`, `K_1_3_w_mixed`, `K_1_7_w_mixed`; `edge_weights={1:93, 2:18}`.
- `C2_line<1,3>` (28): `K_1_20_w_mixed` y `K_1_2_w_2`.
- `C2^2` (129): `K_1_54_w_mixed`, `K_1_24_w_mixed`, `K_1_2_w_mixed`, `K_1_5_w_mixed`; `edge_weights={1:79, 2:21, 4:2}`.

Interpretación: en `p=2`, la parte mansa `C_{p-1}=C_1` es trivial y todo `U_4 ≅ C_2` es Bockstein. El criterio “`H_{p'}` característico de la parte mansa con `H_p` arbitraria” **no se sostiene** en este borde; en `p=2` el Bockstein por sí solo rompe la constancia de pesos. La regularidad medida en `p=3` y `p=5` no se extiende sin una condición adicional (p. ej. `p` impar / parte mansa no trivial, o una hipótesis específica sobre pesos).

**No invalida** R23–R25: acota su alcance y muestra que la ley debe llevar una hipótesis de borde; `p=2` debe figurar como excepción explícita si se enuncia para primos.

## 3. Reproducción

```bash
cd /Users/marlene/lanzamiento-corpus/investigacion-geometria-modulos-r26-p2
g++ -O3 -std=c++17 -pthread closure_sig.cpp -o closure_sig
python3.12 -B generar_clases_p2.py   # ~0.9 s
python3.12 -B sonda_r26_p2.py        # ~0.9 s
python3.12 -B -m unittest test_r26_p2.py -v
shasum -a 256 -c MANIFEST.sha256
```

## 4. Siguiente dirección

La hipótesis siguiente está en `HIPOTESIS_R27_PROGRESION_PRIMOS.md`: subir a `(7,2,3)` (primo impar, parte mansa `C6^2` no degenerada) con predicción exacta **40/300** si la ley se sostiene para primos impares, y **excluir explícitamente `p=2`**. No se ejecuta `p=7` en esta ronda.
