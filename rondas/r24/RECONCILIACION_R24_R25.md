# CONCILIACIÓN R24 ↔ R25 — BLOQUEO DE RELEASE

Fecha: 2026-12-22
Estado: **NO PUBLICAR** el `r25` actual ni el `r24` viejo
(`nota_h_ronda24_heldout_p5_523`) junto con este R24 sin corregir.

## Respuesta en una línea

**No usan el mismo objeto:** este R24 usa el cierre Howell en dimensión
`d=5` (`close_record(R, 5, phis)`), mientras que
`nota_h_ronda24_heldout_p5_523` —del que depende R25— llamó
`HP.close_record(RING, M, phis)` con la constante global `M=3` (dimensión
3) en vez de `d=5`. No es una convención distinta de `D`: es un bug de
dimensión en el R24 viejo, y R25 hereda su partición/bloques.

## Evidencia exacta

- Código viejo, `nota_h_ronda24_heldout_p5_523/sonda_h_ronda24.py:427`:
  `rec = HP.close_record(RING, M, phis)` con `P,K,M,Q = 5,2,3,25`
  (`M=3`) y `phis` de longitud 3; `close_record(R,d,phis)` espera `d=5`.
- Con el mismo módulo Python de referencia y el argumento correcto
  `close_record(R, 5, phis)`:
  - `H = diag(1,1,1)` → **`n_modules = 110`** (el viejo reportaba clase
    `R25F000`, `n=7`);
  - `H = diag(25,1,1)` → **`n_modules = 44`**;
  - `H = diag(1,1,5)` → **`n_modules = 62`**.
- Comparación de las 2607 formas entre ambos JSON: **1836/2607** tienen
  `n_modules` distinto; el viejo tiene **17 clases** y **1156 bloques**
  (`{1:992, ...}`), mientras el R24 con `d=5` tiene **72 clases** y
  **2186 bloques** (`{1:2079, 3:6, 4:96, 6:1, 24:3, 48:1}`).
- Por tanto el censo del R24 viejo (**6/120** pasan, diagonales
  `{(1,h,h)}`) y la equivalencia R25 `rect∧wc ⇔ G ⊆ D` son artefactos del
  cierre con `d=3`. Bajo el objeto correcto (`d=5`), el censo completo de
  los **120** subgrupos de `P(U_25^3)=C4^2×C5^2` da:

  > **24/120 pasan** `rect∧wc`; la condición exacta es
  > `H_4 ∈ {1, C2^2=2G, C4^2}` (subgrupo característico de `C4^2`)
  > **y `H_5` arbitrario** entre los 8 subgrupos de `C5^2`
  > (`1`, 6 líneas de orden 5, `C5^2`).

  - Órdenes de los 24 que pasan:
    `{1:1, 4:1, 16:1, 5:6, 20:6, 80:6, 25:1, 100:1, 400:1}`.
  - Los 96 restantes fallan (`H_4` no característico: 3 líneas `C2`,
    6 líneas `C4`, 3 `C4xC2`, para cualquiera de los 8 `H_5`).
  - Universo 2607 y saturado 775 coinciden en los 120 casos
    (`rect∧wc` igual); en las 775 saturadas `beta=0` para todos.
  - Datos reproducibles en `censo120_correcto.json` (cálculo directo con
    las 72 clases/2186 bloques y la tabla de acciones de 400 reps).

## Implicación para el release R22–R25

1. `nota_h_ronda24_heldout_p5_523` queda **cuarentenado** como medición
   errónea (`d=3`); no debe entrar como R24 ni citarse como 17 clases/1156
   bloques.
2. `nota_h_ronda25_criterio_diagonal_p5` queda **inválido** porque sólo
   re-analiza el JSON erróneo; debe retirarse o sustituirse por la
   formulación correcta de arriba.
3. El R24 correcto es
   `nota_h_ronda24_frontera_mansa_p5` (este paquete), con la declaración
   explícita de que en `p=5` las 72 clases usan firma R16
   `(n_modules, iso_sig_fixed)` sin backtracking exacto sobre `P5F071`
   (325 formas, hasta 2787 módulos); eso no bloquea publicar.
4. Antes de congelar: actualizar README/zenodo/RELEASE_NOTES/PROVENANCE y
   `verificar_paquete.py` para reflejar R24 correcto + censo 120 correcto
   (24/120) y eliminar/corregir R25; re-sellar todos los `MANIFEST.sha256`.
5. Licencia solicitada: código (`closure_sig_p5.cpp`, probes, tests)
   **GPL-3.0-or-later**; nota, JSON y manifiesto **CC-BY-4.0** (textos
   adjuntos en este paquete: `LICENSE`, `LICENSE-CC-BY-4.0.txt`).

No se abre `p=7` ni el backtracking de `P5F071` en esta conciliación.
