# `geometria-modulos-r22-r25` v1.0.0 — R22 a R25 corregidas

## Publicado / cerrado

- **R22 (R5/Z27):** 445 HNF, 64 clases exactas, 324 bloques; geometría
  rectangular `K_(b,o)` con peso constante para los grupos simétricos `S^3`.
- **R23:** normalidad `Perm(3)` y censo exhaustivo de 30 subgrupos de
  `P(U_9^3)=C_2^2×C_3^2`; 12/30 pasan y coinciden con `H2 ∈ {1,C2^2}`;
  preregistro de `(5,2,3)`.
- **R24 corregida (d=5; (5,2,3) sobre Z/125):** 2607 HNF, 775 saturadas;
  72 clases R16 por firma; 2186 bloques; censo 120 con 24/120 pasando
  (`H4 ∈ {1, C2^2=2G, C4^2}`, `H5` arbitrario) y 96/120 fallando; en
  saturadas `beta=0` y patrón consistente.
- **R25 corregida:** `rect∧wc ⇔ H_{p'}` característico de la parte mansa;
  R5/Z27 12/30 y (5,2,3) 24/120.

## Errata

La R24 antigua (`d=3`) y la R25 antigua (`G⊆D`, diagonales) quedan
**invalidadas** y no deben citarse. Detalle y evidencia:
`rondas/r24/RECONCILIACION_R24_R25.md`.

## Abierto (no reclamado como cerrado)

- Fórmula de `β` para los 24 grupos que pasan `rect∧wc` en `(5,2,3)`.
- Backtracking exacto de isomorfismo en p=5 sobre `P5F071` (límite
  declarado).
- Siguiente falsador `(7,2,3)` / `(5,3,3)`; no se reclama teorema general.

## Verificación

- `python3.12 -B verificar_paquete.py` → `PAQUETE_OK` (4 manifiestos, tests
  R22–R25, verificador R25).
- `cd rondas/r25 && python3.12 -B reproducir_censo120.py` → `CENSO120_OK`
  (recomputa los 120 grupos, ~30 s).
- Licencia dual: código GPL-3.0-or-later (`LICENSE`); notas, actas, JSON y
  manifiestos CC BY 4.0 (`LICENSE-CC-BY-4.0.txt`).
