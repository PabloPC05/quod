# `lg_auditoria.py` — auditoría de divergencias entre la ley fijada y el Catala

`scripts/lg_auditoria.py` compara, módulo a módulo, los hechos normativos que el BOE escribe en
`sources/` con los que el módulo escribe en `src/`, y publica una divergencia por cada hecho que no
casa, con el fichero y la línea de las dos evidencias. Es la herramienta del rol 3 (`AGENTS.md` §2)
sobre el diff de una rama: **no** declara validado nada y **no** es una puerta de CI.

```bash
python3 scripts/lg_auditoria.py                                   # informe de texto
python3 scripts/lg_auditoria.py --json --compact                  # eventos JSON (lista)
python3 scripts/lg_auditoria.py --module src/lirpf/2026/state_gross_tax.catala_en.md
python3 scripts/lg_auditoria.py --severidad error --fail-on error
python3 scripts/lg_auditoria.py --clase limite_inclusivo_contradicho --json
python3 scripts/lg_auditoria.py --article 58 --severidad error    # solo el art. 58
```

| Opción | Efecto |
| :--- | :--- |
| `--root R` | Raíz del repo a auditar (por defecto, la del script). |
| `--module RUTA` | Audita solo ese módulo; repetible. |
| `--article N` | Filtra por artículo; repetible. |
| `--clase C` | Filtra por clase de hallazgo; repetible, con `choices=CLASES`. |
| `--severidad S` | `error`, `indicio` o `info`; repetible. |
| `--json` / `--compact` | Lista de eventos (indentada o en una línea). |
| `--fail-on none\|error\|indicio` | Código de salida 1 si hay hallazgos de ese nivel o peor (por defecto `error`). |

Códigos de salida: `0` sin hallazgos del nivel pedido, `1` con hallazgos del nivel pedido, `2`
error de uso o de lectura (raíz inexistente, `--module` que no existe).

## 1. Contrato común de la línea LG19

```python
run(root: pathlib.Path, events: list[dict]) -> list[dict]
```

Añade sus eventos a `events` y devuelve **la misma lista**. Es offline: no hay red, no se ejecuta
`clerk`, no se escribe nada en el repo. La auditoría completa de `src/` (360 módulos) tarda unos
9 s y es determinista: dos ejecuciones producen el mismo JSON, también con otra `PYTHONHASHSEED`.

Los eventos que entrega son **copias profundas** del hallazgo interno: mutar `payload.valores` o
`payload.apartados` de un evento no toca otro evento, ni una auditoría posterior, ni la estructura
de la que salió. `run()` solo añade a la lista que recibe y no toca los eventos que ya había en
ella, incluidos los anidados; `auditar()` no muta la lista de rutas que se le pasa. La segunda
ronda de la línea (`docs/lg_auditoria_r2.md`) fija esas garantías con
`tests/normative/test_lg_auditoria_r2.py`.

Cada evento tiene exactamente estas ocho claves:

| Clave | Tipo | Contenido |
| :--- | :--- | :--- |
| `kind` | `str` | `"auditoria"` (nombre del módulo sin el prefijo `lg_`). |
| `boe_id` | `str \| None` | `BOE-A-…` de la norma fijada; `null` si el módulo no resuelve a una fuente. |
| `article` | `str \| None` | `"58"`, `"110-1"`, `"DA 61.ª"`; `null` en los eventos de módulo. |
| `tax_year` | `int \| None` | Ejercicio de la fuente (`2026`) o `null`. |
| `source_commit` | `str \| None` | Commit de `legalize-es` fijado en el `MANIFEST`, o `null`. |
| `evidence` | `list[str]` | `ruta:línea: «fragmento»` de las dos partes del hallazgo (o de la única que hay). La línea es la del hecho, no la primera del apartado, y el fragmento está escrito en ella. |
| `review_required` | `bool` | `true` en `error` e `indicio`; `false` en `info`. |
| `payload` | `object` | Ver §3. |

`null` es «no hay dato», nunca «cero»: un módulo sin `MANIFEST` sale con `boe_id`,
`source_commit` y `tax_year` en `null` y un `cita_sin_fuente` de `info`, no con una norma inventada.

