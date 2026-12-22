# Acta de autoría y prioridad — R22 a R25 corregidas / `dictamen/1`

**Fecha de emisión:** 2026-12-22
**Autor:** Alexis Román (José Alexis Román Martínez)
**ORCID:** <https://orcid.org/0009-0001-9116-075X>
**Correo de registro:** <alexis_romtz@hotmail.com>
**GitHub:** <https://github.com/alexisromtz-lab>
**Repositorio de referencia:** <https://github.com/alexisromtz-lab/exact-lattice-quantiles> (MIT, DOI `10.5281/zenodo.24601553`)

Este acta deja rastro verificable del trabajo y de sus sellos. No es por sí
misma un DOI ni un depósito público; los sellos permiten comprobar que los
archivos citados existían con ese contenido en esta fecha. Esta edición forma
parte del repositorio público `geometria-modulos-r22-r25`; ver
`PROVENANCE.md` para la correspondencia con los manifiestos originales.

---

## 1. Obra registrada

| ronda | tema | resultado literal | sello original SHA-256 del `MANIFEST.sha256` |
|---|---|---|---|
| R22 | geometría rectangular holográfica (R5/Z27) | `N=427, E=358, rect=True, peso_constante=True, β=0`; familias `8/8`, `9/9`, `5/5` | `da7457bc883ce73eb5f8f822959b63ef16ff42880143dc8665161031cc8110ce` |
| R23 | `H_NORMALIDAD_PERM3` y anatomía de bloques R16 | `L0` y `P(C_2^3)×L0` rect; eje 2 rompe, eje 3 no; regla estricta NO adopta; censo 30: 12/30 pasan con `H2 ∈ {1,C2^2}`, `H3` arbitrario | `3a78fdd35469ff1673cc1462ce98fb2594c1bf9157222293556ebcfa755c3f39` |
| R24 corregida (`d=5`) | held-out `(5,2,3)`: clases R16 p=5, bloques, censo 120 | 2607 formas, 775 saturadas; **72 clases R16** por firma (validación exacta en p=3; en p=5 sin backtracking exacto, límite declarado); **2186 bloques**; **120 subgrupos → 24 pasan / 96 fallan**; condición `H4 ∈ {1,C2^2=2G,C4^2}` (característicos de `C4^2`), `H5` arbitrario; en 775 saturadas `β=0` para los 120 y patrón consistente | `3f89e7454d2dd671a18ce4ae5be846443c2767e2897c4dfc7b1a1fd2e0f1426f` |
| R25 corregida | corolario unificado R23 + R24 corregida | R5/Z27: 12/30 pasan (`H2` característico de `C2^2`, `H3` arbitrario); `(5,2,3)`: 24/120 pasan (`H4` característico de `C4^2`, `H5` arbitrario). Criterio medido: `rect∧wc ⇔ H_{p'}` característico de la parte mansa `P(C_{p'}^3)` | `afb86c037bd9a9ee35b6e5123c5ead7ef5863737710960bf9ca506602ff07cca` |

**Errata obligatoria:** la R24 antigua (`nota_h_ronda24_heldout_p5_523`,
manifiesto `c428c411...`) usó `close_record(RING, M=3, phis)` con `d=3`;
producía 17 clases / 1156 bloques y un censo 6/120 “sólo diagonales”. La R25
antigua (`G ⊆ D`, manifiesto `820d7e51...`) dependía de ese JSON. Ambas
quedan **invalidadas** y cuarentenadas; no deben citarse. En p=3, `d=5`
reproduce las 64 clases selladas de R16 y `d=3` diverge en 45/60 clases
muestreadas. Evidencia: `rondas/r24/RECONCILIACION_R24_R25.md`.

**Dictamen `dictamen/1`:** adaptador `geometria_r24_p5.py` + caso +
recibo **VERDE** en la validación local (familias 7/7, 9/9, 4/4; 5/5 JUnit;
2 checks RC 0; topología diagonal ord20 `N=1549, E=2379, rect=True,
peso_constante=True, β=947`). El recibo R22/R23 **VERDE** (R22 8/8, R23 9/9,
5/5; 17/17 JUnit). Todos los recibos del corpus comparten las **30 claves**
de `dictamen/1`; el núcleo pasa 17/17 pruebas. **Pendiente inmediato de
operación:** sustituir el caso/recibo R24 antiguo del dictamen por la
medición corregida (`d=5`) antes de dar por cerrado el corte local.

**Rutas en este repositorio:**
- `rondas/r22/` — sonda, resultado, nota, origen, tests y manifiesto.
- `rondas/r23/` — sonda, resultado, nota, origen, tests y manifiesto.
- `rondas/r24/` — R24 corregida (`d=5`): sonda, `clases_r16_2607.json`,
  `closure_sig_p5.cpp`, `censo120_correcto.json`, conciliación, nota, tests
  y sellos.
- `rondas/r25/` — R25 corregida: verificador, recomputador del censo,
  resultado, nota, tests y sellos.

---

## 2. Verificación reproducible

```bash
python3.12 -B verificar_paquete.py
```

El verificador comprueba: manifiestos SHA-256 de R22–R25, manifiesto raíz,
tests unittest de las cuatro rondas y el verificador R25; debe terminar en
`PAQUETE_OK`. Con `--censo-completo` además recomputa los 120 grupos
(`CENSO120_OK`, ~30 s).

---

## 3. Límites y declaración

- Los resultados matemáticos son mediciones exactas en los universos
  declarados; no son teoremas generales para todo `(p,K,m)`.
- En p=5 las 72 clases usan la firma R16 validada exactamente en p=3; el
  backtracking exacto sobre tablas grandes no se ejecutó.
- R25 se acota a R5/Z27 (30 subgrupos) y `(5,2,3)` (120 subgrupos).
- Esta edición pública no envía correos ni abre issues/PR en terceros. La
  atribución y licencias están en `LICENSES.md`.
