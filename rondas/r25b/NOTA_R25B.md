# NOTA H — Ronda 25b (Pestaña 8+)

Fecha: 2026-12-22
Tema: desglose por clase R16 del peso `w(H4)` en `(5,2,3)` y falsador
`H_W_SOBREVIVENCIA`.

Dependencias: R24 corregida (`d=5`: 2607 formas, 72 clases R16, 2186 bloques,
`censo120_correcto.json`). Sólo lectura de datos sellados; no altera el
paquete R22–R25 (`geometria-modulos-r22-r25`, DOI `10.5281/zenodo.25541118`).
Script: `sonda_r25b.py`. Datos: `resultado_r25b.json`. Pruebas:
`test_r25b.py` (5 tests, RC 0).

---

## 0. Resultado en una línea

El `1/6` **no** es una tasa uniforme por clase ni `C2^2` apaga `5/6` de las
clases que aportan `β_unip`: el soporte H5-sensible es el mismo par
`{P5F016, P5F023}` en `H4=1` y en `H4=C2^2`. La descomposición canónica
`β = Σ_c β_c + pegado` da pesos **distintos** por clase:

| pieza | peso en C2^2 | aporte a `β_unip` (H4=1) |
|---|---:|---:|
| `P5F023` | `2/9` | `72/96 = 3/4` |
| `P5F016` | `1/3` | `18/96 = 3/16` |
| pegado entre clases | `−1` | `6/96 = 1/16` |
| **total** | **`1/6`** | `1` |

`P5F016` (`+1/16`) y el pegado (`−1/16`) se cancelan exactamente; queda
`1/6 = (2/9)·(3/4)`. El factor `1/6` es rango-1 en el agregado de los 24
subgrupos, y también por clase en un gauge de chords (bosque generador),
pero no en la descomposición canónica por clase.

---

## 1. Falsador de la aditividad: 24 subgrupos que pasan `rect∧wc`

Los 24 subgrupos son `H4 ∈ {1, C2^2=2G, C4^2}` × los 8 subgrupos de `C5^2`
(`1`, 6 líneas de orden 5, `C5^2`). Con `β_mansa(H4) = β(H4, 1)` y
`β_unip(H5) = β(1, H5)`:

- `β_mansa`: `{1: 0, C2^2: 48, C4^2: 0}`.
- `β_unip`: `{1: 0, línea especial: 96, línea genérica: 144, C5^2: 144}`.
- Aditividad ingenua (`w=1`): `δ ≠ 0` en **14/24** (7 de `C2^2` y 7 de
  `C4^2`; en `H4=1` es exacta y `C2^2 × 1` también).
- Ajuste rango-1 exacto en **24/24**:
  `w(1)=1`, `w(C2^2)=1/6`, `w(C4^2)=0`.

La partición proyectiva de `P^1(F_5) = {0,1,∞} ⊔ {2,3,4}` vuelve a aparecer:
las 3 líneas `a=0`, `b=0`, `a=b` (especiales) dan `96/64`; las 3 pendientes
`{2,3,4}` (genéricas) dan `144/72`. `C5^2` da lo mismo que una sola línea
genérica (saturación 1D de `L_≠`).

---

## 2. Descomposición canónica por clase R16

Para cada clase `c`, `β_c` = dimensión de ciclos soportados en los bloques de
`c` (subgrafo inducido por la clase `c`: bloques de `c`, sus órbitas y sus
aristas). El resto es el término de pegado entre clases:

```
β = Σ_c β_c + gluing,   gluing = (Σ_c O_c − O) + (C − Σ_c C_c)
```

(identidad verificada en todas las celdas). Valores por celda:

| celda | `β` | `Σ_c β_c` | pegado | clases activas (`β_c`) |
|---|---:|---:|---:|---|
| `1 × trivial` | 0 | 0 | 0 | — |
| `1 × especial` | 96 | 90 | 6 | `P5F023: 72`, `P5F016: 18` |
| `1 × genérica` | 144 | 135 | 9 | `P5F023: 108`, `P5F016: 27` |
| `C2^2 × trivial` | 48 | 24 | 24 | `P5F023: 15`, `P5F018: 3`, `P5F031: 3`, `P5F057: 3` |
| `C2^2 × especial` | 64 | 46 | 18 | `P5F023: 31`, `P5F016: 6`, `P5F018/031/057: 3` |
| `C2^2 × genérica` | 72 | 57 | 15 | `P5F023: 39`, `P5F016: 9`, `P5F018/031/057: 3` |