## 2. Qué compara y qué no

Hechos extraídos **de los dos lados**: importes en euros, porcentajes, edades en años, fechas,
límites inclusivos (el cuantificador del precepto), plazos, excepciones y redondeos.

Del texto de `sources/` se descartan, a propósito:

- las **notas de consolidación** (`> <small>`, `[Ref. BOE-…]`): una fecha de la nota no es una
  fecha del precepto, y una reforma con efectos 2027 no dice nada del ejercicio;
- los **encabezados** y el preámbulo suelto;
- las tablas se leen aparte (`Apartado.filas`), porque el último número de cada fila es el tipo del
  tramo y es justo lo que hay que comparar con la escala del módulo.

Y **no** se reimplementa lo que ya hace otro comprobador:

| Comprobación | Dónde vive |
| :--- | :--- |
| Texto literal del BOE copiado en el módulo, redacción 2027 | `scripts/check_legal_text.py` |
| Fronteras declaradas en el backlog (`u-0.01`, `u`, `u+0.01`) | `scripts/check_boundaries.py` |
| `produces`/`consumes` entre tickets | `scripts/check_contracts.py` |
| Que el módulo compile y sus tests pasen | `clerk typecheck` / `clerk test` |

## 3. `payload`

### 3.1. `tipo: "hallazgo"`

```json
{
  "tipo": "hallazgo",
  "clase": "limite_inclusivo_contradicho",
  "severidad": "error",
  "concepto": "limite",
  "modulo": "src/lirpf/2026/minimo_personal.catala_en.md",
  "linea_catala": 188,
  "apartado": "1",
  "valores": {"fuente": "<= 8000", "catala": "< 8000", "unidad": "euros"},
  "detalle": "el cuantificador del precepto incluye o excluye el importe exacto y el operador del código hace lo contrario: la diferencia está en un céntimo"
}
```

| Clave | Contenido |
| :--- | :--- |
| `clase` | Una de las clases de §4. |
| `severidad` | `error`, `indicio` o `info`. |
| `concepto` | `importe`, `porcentaje`, `edad`, `fecha`, `limite`, `plazo`, `excepcion`, `redondeo`, `fuente`, `cobertura`. |
| `modulo` | Ruta del módulo relativa a la raíz. |
| `linea_catala` | Línea del código del hallazgo, o ausente. |
| `apartado` | Apartado del precepto (`"1"`, `"2"`, `"encabezado"`), o `null`. |
| `valores` | `{fuente, catala, unidad}`; `null` en el lado sin dato. `unidad` es `euros`, `porcentaje`, `años`, `fecha` (`AAAAMMDD`), `tramos`, `operacion`, `hechos` o `texto`. |
| `detalle` | Qué significa el hallazgo y qué lo cierra. |

En los hallazgos de módulo (`importe_sin_respaldo`, `tasa_sin_respaldo`) `valores.catala` es la
**lista** de valores sin respaldo y `article` lleva el primer precepto citado, porque el hallazgo es
del módulo y no de un artículo.

### 3.2. `tipo: "cobertura"` — cobertura por apartado

Uno por módulo (`article: null`, `review_required: false`):

```json
{
  "tipo": "cobertura",
  "clase": "cobertura",
  "severidad": "info",
  "modulo": "src/lirpf/2026/minimo_personal.catala_en.md",
  "articulos": [{"article": "58", "norma": "LIRPF_35_2006", "apartados": 3}],
  "apartados": [
    {"apartado": "1", "linea": 2134, "hechos": 4, "conciliados": 4, "estado": "conciliado"},
    {"apartado": "2", "linea": 2146, "hechos": 2, "conciliados": 1, "estado": "parcial"}
  ],
  "valores": {"fuente": 6, "catala": 5, "unidad": "hechos"},
  "cobertura": 0.8333
}
```

