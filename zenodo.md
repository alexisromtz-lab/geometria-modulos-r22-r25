# Zenodo — `geometria-modulos-r22-r25` v1.0.0

## Registro

- **Título:** Geometría de módulos R22–R25: clases R16 en (5,2,3), censo de 120 subgrupos y criterio característico de la parte mansa
- **Autor:** José Alexis Román Martínez (`Román Martínez, José Alexis`)
- **ORCID:** `0009-0001-9116-075X`
- **Correo:** `alexis_romtz@hotmail.com`
- **Afiliación:** Platino Labs
- **Tipo:** Preprint / paquete reproducible (notas + código + datos)
- **Versión:** v1.0.0
- **Idioma:** Español (`spa`)
- **Fecha:** 2026-12-22
- **Licencia del registro:** CC BY 4.0 para notas, actas, JSON y manifiestos; código y verificadores bajo **GPLv3 (GPL-3.0-or-later)**. Ver `LICENSES.md`.
- **DOI de versión:** `10.5281/zenodo.25541118` (https://doi.org/10.5281/zenodo.25541118)
- **DOI conceptual:** `10.5281/zenodo.25541117` (https://doi.org/10.5281/zenodo.25541117)
- **Repositorio:** <https://github.com/alexisromtz-lab/geometria-modulos-r22-r25> (tag `v1.0.0`)

## Abstract

Paquete reproducible de cuatro rondas sobre formas HNF, clases R16 y
geometría de bloques.

- **R22 (R5/Z27):** 445 HNF, 64 clases exactas, 324 bloques; geometría
  rectangular para grupos simétricos `S^3` y frontera asimétrica.
- **R23:** normalidad `Perm(3)`, censo de 30 subgrupos de
  `P(U_9^3)=C_2^2×C_3^2` (12/30 pasan, `H2 ∈ {1,C2^2}` independiente de
  `H3`), preregistro del held-out `(5,2,3)`.
- **R24 corregida (d=5; (5,2,3) sobre Z/125):** 2607 HNF, 775 saturadas;
  72 clases R16 por firma (validación exacta en p=3; sin backtracking exacto
  en p=5, límite declarado); 2186 bloques mínimos; censo de 120 subgrupos:
  24 pasan / 96 fallan; los 24 son exactamente
  `H4 ∈ {1, C2^2=2G, C4^2}` (característicos de `C4^2`) con `H5` arbitrario;
  en saturadas `beta=0` para los 120 y patrón consistente. La frontera
  2-primaria de R23 queda sostenida y refinada.
- **R25 corregida:** sobre los censos R23 y R24 corregida,
  `rect∧wc ⇔ H_{p'}` característico de la parte mansa, independiente de la
  parte Bockstein. R5/Z27: 12/30; (5,2,3): 24/120.
- **Errata:** la R24 antigua (d=3, 17 clases/1156 bloques, censo 6/120) y la
  R25 antigua (`G⊆D`) quedan invalidadas; ver
  `rondas/r24/RECONCILIACION_R24_R25.md`.

## Límites

- Mediciones exactas en los universos declarados; no teoremas generales para
  todo `(p,K,m)`.
- En p=5 las 72 clases usan la firma R16 validada exactamente en p=3; el
  backtracking exacto sobre tablas grandes no se ejecutó.
- R25 se acota a los censos de 30 y 120 subgrupos; no se lanza `p=7`.

## Ficheros para subir

- `geometria-modulos-r22-r25-v1.0.0.tar.gz` (archivo del tag `v1.0.0`, creado
  con `git archive`)
- `MANIFEST.sha256` (sellos de la edición pública)
- `README.md`, `LICENSES.md`, `LICENSE`, `LICENSE-CC-BY-4.0.txt`
- `zenodo.md`, `CITATION.cff`, `.zenodo.json`

## Depósito

El despachador `depositar_zenodo.py` es **ensayo por defecto** y sólo publica
con `--ejecutar` y `ZENODO_TOKEN` en el entorno:

```bash
python3.12 depositar_zenodo.py              # ensayo, sin red
ZENODO_TOKEN=... python3.12 depositar_zenodo.py --ejecutar
```

Metadatos JSON completos: `.zenodo.json`.
