# Ronda 2 de cobertura LG19: qué cambia, con qué prueba y qué queda abierto

Esta nota acompaña a `docs/lg_cobertura.md` (contrato de la medición) y registra **qué añade la
ronda 2**, **qué hallazgos ha producido sobre el corpus real** y **qué queda pendiente**. Base
medida: `ef1140a1` de `origin/feat/lg19-integracion`, rama `feat/lg19-r2-cobertura`.

## 1. Qué añade la ronda 2

La ronda 1 (`docs/lg_backlog.md`) entregó el inventario por artículo y apartado y el backlog. La
ronda 2 **mide** ese inventario y publica cobertura con tres granularidades y seis ejes separados:

| Pieza | Antes (r1) | Ahora (r2) |
| :--- | :--- | :--- |
| Unidades | estados del inventario, sin tasa | norma, artículo y apartado con **denominador explícito** |
| Ejes | un `status` por precepto | **cita · parcial · completa · exclusión** en un eje exhaustivo, y **ambigüedad** y **validación** como ejes propios |
| Instantáneas | no indexadas (implícito) | prueba pública: `suma_al_denominador`, `motivo`, `duplicados_evitados` |
| Cita ancha | admitida sin distintivo | `completa` se parte en estricta (apartado) y ancha (artículo) |
| `COVERAGE.md` | usado para exclusiones y estado | eje de **validación** con apartados, Golden AEAT y filas que no acreditan nada |
| Coherencia | no comprobada | **cinco invariantes** que bajan la ejecución a código 1 si no cuadran |
| Reproducibilidad | no anclada | **huella de fuentes** y **huella de medición** (SHA-256 deterministas) |
| CLI | `run`, `inventory`, `tickets` | `cobertura` con `--nivel`, `--norma`, `--limite`, `--fail-under-completa` |

El contrato de eventos (`run(root, events) -> list[dict]`), los tickets, la prioridad y las
dependencias **no cambian**: la ronda 2 solo añade medición. `tests/normative/test_lg_backlog.py`
(46 tests) sigue en verde sin tocarlo.

## 2. Hallazgos medidos

### 2.1 Diez filas de `docs/COVERAGE.md` no acreditaban nada

El parser de referencias no expandía rangos: `Arts. 22–24` producía **cero** referencias, así que la
fila `auditado` de `W1-04` no marcaba ningún artículo. Diez de las 23 filas estaban en esa
situación.

La ronda 2 expande los rangos numéricos **en la capa de medición** (no en el inventario, para no
mover los estados del backlog) y **no expande** las etiquetas que nombran dos normas:

```
antes:  13 de 23 filas resolvían a unidades
ahora:  22 de 23 (10 rangos expandidos); 1 fila sigue sin acreditar nada:
        línea 31 `Arts. 99–101 LIRPF; 74–112 RIRPF` → etiqueta_multinorma_no_expandida
        línea 32 `Art. 93 LIRPF; 113–120 RIRPF`     → resuelve art-93, el rango 113–120 no se expande
```

La fila que queda fuera **se publica con su motivo** (`validacion.filas_sin_unidades`) en lugar de
repartirse a la norma más probable.

### 2.2 218 de 403 «formalizado» se apoyan solo en citas anchas

`formalizacion.precision.completa` = `apartado` 122 · `articulo` 218 · `mixto` 63. Es decir, **281
de las 403 unidades completas** incluyen al menos una cita de artículo entero (sin apartado), y 218
se sostienen **exclusivamente** en ellas. La tasa que no se puede inflar citando `art. N` es
`completa_estricta_preceptos`:

```
completa / preceptos computables:            403/5 748 = 0,0701
completa estricta / preceptos computables:   122/5 748 = 0,0212   ← tres veces menor
```

Esta es la mejora de medición más importante de la ronda: el número «formalizado» de r1 mezclaba
evidencia por apartado con evidencia de artículo entero.

### 2.3 Un bloque auditado no valida cada artículo del bloque