`estado` de un apartado: `conciliado` (todos sus hechos aparecen en el código del artículo),
`parcial`, `sin_respaldo` (ninguno) o `sin_hechos` (el apartado no fija cifras). Un hecho se
concilia **con un hecho de su misma naturaleza** —un importe con un importe o un umbral, un tipo
con un tipo, una fecha con una fecha— y un plazo con un umbral, un importe, una edad o un
identificador que lo nombre con su unidad (`five_years`, `period_5`): un `5 por ciento` del código
no concilia un «5 euros» del precepto. `hechos` cuenta importes, porcentajes, edades, fechas y
plazos. `cobertura` es el cociente global del módulo, o `null` si no hay hechos.

### 3.3. `tipo: "resumen"`

Uno por ejecución, el último de la lista: `por_clase` y `por_severidad` con los recuentos, y
`valores` = `{fuente: <errores>, catala: <indicios>, unidad: "hallazgos"}`.

## 4. Clases de hallazgo

### 4.1. Errores (contradicción demostrada)

| Clase | Qué la dispara | Qué la cierra |
| :--- | :--- | :--- |
| `limite_inclusivo_contradicho` | El precepto califica un importe con un cuantificador y **ninguna** comparación del módulo con ese importe cubre la frontera que el precepto fija. Cada cuantificador admite dos lecturas —`x > 8.000` y `x <= 8.000` son la misma frontera— y nada más: `< 8.000` junto a `> 8.000` deja el 8.000 exacto fuera de las dos ramas. | Corregir el operador, o documentar que el importe del precepto no es el de esa comparación. |
| `escala_divergente` | La tabla del artículo y la escala del módulo tienen **los mismos** tramos y un tipo distinto, tramo a tramo. | Corregir el tipo del tramo. |

Un error solo se emite cuando el hecho está atado por el **valor** y el precepto es inequívoco: si
el mismo importe aparece con dos cuantificadores distintos en los preceptos citados («inferior a
40.000» en un apartado y «no supere los 40.000» en otro), el auditor no juzga el operador, y si la
tabla del artículo y la escala no tienen el mismo número de tramos, no compara tipo a tipo.

### 4.2. Indicios (señal para el auditor)

| Clase | Qué señala |
| :--- | :--- |
| `importe_divergente` | Un único importe a cada lado en un precepto de un solo supuesto y no coinciden. |
| `importe_no_modelado` | El artículo es corto (≤ 3 importes), el módulo escribe importes de ese precepto y este falta. |
| `importe_sin_respaldo` | Importes del módulo que no aparecen literalmente en ningún precepto citado (uno por módulo). Agregados calculados son legítimos. |
| `porcentaje_divergente` | Un único porcentaje a cada lado y no coinciden (el `110%` frente al «exceda en un 10 por ciento» **sí** coincide). |
| `tasa_no_modelada` | Porcentaje del precepto que no aparece en el código del artículo. |
| `tasa_sin_respaldo` | Tipos de tramo de una escala sin respaldo en los preceptos citados (uno por módulo): remisión a otra ley no citada, o errata. |
| `escala_tramos_distintos` | La tabla y la escala no tienen el mismo número de tramos (escala partida en dos tablas, o un tramo de menos). |
| `edad_divergente` | Una sola edad a cada lado y no coinciden. |
| `edad_no_modelada` | Edad del precepto que no aparece en el código del artículo. |
| `edad_lectura_estricta` | «Superior a N años» con `> N`: el `ADR 002` (y el `ADR 003` §1.3) manda `completed_age >= N`. |
| `umbral_edad_contradicho` | «Igual o superior a N» con `> N`, o cualquier frontera de edad incompatible con el cuantificador. Si otro apartado precisa el cómputo («hasta el mes anterior a aquel en que cumpla los N años»), la lectura del módulo puede ser la correcta. |
| `fecha_divergente` / `fecha_sin_respaldo` | Fecha del código que no está en el artículo (las notas de consolidación no cuentan como hechos). Se compara fecha a fecha: una fecha sin respaldo no queda tapada porque otra del mismo módulo sí esté, y la evidencia cita la que falta. |
| `limite_sin_modelar` | El módulo compara con otros límites del precepto y no con este, y el importe no aparece en el código. |
| `plazo_no_modelado` | El apartado está modelado salvo el plazo: o se recibe como dato del llamador o falta. Un hecho de otra naturaleza con el mismo número (un `5%`) no lo respalda; sí lo hace un importe, un umbral, una edad o un identificador que nombre el número **con su unidad** (`five_years`, `period_5`). |
| `excepcion_no_modelada` | Un apartado con «salvo / excepto / no obstante / sin perjuicio», cuantificado y modelado, sin ningún `label`/`exception` en el código del artículo. Cuenta la `exception` que está en la región del precepto o en el scope en el que empieza su código, aunque esté declarada antes del primer hecho: el scope de otro bloque del mismo módulo no la respalda. |
| `redondeo_encadenado` | Dos o más productos o divisiones de **nivel superior** con un importe literal en la misma definición: `ADR 003` §3.d.1 (defectos D-7 y D-3a). `$1.00 * ((decimal of a) * 15%)` no lo es. |

