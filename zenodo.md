# Zenodo — `geometria-modulos-r22-r25` v1.1.0

## Registro

- **Título:** Geometría de módulos R22–R28: Weyl(A₂)-invariantes, borde p=2 corregido y cierre de p=13
- **Autor:** José Alexis Román Martínez (`Román Martínez, José Alexis`)
- **ORCID:** `0009-0001-9116-075X`
- **Correo:** `alexis_romtz@hotmail.com`
- **Afiliación:** Platino Labs
- **Tipo:** Preprint / paquete reproducible (notas + código + datos)
- **Versión:** v1.1.0
- **Idioma:** Español (`spa`)
- **Fecha:** 2026-12-28
- **Licencia del registro:** CC BY 4.0 para notas, actas, JSON y manifiestos; código y verificadores bajo **GPLv3 (GPL-3.0-or-later)**. Ver `LICENSES.md`.
- **DOI conceptual:** `10.5281/zenodo.25541117` (https://doi.org/10.5281/zenodo.25541117)
- **DOI de versión v1.1.0:** `10.5281/zenodo.25726478` (https://doi.org/10.5281/zenodo.25726478)
- **DOI de versión v1.0.0 (depositada):** `10.5281/zenodo.25541118` (https://doi.org/10.5281/zenodo.25541118)
- **Repositorio:** <https://github.com/alexisromtz-lab/geometria-modulos-r22-r25>

## Abstract

Paquete reproducible de rondas R22–R28 sobre formas HNF, clases R16 y
geometría de bloques.

- **R22 (R5/Z27):** 445 HNF, 64 clases exactas, 324 bloques; geometría
  rectangular para grupos simétricos `S^3` y frontera asimétrica.
- **R23:** normalidad `Perm(3)`, censo de 30 subgrupos de
  `P(U_9^3)=C_2^2×C_3^2` (12/30 pasan, `H2 ∈ {1,C2^2}` independiente de
  `H3`), preregistro del held-out `(5,2,3)`.
- **R24 corregida (d=5; (5,2,3) sobre Z/125):** 2607 HNF, 775 saturadas;
  72 clases R16 por firma; 2186 bloques mínimos; censo de 120 subgrupos:
  24 pasan / 96 fallan; exactamente `H4 ∈ {1, C2^2=2G, C4^2}` con `H5`
  arbitrario; en saturadas `beta=0`.
- **R25 corregida:** `rect∧wc ⇔ H_{p'}` característico de la parte mansa.
  R5/Z27: 12/30; (5,2,3): 24/120.
- **R25b:** desglose por clase R16 del peso `w(H4)` en `(5,2,3)`:
  `P5F023 → 2/9`, `P5F016 → 1/3`, pegado `−1`, ajuste rango-1 exacto 24/24.
  Órbitas anarmónicas `S₃ = Weyl(A₂)` en `P¹(F_p)`: especial,
  armónica y equianharmónica (tamaño 2, `p≡1 mod 3`).
- **R26 corregida (borde p=2, Z/8, e=3):** 129 formas, 28 saturadas;
  36 clases, 70 bloques; **5/5** pasan `rect∧wc` en 129 y 28. El artefacto
  `e=2` (Z/4) daba 1/5 con pesos `{1,2}`, `{1,4}`, `{1,2,4}`.
- **R27 (sonda p=7, (7,2,3)):** 9009 HNF, 1623 órbitas, 69 etiquetas R16 (68 exactas +
  etiqueta sintética `P7F000`), 7880 bloques, 2793 saturadas; 7 subgrupos puros de `C₆²`: pasan 4/7
  (exactamente las 4 características), las 3 líneas fallan sólo
  `weight_const`.
- **R28 (`H_MECANISMO` + cierre quirúrgico p=13):** mecanismo en p=5,7
  (3 bloques especiales `S₃`-estables de `3·2(p−1)` formas con 3 cámaras de
  `2(p−1)` formas). En `(13,2,3)` sobre Z/169 (Z/2197, e=3): 95 895 HNF,
  16 311 órbitas, 68 clases exactas + etiqueta pesada sintética (69),
  88 898 bloques `{1:88311,3:6,6:1,12:576,72:3,432:1}`; 3 bloques especiales
  de 72 (`34845, 66195, 82338`) sin formas pesadas + 1 regular de 432;
  30 927 saturadas. Los 9 subgrupos `S₃`-invariantes (6 `GL₂`-característicos
  + 3 candidatos extra `{1,C2^2,C4^2}×L_*`, `L_*=<(4,8)>`, órdenes 3,12,48)
  pasan `rect∧wc` en universo y saturado; el control negativo `N=<(1,0)>`
  falla sólo `weight_const` en los 3 bloques especiales. Auditorías L2/L3;
  `β_sat=0`. Predicción: 9/90.
- **Nomenclatura:** en p=3,5,7,13 todas las componentes medidas son
  bipartitas completas; `all_rectangular = cbp ∧ wc`; sólo falla
  `weight_const`.
- **Erratas:** R24 antigua (d=3) y R25 antigua (`G⊆D`) invalidadas; R26
  anterior (e=2, Z/4) superada por e=3 (Z/8).

## Límites

- Mediciones exactas en los universos declarados; no teoremas generales para
  todo `(p,K,m)`.
- En p=5 las 72 clases usan la firma R16 validada exactamente en p=3; el
  backtracking exacto sobre tablas grandes no se ejecutó.
- En p=13 las 5 046 familias pesadas usan etiqueta sintética (los bloques
  especiales/regular no las contienen); la sonda es quirúrgica (9
  `S₃`-invariantes + 1 control negativo), no censo de 90.
- Abiertos: fórmula general de `β` y `s(p−1)`, generalización `m≥4`.

## Ficheros para subir

- `geometria-modulos-r22-r25-v1.1.0.tar.gz` (archivo de la release v1.1.0)
- `MANIFEST.sha256` (sellos de la edición pública)
- `README.md`, `LICENSES.md`, `LICENSE`, `LICENSE-CC-BY-4.0.txt`
- `zenodo.md`, `CITATION.cff`, `.zenodo.json`

## Depósito

El despachador `depositar_zenodo.py` es **ensayo por defecto** y sólo publica
con `--ejecutar` y `ZENODO_TOKEN` en el entorno (v1.1.0 publicada: registro
`25726478`, DOI `10.5281/zenodo.25726478`; GitHub tag/release `v1.1.0`):

```bash
python3.12 depositar_zenodo.py              # ensayo, sin red
ZENODO_TOKEN=... python3.12 depositar_zenodo.py --ejecutar
```

Metadatos JSON completos: `.zenodo.json`.