Once unidades están `auditado` en `COVERAGE.md` y **no** se miden como `completa`:

```
LIRPF art-22 parcial (línea 17)   LIRPF art-28 parcial (19)   LIRPF art-29 planificado (19)
LIRPF art-33 parcial (21)         LIRPF art-35 parcial (21)   LIRPF art-44 planificado (26)
LIRPF art-87 cita (23)            LIRPF art-88 cita (23)      LIRPF art-89 parcial (23)
LIRPF art-90 parcial (23)         LIRPF art-96 parcial (33)
```

No es un fallo del script ni de la matriz: es el hueco entre «el bloque está auditado» y «cada
artículo del bloque está formalizado». Se publica como inconsistencia con su línea para que el
Integrador lo vea antes de la Wave Gate, no para bloquear.

### 2.4 La línea no ha validado nada, y ahora se ve

`validado_aeat` = 0 de 5 769 preceptos (tasa 0,0000). 72 unidades están `auditado`, 5 697
`sin_declaracion`. `docs/COVERAGE.md` declara 14 casos Golden AEAT en la columna, repartidos en 40
unidades. Coincide con la política vigente: **integrar no es validar** y ninguna medida de
formalización eleva el estado de validación.

### 2.5 Ambigüedad: 2 768 preceptos, 241 ya formalizados

Reparto por eje: `sin_evidencia` 2 234 · `completa` 241 · `cita` 144 · `planificado` 92 ·
`parcial` 51 · `exclusión` 6. La tasa (0,4816) mide **revisión pendiente**, no imposibilidad de
modelar: la detección es léxica y muchas fórmulas potestativas se modelan con `exception`. Por eso
la ambigüedad no crea `completa`, no crea `exclusión` y no genera ticket por sí sola.

### 2.6 Instantáneas: 7 unidades que se habrían contado dos veces

Cuatro entradas del `MANIFEST` no son fuentes base (3 instantáneas `pre2027` y 1 histórica
`pre2013`). Sus `use_for` atribuyen redacción a 7 preceptos de las fuentes base
(`denominadores.duplicados_evitados = 7`). Cada una se cuenta una vez, con la redacción de la
instantánea (`source_entry`) y **su** `commit`.

### 2.7 37 unidades se sostienen solo con evidencia de la otra área

La atribución de una cita a una norma es **por frase**: si una frase de un módulo autonómico cita
`art. 2 ter` y, dos palabras después, `art. 61 LIRPF`, el alias `LIRPF` puede arrastrar el `art. 2` a
la LIRPF. Efecto medido: **37 unidades** `completa`/`parcial` cuya única evidencia de formalización
está en módulos de la otra área (`src/ccaa/` para una norma estatal o al revés), 17 de ellas en la
LIRPF (`art-1`, `art-3`, `art-5`, `art-8`, `art-11`, `art-12`, `art-16`, `art-57`, `art-59`,
`art-61`, `art-72`, `art-74`…).

La medición **no las reasigna**: las publica en `inconsistencias.evidencia_de_otra_area` con su
`fichero:línea`, porque corregir la atribución mueve estados del inventario y tickets (ronda 1) y
esta ronda no toca esa semántica. Es la cifra que hay que mirar antes de dar por bueno el 0,0701 de
cobertura completa: **37 de 403**.

## 3. Qué no hemos tocado

- `sources/` y `src/`: ni una línea. La medición solo lee.
- `docs/COVERAGE.md`: se lee, no se reescribe; ningún estado se sube ni se rebaja.
- El inventario y el backlog de r1: misma semántica de estados, prioridad y dependencias.
- La cola viva, los procesos y los datos privados: la CLI no escribe nada (un test lo fija con un
  `rglob` antes y después).
- El contrato de los seis módulos: `lg_integracion.py contract` sigue en verde sin cambios.

## 4. Alcance de CI y los nombres `_r2`

