# Reporte de cierre — Ronda 27 (subtabla 4×5, p=7)

**Actividad:** proyección de R25B (p=5) a p=7 mediante la subtabla
**4×5** y desglose canónico `β = Σ_c β_c + gluing`, con las tres hipótesis
planteadas (`H_PESO_NO_UNIVERSAL`, `H_MAYER_VIETORIS_PEQUEÑA`,
`H_RAZON_COPIAS`).

**Carpeta:** `/Users/marlene/archivo-frio/nota_h_ronda27_subtabla_p7/`
**Estado:** cerrada, reproducible, con pruebas y sellos. R25B y
`cruce_puentes` intactos (manifiestos verificados).

---

## 1. Veredicto de las tres hipótesis

| Hipótesis | Veredicto | Evidencia |
|---|---|---|
| `H_PESO_NO_UNIVERSAL` (el `1/6` se parte en p=7) | **Confirmada (falsifica 1/6 y las 3 candidatas)** | rango-1 exacto en 20/20 celdas, pero con `w(C2²)=1/5`, `w(C3²)=1/15`, `w(C6²)=0`; ninguna de `1/8, 1/6, 1/10` aparece |
| `H_MAYER_VIETORIS_PEQUEÑA` (`clase pequeña + pegado = 0`) | **Confirmada, sin falsador** | `ΔP7F016 + Δgluing = +20/−20, +30/−30, +10/−10, +15/−15` (residuo 0 en las 3 órbitas y en `C2²`, `C3²`; vacuo en `C6²`) |
| `H_RAZON_COPIAS` (`2:3` → función de p) | **Resuelta: dicotomía especial / no-especial** | `β_unip = 360:540:540 = 2:3:3`; especial y armónica comparten `|Stab|=C2` y órbita 3, pero difieren; equianharmónica (`C3`, órbita 2) iguala a armónica |

La razón `2:3` nace del número de copias de componentes
`K_{7,6}` (10 vs 15) y `K_{6,6}` (2 vs 3); no depende de `|Stab|` ni del
tamaño de órbita.

---

## 2. Tabla 4×5 (β; Σβ_c, gluing)

`β_mansa = {1:0, C2²:180, C3²:120, C6²:0}`;
`β_unip = {1:0, esp:360, arm:540, equi:540, C7²:540}`.

| H4 \ H5 | 1 | especial | armónica | equianharmónica | C7² |
|---|---:|---:|---:|---:|---:|
| `1` | 0 (0,0) | 360 (350,10) | 540 (525,15) | 540 (525,15) | 540 (525,15) |
| `C2²` | 180 (120,60) | 252 (212,40) | 288 (258,30) | 288 (258,30) | 288 (258,30) |
| `C3²` | 120 (90,30) | 144 (124,20) | 156 (141,15) | 156 (141,15) | 156 (141,15) |
| `C6²` | 0 (0,0) | 0 (0,0) | 0 (0,0) | 0 (0,0) | 0 (0,0) |

Clases activas: sólo **P7F016** (pequeña) y **P7F024** (grande) más pegado.
Pesos por clase (idénticos en las 4 órbitas de `H5`):
`C2² → (2/5, 6/25, −2)`; `C3² → (1/5, 2/25, −1)`; `C6² → 0`.

Identidad exacta verificada en p=5 y p=7 (`|H4|` = orden de `H4`):
`w_024 = w_global·(p−1)/(p−2)`,
`w_016 = w_global·√|H4|`,
`w_glue = −w_global·√|H4|·(p−2)`.

---

## 3. Ley de familia encontrada (p=5 y p=7 → pre-registro p=11,13)

En `H4=1`, con multiplicador `2` para la órbita especial y `3` para las
no-especiales (armónica, equianharmónica):

| pieza | componentes | especial | no-especial |
|---|---|---:|---:|
| grande | `K_{p,p−1}`, `β=(p−1)(p−2)` | `2(p−1)(p−2)²` | `3(p−1)(p−2)²` |
| pequeña | `K_{p−1,p−1}`, `β=(p−2)²` | `2(p−2)²` | `3(p−2)²` |
| pegado | — | `2(p−2)` | `3(p−2)` |
| **`β_unip`** | — | **`2(p−1)²(p−2)`** | **`3(p−1)²(p−2)`** |

Masas relativas universales en p:
`grande (p−2)/(p−1)`, `pequeña (p−2)/(p−1)²`, `pegado 1/(p−1)²`
(p=5: `3/4, 3/16, 1/16`; p=7: `5/6, 5/36, 1/36`).

**Proyección p=11** (primera órbita genérica; sin equianharmónica):
`β_unip = 1800` (especial) y `2700` (armónica y genérica). Si la genérica
también da `3·(p−2)(p−1)²`, el multiplicador `3` es “no-especial”; si no,
p=11 rompe la ley de dos valores. `p=13`: `3168` vs `4752`.

---

## 4. Validación e integridad

- Universo `(7,2,3)`: **9009 formas**, **1623 reps**, **69 clases**
  (68 exactas + `P7F000` pesada sintética), **7880 bloques** con tamaños
  `{1:7689, 3:6, 6:181, 36:3, 108:1}` (idéntico al sello R26).
- `rect∧wc = True`, identidad de pegado y rango-1 exacto en **20/20**
  celdas; simetría intra-órbita comprobada.
- **Integridad de firmas:** el `closure_sig` de `r27-p7` usaba `Key`
  `uint8_t`, lo que corrompe p=7 (`p7_reps_sig.txt`/`p7_forms_sig.txt`:
  sólo 10 clases). La versión correcta es `uint16_t`
  (`r26-p7-sonda/closure_sig_p7.cpp`; aquí `closure_sig_fast5_u16.cpp`),
  validada contra los 72 sellos de p=5 y `nonheavy_sig.txt`.
- Sector pesado: 435 reps `CUT` (2467 formas) son bloques singleton
  (`β_c=0`); su etiqueta sintética no cambia `Σβ_c`, `gluing` ni las clases
  activas. La corrida pesada exacta quedó detenida; `p7_heavy_reps.txt`
  queda para reanudar si se desea.
- `p=3` es borde degenerado (invierte la desigualdad 24 vs 12) y queda
  excluido de la ley (`p ≥ 5`).

---

## 5. Archivos entregables

- `NOTA_R27_SUBTABLA.md` — nota técnica completa.
- `REPORTE_CIERRE_R27.md` — este reporte.
- `resultado_r27_subtabla.json` — resultados completos.
- `salida_r27_subtabla.txt` — salida legible.
- `sonda_r27_subtabla.py` — pipeline reproducible.
- `test_r27_subtabla.py` — 10 pruebas (todas en verde).
- `closure_sig_fast5_u16.cpp`, `p7_heavy_reps.txt` — firma pesada opcional.
- `MANIFEST.sha256` — sellos de todos los archivos.

Reproducción:
```bash
cd /Users/marlene/archivo-frio/nota_h_ronda27_subtabla_p7
python3.12 -B sonda_r27_subtabla.py --condicional
python3.12 -B -m unittest test_r27_subtabla.py -v
shasum -a 256 -c MANIFEST.sha256
```

**Siguiente paso natural (no ejecutado):** cortar p=11 con la subtabla
característica `H4 ∈ {1, C2², C5², C10²}` × `{1, especial, armónica,
genérica, C11²}` para (i) contrastar la ley de familia con una órbita
genérica y (ii) obtener el segundo punto de `w(C2²)` y el primero de
`w(C5²)`.