### 4.3. Información (contexto, sin revisión)

| Clase | Qué informa |
| :--- | :--- |
| `articulo_sin_codigo` | El módulo declara el precepto (título o encabezado `Artículo N`) y no tiene código que le corresponda. |
| `cita_sin_fuente` | Ninguna cita del módulo resuelve a una fuente del `MANIFEST`: no hay nada que contrastar. |
| `cobertura` / `resumen` | Ver §3.2 y §3.3. |

## 5. Cómo se ata un hecho a un precepto

1. **Clave del precepto.** `Artículo 58` → `art-58`; `Artículo 10 ter` → `art-10-ter`; `Artículo
   110-1` (decreto aragonés) → `art-110-1`; `Disposición adicional 61.ª` → `DA-61`. El ordinal y el
   guion forman parte de la clave: sin ellos, `Artículo 10 ter` sobrescribiría al artículo 10 en el
   índice del fichero y el módulo se compararía contra el precepto equivocado.
2. **Norma del módulo.** La cita que nombra la norma (`LIRPF`, `RIRPF`, `LIS`, `LIVA`, `LGT`,
   `LSC`, `IP`, `ITSGF`, `ISD`, `LGSS`…, derivadas del `id` del `MANIFEST`) manda; si no la nombra,
   la norma principal del área de la ruta (`src/lirpf/` → `LIRPF_35_2006`, `src/iva/` →
   `LIVA_37_1992`, `src/ccaa/2026/<comunidad>/` → la norma de esa comunidad) y después el resto de
   candidatas del área. Un `Artículo 5` de la LIS citado dentro de un módulo de IRPF se resuelve por
   el alias de la línea, no por el área.
3. **Vigencia.** Si el precepto figura en el `use_for` de una instantánea `snapshot_of` (la
   redacción pre2027 del mismo ejercicio), se compara contra **esa** instantánea. Las instantáneas
   `historical_of` (otro ejercicio) no se usan.
4. **Región de código.** Las líneas de los bloques ```` ```catala ```` se agrupan por la última cita
   de precepto vista (encabezado o comentario). Un módulo que implementa parte de un artículo y cita
   otro en la prosa no arrastra los hechos del segundo.

## 6. Estado actual y límites

Medido en la rama `feat/lg19-r2-auditoria` (segunda ronda, base `ef1140a1`) sobre 305 módulos
con fuente resuelta:

```
eventos 880 · hallazgos 574 · cobertura 305 · 9 s
indicio 400 · info 174 · error 0
apartados 5256 → parcial 2644, sin_respaldo 1617, sin_hechos 796, conciliado 199