Las tres líneas de cada órbita dan exactamente la misma tabla (verificado);
`C5^2` coincide con la línea genérica.

---

## 3. Veredicto sobre `H_W_SOBREVIVENCIA`

1. **¿`C2^2` apaga `5/6` de las clases?** No. El soporte H5-sensible es el
   mismo par `{P5F016, P5F023}` en `H4=1` y en `C2^2`; no hay extinción de
   clases. Lo que cambia son las componentes: pesos `1` pasan a peso `2`
   (bloques de 4 fusionados en pares) y las órbitas se reducen.
2. **¿Divide por `6` el aporte de cada clase?** No, canónicamente. Con
   `w_c = [β_c(C2^2,H5) − β_c(C2^2,1)] / β_c(1,H5)`:
   - `P5F023`: `(31−15)/72 = (39−15)/108 = 2/9`.
   - `P5F016`: `(6−0)/18 = (9−0)/27 = 1/3`.
   - pegado: `(18−24)/6 = (15−24)/9 = −1`.
   Cada pieza sí es exactamente rango-1 (peso constante entre línea especial,
   línea genérica y `C5^2`), pero con pesos distintos.
3. **¿Dónde vive `β_mansa=48`?** En `C2^2 × trivial` el soporte es
   `P5F023: 15` + tres clases nuevas `P5F018, P5F031, P5F057` con `3` cada
   una (`β_c = 3` constante en todo `H5`, luego puro `β_mansa`). `P5F023`
   mezcla `β_mansa` (`15`) y `β_unip` (`16/24`); no hay separación limpia en
   clases disjuntas.
4. **El `1/6`**: es `(2/9)·(3/4)`; no coincide con `1/|C2^2| = 1/4` ni con
   `1/|S3| = 1/6` como mecanismo por clase. El `1/6` por clase sólo aparece
   si se atribuyen los ciclos por *chords* de un bosque generador
   (ordenación `blk`/`orb`: `P5F023` y `P5F016` dan `1/6` exacto); con
   ordenación inversa (`rev`) el reparto se filtra a `P5F014/P5F028/P5F029`.
   Esa atribución es de gauge; la canónica es la de ciclos soportados en cada
   clase.
5. **`|S3|=6`**: no se sostiene como cociente por clase; el factor `6` del
   `w` agregado es una combinación ponderada, no un cociente de simetría.

---

## 4. Geometría de componentes (por qué `rect∧wc` sobrevive)

Todas las componentes inducidas por clase son bicompletas de peso constante:

| celda | clase | componentes (`K_{b,o}` con `β` y peso) |
|---|---|---|
| `1 × especial` | `P5F023` | `6 × K_{5,4}(β=12, w=1)`, `15 × K_{1,4}(w=1)` |
| `1 × especial` | `P5F016` | `2 × K_{4,4}(β=9, w=1)`, `4 × K_{1,4}(w=1)` |
| `1 × genérica` | `P5F023` | `9 × K_{5,4}(β=12, w=1)` |
| `1 × genérica` | `P5F016` | `3 × K_{4,4}(β=9, w=1)` |
| `C2^2 × trivial` | `P5F023` | `15 × K_{2,2}(β=1, w=2)`, `15 × K_{1,2}(w=2)` |
| `C2^2 × genérica` | `P5F023` | `3 × K_{10,2}(β=9, w=2)`, `3 × K_{5,2}(β=4, w=2)` |
| `C2^2 × genérica` | `P5F016` | `3 × K_{4,2}(β=3, w=2)` |
| `C2^2 × genérica` | `P5F018/031/057` | cada una `3 × K_{2,2}(β=1, w=2)`, `3 × K_{1,2}(w=2)` |

El tamaño de bloque de las cuatro clases `P5F023/P5F016/P5F018/031/057` es
4; en `H4=1` los bloques son de peso 1 y `C2^2` los empareja (peso 2). La
diferencia especial/genérica es el número de componentes `K_{5,4}`/`K_{4,4}`
(`6/9` y `2/3`, razón `2:3`), que es exactamente la razón `96:144` global.

---

## 5. Demarcación y siguiente corte

- Medido exacto sobre `(5,2,3)` (`Z/125`, `K=2`, `d=5`); verificación del
  censo 120 contra `censo120_correcto.json`: **True**.
- No es ley general: el `1/6` agregado es una combinación ponderada de
  pesos por clase (`2/9`, `1/3`, `−1`) con cancelación exacta. La forma de
  los componentes muestra el mecanismo local (bicliques de peso constante,
  bloques de 4 emparejados por `C2^2`), no un cociente uniforme por clase.
