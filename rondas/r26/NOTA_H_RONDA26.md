# NOTA H — Ronda 26 (corregida): borde `p=2`, anillo `Z/8` (`e=3`) y conciliación del artefacto `e=2`

**Fecha:** 2026-12-22 (corrección); 2026-12-28 (conciliación en v1.1.0)
**Estado:** `H_R26_BORDE_P2` queda **SOSTENIDA (5/5)** en el modelo correcto.
**Dependencias:** R18 (convención `Z/p^{K+1}`), R16 (clases/bloques), R22–R25.
**Entradas:** `(p,K,m)=(2,2,3)`, `q=p^K=4`, 129 formas HNF, 28 saturadas
`D_vis=(0,0,2)`.
**Script:** `sonda_r26_corregida.py`; `base_geometria.py`; `closure_sig.cpp`;
datos `resultado_r26_corregida.json`, `salida_r26_corregida.txt`,
`p2_forms_e2.txt`, `p2_forms_e3.txt`, `p2_sig_e2.txt`, `p2_sig_e3.txt`.
**Pruebas:** `test_r26_corregida.py` (6 tests, RC 0).

---

## 0. Conciliación de la discrepancia R26

La nota anterior `NOTA_R26_ANTERIOR_SUPERADA.md` (`nota R26` del 2026-12-22,
`investigacion-geometria-modulos-r26-p2`) declaraba **falsada**
`H_R26_BORDE_P2` con **1/5** y pesos mixtos `{1,2}`, `{1,4}`, `{1,2,4}` en
`Z/4`. Esa medición es el **artefacto `e=2`**: invocó `closure_sig` con
`e=2` (anillo `Z/4`) en vez de la convención R18 `e=K+1=3` (anillo
`Z/8`), que es parte de la definición del modelo (`R6Z = ZMod(2,3) = Z/8`,
`level=q=4`).

| modelo | anillo | clases R16 | bloques | bloques sat. | pasan `rect∧wc` (129) | pasan (28) |
|---|---|---:|---:|---:|---:|---:|
| **`e=3` correcto** | `Z/8` (`R6Z`) | 36 | 70 `{1:53,3:10,4:1,6:4,9:2}` | 16 | **5/5** | **5/5** |
| `e=2` artefacto | `Z/4` | 6 | 6 `{1:1,5:1,11:1,16:1,30:1,66:1}` | 2 | 1/5 | 1/5 |

- En `e=3` (correcto): `equivariancia_R16 = 1/1` en los 5 subgrupos,
  `beta=0`, `star_forest=True`, `all_complete_bipartite=True`,
  `all_weight_const=True`, `all_rectangular=True`, auditorías L2/L3/L4
  exactas y `beta_eq_poly` en todos los casos.
- En `e=2` (artefacto): sólo pasa el subgrupo trivial (`1`); las tres líneas
  `C2_line<1,3>`, `C2_line<3,1>`, `C2_line<3,3>` y `C2^2` fallan únicamente
  `weight_const` (`all_complete_bipartite=True`), con pesos mezclados
  `{1,2}`, `{1,4}`, `{1,2,4}`. Se reproduce exactamente el texto previo.
- **Lectura:** el `1/5` no era una falsación del modelo sino un error de
  implementación (anillo equivocado). En el modelo correcto `p=2` pasa
  `5/5`; en `p=2` la parte mansa `C_{p-1}=C_1` es trivial y **todos** los
  subgrupos de `P(U₄³)=C₂²` son trivialmente característicos/invariantes
  bajo `S₃` en la parte mansa; el criterio unificado de R25 no necesita
  excluir `p=2` en la convención R18. `H_MECANISMO` se enuncia para primos
  impares porque allí la parte mansa `(Z/(p-1))²` no es trivial.

**Nomenclatura:** en los datos sellados `p=3,5,7` y en la sonda `p=13`,
`all_complete_bipartite=True` en el 100% de los subgrupos; el campo
`all_rectangular` de los JSON es `cbp ∧ wc`. El único criterio que falla
es `all_weight_const`.

---

## 1. Lema R16 de bloques y pesos

Sea `G = P(U_{p²}³)` actuando sobre las formas y `H ≤ G`.

- **(L1) Equivariancia R16.** Todo `g ∈ G` permuta bloques; medido `1/1` en
  `p=2` (e=3 y e=2), `p=3`, `p=5`.
- **(L2) Órbitas y estabilizadores.** `|Orb_H(x)| = |H : Stab_H(x)|`.
- **(L3) Pesos de incidencia.** Con `k_B = |H·B|`,
  `w(B,O)·k_B = |O|`, i.e. `w = |H:Stab_H(x)| / k_B`. Si `H` fija el bloque
  (`k_B=1`), `w=|H:Stab|`; si permuta bloques, se divide por `k_B`.
- **(L4) `weight_const`.** Falla sii una componente mezcla cocientes
  distintos; en `e=3` no hay componentes mixtas; en `e=2` aparecen
  `{1,2}`, `{1,2,4}` y `{1,4}`.

---

## 2. Reproducción

```bash
g++ -O3 -std=c++17 -pthread closure_sig.cpp -o closure_sig
python3.12 -B sonda_r26_corregida.py
python3.12 -B -m unittest test_r26_corregida.py -v
shasum -a 256 -c MANIFEST.sha256
```

`resultado_r26_corregida.json` contiene ambos modelos (`e=3` y `e=2`),
auditorías por subgrupo y la reconciliación.
