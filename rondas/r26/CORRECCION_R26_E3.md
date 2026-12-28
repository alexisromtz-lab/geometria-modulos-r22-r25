# Corrección R26 — el borde `p=2` no se falsa: el anillo es `Z/8` (`e=3`)

**Fecha:** 2026-12-22
**Estado:** corrección de implementación; `H_R26_BORDE_P2` queda **SOSTENIDA (5/5)** en el modelo correcto.
**Dependencias:** convención R18 (`R6Z = ZMod(2,3) = Z/8`, `level = q = 4`), R16 (`R6Z`), R22–R25 corregidas.
**Entradas:** formas `(p,K,m)=(2,2,3)`, 129 HNF, 28 saturadas `D_vis=(0,0,2)`.

## 0. Resultado en una línea

La falsación R26 (`1/5`) vino de invocar `closure_sig` con `e=2` (`N=4`, anillo `Z/4`) en vez de `e=K+1=3` (`N=8`, anillo `Z/8`). Con `e=3`, las clases R16 son **36** (no 6), los bloques **70** (no 6), y **5/5** subgrupos pasan `rect ∧ wc` en las 129 formas y en las 28 saturadas. La predicción preregistrada `5/5` se cumple.

## 1. Evidencia dura

| modelo | anillo | clases R16 | bloques | bloques saturados | pasan `rect∧wc` (129) | pasan (28) |
|---|---|---:|---:|---:|---:|---:|
| **e=3 correcto** | `Z/8` (`R6Z`) | 36 | 70 `{1:53,3:10,4:1,6:4,9:2}` | 16 | **5/5** | **5/5** |
| e=2 (R26 previo) | `Z/4` | 6 | 6 `{1:1,5:1,11:1,16:1,30:1,66:1}` | 2 | 1/5 | 1/5 |

En `e=3`: `equivariancia_R16 = 1/1` en los 5 subgrupos, `beta=0`, `star_forest=True`, `all_complete_bipartite=True`, `all_weight_const=True`, y `beta_eq_poly` en todos los casos.

En `e=2` se reproduce exactamente el artefacto sellado en R26: sólo pasa `1`; las tres líneas y `C2^2` fallan únicamente `wc`, con pesos mezclados `{1,2}`, `{1,4}`, `{1,2,4}`.

## 2. Lema R16 de bloques y pesos

Sea `G = P(U_{p^2}^3)` actuando sobre las formas, y `H ≤ G`.

**(L1) Equivariancia R16.** Para todo `g ∈ G` y todo bloque `B`, `g(B)` es un bloque. Medido `1/1` en `p=2` (ambos modelos), `p=3`, `p=5`.

**(L2) Órbitas y estabilizadores.** Para toda forma `x`:
\[
|\mathrm{Orb}_H(x)| = |H : \mathrm{Stab}_H(x)|.
\]
Verificado en todas las aristas de los 5 subgrupos × 2 subconjuntos.

**(L3) Pesos de incidencia.** Sea `k_B = |H · B|` el tamaño de la órbita del bloque `B` bajo `H`. Si `O` es una órbita que toca `B`, entonces
\[
w(B,O)\,k_B = |O| = |H : \mathrm{Stab}_H(x)|,\qquad
w(B,O)=\frac{|H:\mathrm{Stab}_H(x)|}{k_B}.
\]
En particular:
- si `H` fija el bloque (`k_B=1`), `w = |H:\mathrm{Stab}_H(x)|` (caso `e=2`, donde los bloques son fijos);
- si `H` permute bloques (`k_B>1`), el cociente se divide por `k_B` (caso `e=3`, con `k_B ∈ {1,2,4}`).

**(L4) `weight_const`.** Una componente `K_(b,o)` tiene peso constante si y sólo si todas sus aristas comparten el cociente `|H:\mathrm{Stab}_H(x)| / k_B`. La auditoría `resultado_r26_corregida.json` verifica L1–L3 en todas las aristas y confirma que en `e=3` no hay ninguna componente mixta, mientras que en `e=2` las componentes mixtas tienen exactamente los cocientes `{1,2}`, `{1,2,4}` y `{1,4}`.

## 3. Lectura

- La hipótesis auxiliar `H_SEPARACION_RECT_PESOS` describía correctamente el mecanismo de pesos en el modelo equivocado, pero **ya no hace falta como falsador**: en el modelo correcto (`Z/8`) la constancia de pesos se sostiene.
- El criterio unificado `rect∧wc ⇔ H_{p'}` característico de la parte mansa **no necesita excluir `p=2`** en el modelo R18: en `p=2` la parte mansa es trivial, por lo que todos los subgrupos pasan.
- La convención de anillo `Z/p^{K+1}` es parte de la definición del modelo; mezclarla con el nivel `q=p^K` es un error de implementación que hay que evitar en R27.

## 4. Reproducción

```bash
cd /Users/marlene/lanzamiento-corpus/investigacion-geometria-modulos-r26-correccion
g++ -O3 -march=native -std=c++17 -pthread closure_sig.cpp -o closure_sig
python3.12 -B sonda_r26_corregida.py
python3.12 -B -m unittest test_r26_corregida.py -v
```