- **Prueba en `p=7` (`(7,2,3)`, `C6^2 × C7^2`)** — lo que hay que falsar
  ahora: (a) el soporte H5-sensible en `H4=1` y en el característico
  `C2^2=3G` de `C6^2` usando la misma descomposición canónica por clase;
  (b) si los pesos por clase siguen siendo distintos de `1/6` y si el par
  `P5F016/P5F023` tiene análogos; (c) si el pegado vuelve a cancelar el
  aporte de las clases pequeñas. La predicción estructural es que el
  `1/6` no sobrevive como ley por clase; la predicción de `rect∧wc`
  (40/300) permanece en `HIPOTESIS_R27_PROGRESION_PRIMOS.md`.
- El tercer DOI (`costura-dag`) ya está cerrado fuera de esta nota:
  v1.0.0 `10.5281/zenodo.25538056`, v1.1.0 `10.5281/zenodo.25544114`.

---

## 6. Reproducción

```bash
cd /Users/marlene/archivo-frio/nota_h_ronda25b_peso_sobrevivencia_p5
python3.12 -B sonda_r25b.py                    # ~25 s; escribe JSON + salida
python3.12 -B -m unittest test_r25b.py -v      # 5 tests, RC 0
python3.12 -B orbitas_s3_p1.py                 # estructura de orbitas S3
shasum -a 256 -c MANIFEST.sha256
```

`sonda_r25b.py` localiza `nota_h_ronda24_frontera_mansa_p5` (o `r24` del
paquete publicado) y reutiliza `enumerate_forms`, `scaled_hnf`,
`orbit_partition` e `incidence_stats` de R24; no modifica ese paquete.

---

## 7. Addendum proyectivo: las dos lineas de `P^1(F_5)` no son "especial/genérica" sino "especial/armónica"

`orbitas_s3_p1.py` calcula las orbitas del grupo anharmónico `S3`
(`t→1−t`, `t→1/t`) sobre `P^1(F_p)`:

| p | orbitas de `S3` sobre `P^1(F_p)` |
|---:|---|
| 5 | `3` `{0,1,∞}` (especial) + `3` `{2,3,4}` (**armónica** `{−1,2,1/2}`, estab. `C2`) |
| 7 | `3` `{0,1,∞}` + `3` `{2,4,6}` (armónica) + **`2` `{3,5}` (equianharmónica, estab. `C3`)** |
| 11 | `3` `{0,1,∞}` + `3` `{2,6,10}` (armónica) + `6` (genérica) |
| 13 | `3` `{0,1,∞}` + `3` `{2,7,12}` (armónica) + `6` + `2` `{4,10}` (equianharmónica) |

Consecuencias para el corte `p=7`:

1. La "órbita genérica" de `p=5` (`{2,3,4}`, la de `144/72`) es la órbita
   **armónica** (estabilizador `C2`): en `p=5` no existe órbita
   equianharmónica porque `−3=2` no es cuadrado mod `5`. En `p=7` aparece
   una tercera órbita de tamaño `2` (`{3,5}`, raíces de `t²−t+1`, estab.
   `C3`) y la armónica pasa a `{2,4,6}`. El perfil de `β_unip` sobre las
   líneas de `C7^2` debe tener, por tanto, **hasta 3 valores** (no 2), y
   el valor de la órbita de tamaño `2` es el dato nuevo que no tiene
   análogo en `p=5`.
2. `p≡1 (mod 3)` ⟺ aparece la órbita equianharmónica (`p=7,13`); `p≡2
   (mod 3)` (`p=5,11`) sólo tiene especial+armónica(+genérica de 6).
3. El `1/6` de `w(C2^2)` en `p=5` es numéricamente ambiguo entre
   `1/(p+1)`, `1/|S3|` y `1/(2(p−2))`; en `p=7` esas tres fórmulas dan
   `1/8`, `1/6` y `1/10`. La sonda de `p=7` las separa de golpe (y el
   desglose por clase de R25b ya descarta que `1/6` sea un cociente
   uniforme por clase).
4. La partición `3/3` de `P^1(F_5)` en `cruce_puentes` es el mismo
   fenómeno: el marco `{0,1,∞}` y su órbita armónica. En `F_7` el mismo
   objeto de truncación 4D debe mostrar una **tercera estrata** en los
   puntos equianharmónicos, no dos.