`.github/workflows/legalize.yml` limita los cambios de la línea a
`scripts/lg_[a-z]+.py`, `tests/normative/test_lg_[a-z]+.py` y `docs/lg_[a-z]+.md`. Los dos ficheros
que pide esta ronda (`test_lg_cobertura_r2.py` y `lg_cobertura_r2.md`) llevan dígitos y quedaban
fuera del patrón, así que el **paso de alcance habría fallado** sin tocar nada.

El cambio es de una línea y **no relaja ninguna comprobación**: los tres patrones admiten ahora
`[a-z0-9_]+` en la parte variable (`scripts/lg_[a-z0-9_]+.py`, `tests/normative/test_lg_[a-z0-9_]+.py`,
`docs/lg_[a-z0-9_]+.md`) y siguen exigiendo el prefijo `lg_` de la línea, el ADR 056 y el propio
workflow. No se admite ningún fichero de `sources/`, `src/`, `clerk.toml` ni del `ci.yml`
compartido: la comprobación explícita de `sources/`/`src/` sigue detrás.

## 5. Coste y reproducibilidad

| Ejecución | Tiempo | Salida |
| :--- | :--- | :--- |
| `cobertura --root .` (nivel norma) | ≈19 s | ≈620 KB |
| `cobertura --root . --nivel todo` | ≈24 s | ≈5,6 MB (5 769 artículos + 13 050 apartados) |

Una sola lectura del corpus: la medición reutiliza el inventario, no lo recalcula. `--limite N`
recorta las listas de detalle sin tocar los totales y marca `detalle.truncado`. Dos ejecuciones
sobre el mismo corpus dan la misma `huella.medicion`; cambiar un `sha256` del manifiesto cambia
`huella.fuentes` (test incluido).

## 6. Pendientes

1. **Umbral de cobertura en CI.** Hoy `legalize.yml` corre los tests, no la medición. Enganchar
   `--fail-under-completa` exige decidir un umbral; el flag existe para que la decisión sea de una
   línea y no de un refactor. `0,0701` (completa) y `0,0212` (estricta) son la foto de partida.
2. **Apartados en `COVERAGE.md`.** Solo 3 de 13 050 apartados tienen fila propia (`Art. 4.2`,
   `Art. 4.3`, `Art. 61.3.ª`). La validación por apartado es la más útil y la que menos datos tiene.
3. **Etiquetas multinorma.** Las dos filas con dos normas se quedan sin expandir a propósito. Si el
   Integrador acepta un formato (`LIRPF 99–101; RIRPF 74–112`), la expansión es mecánica; hoy no se
   adivina.
4. **Ambigüedad léxica.** `podrá` y `en su caso` suman la mayor parte de los 2 768. Distinguir
   potestad modelable (`exception`) de remisión al reglamento bajaría el ruido sin tocar el eje de
   formalización.
5. **`CCAA_BIZKAIA` sin índice.** La norma foral extraída de PDF sigue con `preceptos_indexados: 0`
   y aviso en `limites`: no se finge un índice vacío ni se inventa cobertura.
6. **Cita ancha.** Las 281 unidades de `formalizacion_por_cita_ancha` son el trabajo real: pasar de
   `art. N` a `art. N.M` en las docstrings de los `scope` convertiría esa evidencia en estricta.
7. **Atribución por frase.** Las 37 unidades de `evidencia_de_otra_area` piden decidir si el alias
   de una frase puede atribuir una cita situada antes del alias a otra norma; mientras no se decida,
   se publican con su evidencia y no se reasignan.

## 7. Verificación de esta ronda

```bash
python3 tests/normative/test_lg_cobertura_r2.py                              # 38 tests OK
python3 -m unittest discover -s tests/normative -p "test_lg_*.py"            # 407 tests OK
python3 scripts/lg_integracion.py contract                                   # backlog: 0 errores, 0 avisos
python3 scripts/lg_backlog.py cobertura --root . --nivel todo                # invariantes en verde
```

Todo offline, sin red, sin Catala y sin escribir en el repositorio.
