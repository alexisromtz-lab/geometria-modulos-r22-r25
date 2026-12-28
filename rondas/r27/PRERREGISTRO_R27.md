# Preregistro R27 — sonda `(p,K,m)=(7,2,3)` sobre `Z/49`, anillo `Z/343`

**Fecha:** 2026-12-22
**Estado:** preregistrado **antes** de correr la sonda de los 7 subgrupos puros en `(7,2,3)`.
**Corrección de premisa:** la falsación R26 en `p=2` fue un artefacto de `e=2` (anillo `Z/4`); con la convención R18 (`e=K+1=3`, anillo `Z/8`) el borde `p=2` pasa **5/5** (`../investigacion-geometria-modulos-r26-correccion/`). Por tanto R27 **no excluye `p=2`**; sube a un primo impar con parte mansa `C6^2` no degenerada.
**Dependencias:** R18 (anillo `Z/p^{K+1}`), R16 (clases/bloques), R22–R25 corregidas, R26 corregida.

## 0. Universo y modelo

- `(p,K,m)=(7,2,3)`, `q=p^K=49`, anillo subyacente `Z/p^{K+1}=Z/343` (`e=3`), `d=5`.
- Universo: `9009` formas HNF (`(1+7+49)(1+7+49)?` ya canonizado; candidatas triangulares `419 121`).
- Órbitas de permutación de columnas: `1623` representantes (`{1:9, 2:9, 3:216, 6:1389}`).
- Estrato saturado `D_vis=(0,0,2)`: `2793` formas (de las `9009`).
- Grupo proyectivo: `P(U_49^3) = U_49^2 ≅ C_6^2 × C_7^2` (`1764` elementos).
- Parte mansa: `C_6^2 = C_2^2 × C_3^2`; parte Bockstein: `C_7^2`.

## 1. Sonda preregistrada (7 subgrupos puros de `C_6^2`)

Se corren primero **4 características + 3 líneas representativas** de `C_6^2` (sin parte Bockstein `C_7^2`):

- características: `1` (orden 1), `C_2^2 = 3G` (orden 4), `C_3^2 = 2G` (orden 9), `C_6^2 = G` (orden 36);
- líneas representativas: `L_{C2} = <(3,0)>` (orden 2), `L_{C3} = <(2,0)>` (orden 3), `L_{C6} = <(1,0)>` (orden 6).

### Predicciones separadas (`rect` y `weight_const`, no sólo `rect∧wc`)

Para cada subgrupo `H`, en el universo `9009` y en el saturado `2793`:

1. **`equivariancia_R16 = 1/1`** en los 7 subgrupos.
2. **`all_complete_bipartite = True`** en los 7 subgrupos (también en el saturado).
3. **`all_weight_const`** (y por tanto `all_rectangular`) pasa **exactamente** en las 4 características y falla en las 3 líneas: **4/7 pasan, 3/7 fallan**.
   - Predicción discriminante: si sólo pasaran los extremos `{1, G}` daría `2/7`; si pasaran todas las líneas daría `7/7`. El preregistro apuesta `4/7`.
4. **Leyes de estabilizadores (L2/L3):** en todas las aristas,
   `|Orb_H(x)| = |H:Stab_H(x)|` y `w(B,O) = |H:Stab_H(x)| / k_B`, con `k_B=|H·B|`.
5. **Pesos:** no pueden aparecer pesos `4` ni `{1,2,4}` mezclados, porque `|U_49|=42` no tiene elementos de orden 4. En una línea `C_2` los pesos mezclados (si los hay) pertenecen a `{1,2}`; en `C_3` a `{1,3}`; en `C_6` a `{1,2,3,6}`.
6. **Consistencia universo/saturado:** el patrón `rect∧wc` coincide entre `9009` y `2793` en los 7 subgrupos.

### Medidas exploratorias (no preregistradas)

`beta`, `star_forest`, tipos de componente, distribuciones de órbitas y `n_modules` de las clases R16. No se reclama teorema general para todo `(p,K,m)`.

## 2. Censo completo (después de la sonda)

`P(C_6^3) = C_6^2` tiene `30` subgrupos; `P(C_7^3) = C_7^2` tiene `10`; total `300` subgrupos de `P(U_49^3)`.

**Predicción principal del censo (corregida y separada):** pasan `rect∧wc` exactamente los subgrupos cuya proyección mansa a `C_6^2` es característica (`4` opciones) con parte Bockstein `H_7 ≤ C_7^2` arbitraria (`10` opciones): **40/300**; fallan **260/300**. Se medirán por separado `all_complete_bipartite` y `all_weight_const`; la predicción de `all_complete_bipartite` es `True` en los 300 (a verificar; no se usa como criterio de falsación principal). El censo no se ejecuta en esta ronda.

## 3. Falsadores de la sonda

1. Cualquier subgrupo con `equivariancia_R16 ≠ 1/1`.
2. Cualquier subgrupo con `all_complete_bipartite=False` (falsaría la predicción 2).
3. Cualquier característica de `C_6^2` que falle `all_weight_const` o cualquier línea que pase `all_weight_const`.
4. Cualquier arista que viole `L2` o `L3`, o un peso `4` / mezcla `{1,2,4}`.
5. Inconsistencia entre universo `9009` y saturado `2793` en `rect∧wc`.

## 4. Límites declarados

- Las clases R16 se definen por la firma exacta `(n_modules, iso_sig)` calculada con el generador C++ de cierre de submódulos; igual que en p=5, no se ejecuta backtracking de isomorfismo exacto sobre tablas grandes.
- La generación de clases usa el cio HNF modular exacto sobre `Z/343` (corrige el desbordamiento `int64` del HNF entero en formas pesadas) y se expande desde los 1623 representantes de permutación de columnas.
- La sonda es exacta en los 7 subgrupos indicados; no generaliza a los 300 ni a otros primos.