articulo_sin_codigo 173 · importe_sin_respaldo 104 · tasa_no_modelada 66 · importe_no_modelado 61
plazo_no_modelado 53 · limite_sin_modelar 41 · redondeo_encadenado 18 · excepcion_no_modelada 13
tasa_sin_respaldo 14 · edad_no_modelada 13 · porcentaje_divergente 6 · importe_divergente 4
escala_tramos_distintos 3 · fecha_sin_respaldo 2 · edad_divergente 1 · umbral_edad_contradicho 1
cita_sin_fuente 1
```

La primera ronda midió 885 eventos y 405 indicios: la diferencia son tres plazos que un
identificador con unidad (`leased_to_non_relatives_for_five_years`) sí modela, dos excepciones que
estaban declaradas antes del primer hecho de su scope y 93 apartados que la cobertura daba por
conciliados emparejando un importe con un porcentaje. El detalle está en
`docs/lg_auditoria_r2.md`.

**Cero errores no significa «verificado».** Significa que, con las reglas de §4.1, no hay ninguna
contradicción de frontera demostrable en `main`: los módulos escriben los dos lados de cada frontera
(`<=` y `>`) y las escalas copian los tipos de su tabla. Que el auditor sepa verlas lo demuestran
las mutaciones de `tests/normative/test_lg_auditoria.py`, no este recuento.

Límites conocidos, que hay que leer antes de usar el informe:

- **Los 400 indicios no son 400 defectos.** «Parcial» y «sin respaldo» en la cobertura significan
  «el código no repite esa cifra», que es lo normal en un importe calculado o en un mínimo que
  llega resuelto de otro módulo. El informe sirve para mirar, no para contar.
- **El vínculo es por valor, no por concepto.** «El artículo fija 2.400 y el módulo escribe 2.500»
  puede ser un defecto o un módulo que implementa otro apartado; por eso es indicio. Atar por
  concepto exigiría leer la intención del Coder, que es justo lo que el auditor no hace.
- **Un módulo implementa parte de un artículo.** Módulo y precepto no son biyectivos: la cobertura
  por apartado lo dice apartado a apartado, y el auditor no exige que un módulo cubra un artículo
  entero.
- **La escala se compara solo si es única en la región.** `state_gross_tax` declara la escala
  estatal y la de residentes en el extranjero en el mismo bloque: con dos escalas no se puede atar
  la tabla del artículo a una de ellas y no se compara.
- **`importe_sin_respaldo` y `tasa_sin_respaldo` son del módulo**, no del artículo: un importe de
  otra ley que el módulo aplica sin citarla aparece ahí.
- **No hay umbral de aceptación fijado** y no está enganchado a `check_repo.py`: es una herramienta
  de auditoría. Engancharlo exige decidir antes qué recuento de indicios es aceptable.

## 7. Tests

```bash
python3 tests/normative/test_lg_auditoria.py       # 45 tests, sin red y sin Catala
python3 tests/normative/test_lg_auditoria_r2.py    # 19 tests de la segunda ronda
pytest tests/normative/test_lg_auditoria*.py -q
```

Cada caso construye un repo mínimo de mentira (`sources/MANIFEST.json`, una fuente fijada y un
módulo) y fija: el contrato de las ocho claves y el `null` del dato que falta, las dos clases de
error con sus dos evidencias, cada indicio, las guardas contra el falso positivo (cuantificador
pegado al número, «durante al menos tres años» es plazo, notas `<small>` fuera, `Artículo 10 ter`,
`110%` frente a «10 por ciento», `ADR 002`), la cobertura por apartado, la instantánea pre2027 y la
CLI (JSON, filtros y códigos de salida). La clase `TestMutaciones` aplica, sobre un repo limpio que
primero se comprueba sin hallazgos, los operadores `comparador`, `umbral` y `tasa` de
`scripts/mutation_test.py` y exige que el auditor vea cada uno.

La segunda ronda (`tests/normative/test_lg_auditoria_r2.py`) fija además la inmutabilidad de las
entradas —también anidadas—, el determinismo con otra `PYTHONHASHSEED`, que toda evidencia de un
hallazgo sea `ruta:línea: «fragmento»` con el fragmento escrito en esa línea, y los tres falsos
respaldos que la primera ronda dejaba pasar: el plazo respaldado por un porcentaje del mismo
número, la fecha sin respaldo tapada por otra fecha del módulo y el importe conciliado con un
porcentaje. Los casos que siguen siendo dudas se publican como `indicio` con
`review_required: true`, nunca como `error`.
