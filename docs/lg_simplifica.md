# LG19 — auditoría de duplicación y complejidad de los siete `scripts/lg_*.py`

Ronda 2 de simplificación de la línea LG19. Este documento tiene dos partes y una sola fuente de
verdad:

1. **La medición** (§1–§3): qué se mide, cómo se reproduce y qué dicen las cifras de hoy.
2. **Los solapamientos entre módulos** (§4–§5): recomendaciones concretas, con ruta y línea, **por
   riesgo**, para que el Integrador aplique las de riesgo bajo sin esperar a otro diseño.

Base: `ef1140a1` (`origin/feat/lg19-integracion`). El alcance de esta ronda y su bitácora de
verificación están en [`lg_simplifica_r2.md`](lg_simplifica_r2.md); el medidor y sus pruebas, en
[`tests/normative/test_lg_simplifica_r2.py`](../tests/normative/test_lg_simplifica_r2.py).

> **Qué se ha tocado y qué no.** Solo `scripts/lg_temporal.py` (§6). Los otros seis módulos, el
> registro `scripts/normative_impact.py`, `sources/` y `src/` no se han modificado: sus
> recomendaciones son propuestas para que las aplique el Integrador.

## 1. La medición, reproducible

El repo no trae `radon`, `ruff` ni `pyflakes` y la línea es stdlib pura, así que el medidor vive en
el test de esta ronda y usa solo `ast` y `tokenize`. Se reproduce entero con:

```bash
python3 tests/normative/test_lg_simplifica_r2.py                       # informe de los siete módulos
python3 -m unittest tests.normative.test_lg_simplifica_r2 -v           # el medidor, a prueba
```

Las cifras de §2 y §3 salen de la primera orden (Python 3.13.15, el del contenedor de la ronda).
El medidor se autocomprueba sobre ficheros sintéticos: dos copias con los nombres cambiados son
duplicación y un `for` frente a un `while` anidado no lo son (`MedidorTests`), de modo que las
cifras no dependen de la buena fe de quien las escribe.

### 1.1 Duplicación en ventana de líneas (`duplicated_pct`)

- Solo cuentan **líneas significativas**: se excluyen blancos, comentarios y docstrings (son prosa,
  no código duplicable), y la profundidad de indentación entra en la huella — el mismo código a otro
  nivel de anidamiento no es la misma línea.
- La huella es **de tipo 2**: nombres, números y literales se enmascaran (`$id`, `$num`, `$str`), así
  que `total += item` y `acumulado += elemento` son la misma línea. Es lo que hace visible el
  copia-pega con los nombres cambiados.
- Una **ventana** son `WINDOW = 8` líneas significativas consecutivas. Una ventana con menos de
  `MIN_WINDOW_TOKENS = 40` tokens reales no cuenta (si no, `return None` y `self.x = x` inundarían
  el informe).
- `duplicated_pct` = líneas distintas cubiertas por alguna ventana repetida / líneas significativas.
  Las ventanas se solapan por construcción; el porcentaje cuenta líneas distintas, no ventanas.

Límite conocido del medidor: en Python 3.12 una f-string es un solo `STRING` y en 3.13+ llega partida
en `FSTRING_*`, así que el **recuento de tokens** por línea cambia entre versiones. Por eso el test
fija la composición de la ventana y los topes de complejidad (que son AST, estables), pero **no**
cifras exactas de tokens: las cifras de este documento son las de Python 3.13.15.

### 1.2 Esquemas de registro repetidos (`esquemas`)

`repeated_schemas()` cuenta los diccionarios de **cuatro o más claves** cuyo conjunto de claves
aparece más de una vez en el fichero. Es la duplicación que domina en esta línea y que la ventana de
líneas **no ve**, porque los valores cambian aunque el registro sea el mismo: el registro de una
laguna, de una fase o de un evento se escribe entero en cada punto donde se emite.

### 1.3 Complejidad (`CCmáx`, anidamiento, longitud)

Complejidad ciclomática por función, con la regla de `mccabe` y dos añadidos explícitos, para que el
número no dependa de la herramienta:

| Suma | Nodo |
| :--- | :--- |
| +1 | `if`, `if` en expresión (`IfExp`), `for`, `async for`, `while`, `except`, `async with`, `case` |
| +1 por operando extra | `BoolOp` (`a and b and c` → +2) |
| +1 por generador extra y +1 por cada `if` de filtro | comprensiones (`[x for x in y if z]` → +2) |
| +0 | `with` (convención `mccabe`: no es una rama), `assert`, `try` sin `except` |

`anidamiento` es la profundidad máxima de bloques de control dentro de la función; `longitud` son
líneas de código fuente entre el `def` y el final.

## 2. Foto de los siete módulos (base `ef1140a1`)

| Fichero | Líneas | Código | dup % | Líneas dup. | Esquemas | Funciones | CC máx | >60 líneas |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `scripts/lg_auditoria.py` | 2435 | 1967 | **10.1** | 198 | **27** | 53 | **128** | 5 |
| `scripts/lg_backlog.py` | 2367 | 1859 | 1.3 | 25 | 2 | 67 | **98** | 2 |
| `scripts/lg_cola.py` | 1363 | 1059 | 1.5 | 16 | 2 | 34 | 56 | 5 |
| `scripts/lg_grafo.py` | 1951 | 1488 | 1.9 | 29 | 13 | 61 | 45 | 6 |
| `scripts/lg_integracion.py` | 1917 | 1418 | 1.1 | 16 | 3 | 57 | 38 | 6 |
| `scripts/lg_monitor.py` | 2221 | 1803 | 2.3 | 42 | 6 | 87 | 31 | 7 |
| `scripts/lg_temporal.py` | **1794** | 1490 | 5.0 | 75 | **27** | 60 | **79** | 6 |
| **Total** | **14 048** | **11 084** | **3.6** | **401** | **80** | **419** | — | **37** |

Funciones con `CC > 20`: **26** de 419. Con `CC > 10`: 69. Las cinco peores, con su línea:

| CC | Líneas | Anid. | Dónde |
| ---: | ---: | ---: | :--- |
| 128 | 573 | 4 | `scripts/lg_auditoria.py:1305` `auditar_articulo` |
| 98 | 432 | 8 | `scripts/lg_backlog.py:1601` `build_inventory` |
| 79 | 381 | 8 | `scripts/lg_temporal.py:1214` `resolve` (era 96 / 458 antes de esta ronda) |
| 56 | 178 | 5 | `scripts/lg_cola.py:491` `validate_event` |
| 54 | 202 | 5 | `scripts/lg_cola.py:978` `run` |

## 3. Qué es «duplicación» en esta línea

El hallazgo principal de la medición es que **los siete módulos no se copian entre sí**. De 58
ventanas duplicadas en el corpus completo, solo **2 son entre ficheros distintos**, y son la misma
plantilla de tres líneas:

- `scripts/lg_backlog.py:1821-1832` ↔ `scripts/lg_temporal.py:1313-1322`

Leídas, no comparten lógica: las dos son un `algo.append({` seguido de cuatro o más líneas
`"clave": expresión`. Es una coincidencia de forma sintáctica (construir un registro y añadirlo a una
lista), no código copiado. **Conclusión: aquí no hay que perseguir copia-pega; lo que hay que
perseguir son dos cosas distintas:**

| Tipo de duplicación | Dónde | Cómo se ve | Riesgo que introduce |
| :--- | :--- | :--- | :--- |
| **A. Esquema de registro repetido** *dentro* de un módulo | `lg_auditoria.py` (27 instancias), `lg_temporal.py` (27), `lg_grafo.py` (13) | El mismo registro de 5–8 claves escrito entero en cada punto de emisión | Al cambiar una clave hay que acertar en N sitios; el JSON se publica sin ordenar claves, así que una clave olvidada cambia la salida |
| **B. Ayudante con el mismo nombre y contrato distinto** *entre* módulos | `validate_event`, `load_manifest`, `strip_accents`, `as_dict` | Tres o cuatro funciones homónimas con reglas que no coinciden | Un evento válido para un módulo no lo es para otro, y nadie lo detecta porque cada test prueba el suyo |

El tipo B es el arriesgado: son tres implementaciones del **mismo contrato** que ya han divergido.

## 4. Solapamientos entre módulos, por riesgo

Cada hallazgo lleva: qué se solapa, dónde exactamente, por qué es un riesgo, qué hacer, con qué
riesgo y con qué prueba. **R1–R3 son de riesgo bajo** y se pueden aplicar sin rediseño; **R4–R6**
necesitan una decisión (ADR o ticket) antes de tocar código.

### R1 — `validate_event`: tres validadores del mismo sobre, ya divergentes — riesgo **alto**, arreglo en dos pasos

| Dónde | Qué es |
| :--- | :--- |
| `scripts/lg_integracion.py:249` (87 líneas, CC 38) | Validador **genérico** del sobre: `REQUIRED_KEYS` (212), `KINDS` (213), rango `TAX_YEAR_MIN..MAX = 1900..2100` (212-213). «No normaliza nada». |
| `scripts/lg_cola.py:491` (178 líneas, CC 56) | Valida **y normaliza**; exige `MANIFEST` para fijar el commit (598) y devuelve `spec`. |
| `scripts/lg_monitor.py:848` (22 líneas, CC 13) | Valida **solo su propio** sobre: `kind` debe ser exactamente `monitor` (855). |

Las reglas no coinciden, y las diferencias no están declaradas:

| Regla | `lg_integracion.py:249` | `lg_cola.py:491` | `lg_monitor.py:848` |
| :--- | :--- | :--- | :--- |
| Claves ausentes | ERROR por clave de `REQUIRED_KEYS` | campo a campo, sin exigir el sobre completo | ERROR por clave de `EVENT_KEYS` (851) |
| Claves desconocidas | AVISO `campo_desconocido` (271) | no comprueba | no comprueba |
| `kind` | debe estar en `KINDS` (277) | se normaliza | debe ser `monitor` (855) |
| Rango de `tax_year` | `[1900, 2100]` → **ERROR** (303) | solo «entero o null» (528) | solo `int` (861) |
| `tax_year` booleano | ERROR (298) | ERROR (528) | **acepta** (`isinstance(True, int)`) |
| `evidence` vacía | **AVISO** (321) | **motivo que bloquea** (553) | no comprueba |
| `review_required: null` | ERROR (328) | **se toma como `False`** (555-560) | ERROR (866) |
| `source_commit` | SHA-1, 40 hex (309) | 40 **o 64** hex (533) | solo `str` (857) |
| ¿Necesita `MANIFEST`? | no | sí (598) | no |

Es decir: un `tax_year` de 1500 bloquea en Integración y pasa en cola y monitor; un evento sin
evidencia bloquea en cola y solo avisa en Integración; `review_required: null` es `False` para cola y
error para las otras dos.

**Recomendación (paso 1, riesgo bajo, sin tocar código de producción).** Un test de paridad
`tests/normative/test_lg_contrato_paridad.py` que pase **el mismo juego de eventos** por los tres
validadores y fije en una tabla qué acepta y qué rechaza cada uno. Congela la divergencia actual y
convierte cualquier cambio futuro en un fallo visible. Es exactamente el patrón que
`lg_integracion.py contract` ya usa para los seis módulos.

**Recomendación (paso 2, riesgo medio, necesita decisión).** Extraer `scripts/lg_contrato.py` con
**una** función `validar_sobre(evento, *, kinds, rango_tax_year, exigir_evidencia)` y dejar que cada
módulo pase sus opciones. Antes hay que decidir en un ADR tres cosas que hoy son accidentes: si el
rango de `tax_year` es del contrato o de Integración; si `evidence` vacía bloquea o avisa; y si
`review_required` admite `null`. Regla de `AGENTS.md` §14: el que pierde es el módulo, no la
puerta — la tabla del test de paridad es la que manda.

### R2 — `load_manifest`: tres «no hay MANIFEST» distintos — riesgo **medio**

| Dónde | Si falta `sources/MANIFEST.json` | Devuelve |
| :--- | :--- | :--- |
| `scripts/lg_backlog.py:479` (31 líneas, CC 10) | silencio: lista vacía | `list[Norm]`, con `title` resuelto del fichero |
| `scripts/lg_integracion.py:738` (10 líneas, CC 3) | silencio: `None` | `ManifestIndex \| None` |
| `scripts/lg_monitor.py:420` (11 líneas, CC 5) | **excepción** `MonitorError` | `dict` validado (exige la lista `norms`) |
| `scripts/lg_temporal.py:165` `_leer_manifest` | silencio: `{}` | `dict` |

Cuatro políticas de ausencia para el mismo fichero. En la CLI eso son códigos de salida distintos
para el mismo árbol roto: monitor sale con error y los otros tres dicen «no hay normas».

**Recomendación (riesgo bajo).** No unificar la firma —cada módulo necesita una forma distinta— pero
sí **fijar el contrato de ausencia** en un test (`docs/lg_*.md` ya lo describe en prosa; hoy no hay
nada que lo ejecute) y añadir al README de la línea una tabla «qué hace cada módulo si falta el
MANIFEST». Aplicable por el Integrador sin tocar lógica.

### R3 — `strip_accents`: tres normalizaciones con criterios distintos — riesgo **medio**

| Dónde | Implementación | ¿Minúsculas? |
| :--- | :--- | :--- |
| `scripts/normative_impact.py:132` | `NFD`, quita `Mn`, `.lower()` | sí |
| `scripts/lg_backlog.py:174` | `NFKD`, `str.translate(_ACCENT_MAP)` (168-171: incluye `ç`, `ñ`, `ü`), `.lower().strip()` | sí |
| `scripts/lg_cola.py:133` | `NFKD`, quita `combining`, **sin** `.lower()` | **no** |

La misma función, tres comportamientos: cola **conserva el caso** y backlog colapsa `ç`/`ñ` además de
las tildes. Como se usan para casar alias y palabras del BOE, una diferencia aquí es una cita que
casa en un módulo y no en otro — y el test de cada módulo no lo ve porque solo prueba el suyo.

**Recomendación (riesgo medio, decisión pequeña).** Mover las tres a una sola en
`scripts/normative_impact.py` (que ya es el registro compartido) con dos variantes explícitas:
`strip_accents(texto)` para comparar (minúsculas) y `strip_accents_case(texto)` para mostrar. Antes
hay que comprobar con `docs/SYMBOLS_INDEX.md` quién depende de que cola preserve el caso: es el único
de los tres que lo hace y puede ser intencionado. Mientras no se decida, un test que compare las tres
sobre un juego de palabras (`Ç`, `ñ`, `Á`, `ü`) deja la divergencia a la vista.

### R4 — Arranque de CLI: `build_parser` (5), `main` (7) y `run` (7) — riesgo **bajo**, valor **bajo**

`build_parser` en `lg_backlog.py:2303`, `lg_cola.py:1297`, `lg_grafo.py:1916`,
`lg_integracion.py:1843`, `lg_monitor.py:2009`; `main` en `lg_auditoria.py:2353`,
`lg_backlog.py:2340`, `lg_cola.py:1329`, `lg_grafo.py:1945`, `lg_integracion.py:1902`,
`lg_monitor.py:2194`, `lg_temporal.py:1741`; `run` en `lg_auditoria.py:2308`,
`lg_backlog.py:2241`, `lg_cola.py:978`, `lg_grafo.py:1652`, `lg_integracion.py:1639`,
`lg_monitor.py:1639`, `lg_temporal.py:1597`.

Son siete CLIs con banderas distintas y salidas distintas: el nombre coincide, el contrato no. La
medición no encuentra copia-pega entre ellos (R3 de §3), así que **extraer un `main` común costaría
más de lo que ahorra**. No se recomienda tocarlo. Lo que sí conviene es que `docs/lg_*.md` siga
documentando por módulo su tabla de banderas y códigos de salida, que es lo que hoy hace bien.

### R5 — `as_dict` de dataclasses: cuatro serializadores — riesgo **bajo**

`lg_grafo.py:795`, `lg_integracion.py:454`, `lg_integracion.py:943`, `lg_monitor.py:364`. Cada uno
serializa **su** dataclass; no hay nada compartido que extraer (una función genérica
`dataclasses.asdict` perdería el orden y los nombres calculados que cada uno fija a mano). No se
recomienda tocarlo.

### R6 — Complejidad: dos funciones fuera de escala — riesgo **alto** si se tocan sin red

| Dónde | CC | Líneas | Qué se recomienda |
| :--- | ---: | ---: | :--- |
| `scripts/lg_auditoria.py:1305` `auditar_articulo` | 128 | 573 | Es el doble de grande que el `resolve` que esta ronda ha bajado a 79/381. Tiene la misma forma: un bloque por comprobación con su registro repetido. Admite el mismo tratamiento que §6 (extraer el registro a un ayudante, sin cambiar salida). **No** en esta ronda: 573 líneas de auditoría no se tocan sin un test de igualdad byte a byte como el de §6. |
| `scripts/lg_backlog.py:1601` `build_inventory` | 98 | 432 | Idem. Antes de tocarlo hace falta el mismo golden: `run()` sobre el corpus real y `cmp` del JSON. |

Estas dos son el trabajo pendiente natural de la ronda 3, con el método de §6.6.

## 5. Priorización para el Integrador

| # | Acción | Riesgo | Esfuerzo | Qué se gana | ¿Ahora? |
| :--- | :--- | :--- | :--- | :--- | :--- |
| R1.1 | Test de paridad de los tres `validate_event` | **bajo** | 1 fichero nuevo | Congela la divergencia; cualquier cambio se ve | **sí** |
| R2.1 | Test del contrato de ausencia de `MANIFEST` (4 módulos) | **bajo** | 1 test | Fija los códigos de salida ante árbol roto | **sí** |
| R2.2 | Tabla «qué hace cada módulo sin MANIFEST» en el README de la línea | **bajo** | prosa | Documenta lo que hoy es accidente | **sí** |
| R3.1 | Test que compara las tres `strip_accents` sobre `Ç ñ Á ü` | **bajo** | 1 test | Deja la divergencia a la vista | **sí** |
| R3.2 | Unificar `strip_accents` con variante de caso | medio | 3 ficheros | Una sola normalización | tras decidir |
| R1.2 | `scripts/lg_contrato.py` con un validador parametrizado | medio | 1 fichero + 3 llamadas | Un contrato, no tres | tras ADR |
| R6.1 | Bajar `auditar_articulo` (128/573) con el método de §6 | alto | ticket | −200 líneas, CC −40 | ronda 3 |
| R6.2 | Bajar `build_inventory` (98/432) ídem | alto | ticket | −120 líneas | ronda 3 |
| R4, R5 | No tocar | — | — | El nombre coincide, el contrato no | no |

El orden de la tabla es el de aplicación, no el de importancia: **las cuatro primeras son tests, no
refactorizaciones**. Añaden la red que hoy falta para que las de riesgo medio se puedan hacer sin
miedo, y no cambian ni una línea de los seis módulos.

## 6. Lo aplicado en esta ronda: `scripts/lg_temporal.py`

Cinco simplificaciones, todas de **tipo A** (§3): el mismo registro escrito N veces pasa a escribirse
una vez, sin cambiar ninguna salida.

| # | Qué se ha juntado | Antes | Después |
| :--- | :--- | :--- | :--- |
| 1 | `_devengo(tax_year, as_of)`: la fecha de la consulta | 4 expresiones idénticas en `_seleccionar`, `_simular_reformas` y `resolve` | 1 ayudante + 4 llamadas |
| 2 | `_anotar_laguna(...)`: laguna + su motivo de revisión | 7 bloques de 9-13 líneas, uno con `motivo_revision` distinto | 1 ayudante + 7 llamadas |
| 3 | `_sin_redaccion(...)` y `_vigente(...)` dentro de `_fases` | 4 + 3 bloques del registro de fase | 2 ayudantes anidados + 7 llamadas |
| 4 | `_evidencia_de_la_redaccion(...)`: los hechos citables | 45 líneas dentro de `resolve` | 1 función + 1 llamada |
| 5 | `_heading_precepto`: el registro del precepto | dos `return` casi idénticos (`único` / numerado) | un `return` con `numero` calculado |
| 6 | Deduplicación de `evidence` | bucle con `in` sobre lista (O(n²)) | `dict.fromkeys` conservando el orden |

### 6.1 Efecto medido

| Métrica | Antes | Después | Δ |
| :--- | ---: | ---: | ---: |
| Líneas del fichero | 1826 | **1794** | −32 |
| Líneas de código | 1534 | **1490** | −44 |
| `resolve`: líneas / CC | 458 / 96 | **381 / 79** | −77 / −17 |
| `_fases`: líneas | 163 | **137** | −26 |
| Instancias de esquema repetido | 39 | **27** | −12 (−31 %) |
| Ventanas duplicadas (§1.1) | 4.9 % | 5.0 % | sin cambio real: 75 líneas antes y después |

La última fila es la honesta: la duplicación **adyacente** no baja, porque lo que se ha quitado no
eran tramos de 8 líneas iguales sino registros con los valores cambiados. Lo que baja es lo que mide
§1.2 (−31 % de instancias de esquema) y el tamaño de las dos funciones que más pesaban.

### 6.2 Cómo se ha comprobado (no basta con «los tests pasan»)

La salida de `lg_temporal.py` es un JSON que se publica, así que la prueba es de **igualdad de
bytes**, incluido el orden de las claves (la CLI imprime sin ordenar y una clave movida cambia el
fichero que lee el Integrador):

```bash
# 1. La versión de la base, aparte
mkdir -p /tmp/base/scripts && git show HEAD:scripts/lg_temporal.py > /tmp/base/scripts/lg_temporal.py
git show HEAD:scripts/normative_impact.py > /tmp/base/scripts/normative_impact.py

# 2. Misma entrada, dos implementaciones
(cd /tmp/base && python3 scripts/lg_temporal.py --root "$PWD" --cases --pretty > /tmp/base.json)
python3 scripts/lg_temporal.py --root . --cases --pretty > /tmp/nuevo.json
cmp /tmp/base.json /tmp/nuevo.json && echo IDENTICO     # 106 929 bytes, byte a byte

# 3. Casos de frontera que los seis casos de referencia no tocan
#    (tax_year no entero, precepto ilegible, norma no fijada, reforma ilegible, as_enacted, DA 61.ª)
python3 /tmp/lgsim/extra_cases.py /tmp/base/scripts "$PWD" > /tmp/extra_base.json
python3 /tmp/lgsim/extra_cases.py scripts "$PWD"          > /tmp/extra_nuevo.json
cmp /tmp/extra_base.json /tmp/extra_nuevo.json && echo IDENTICO   # 82 545 bytes

# 4. La suite de la línea, entera
python3 -m unittest discover -s tests/normative -p "test_lg_*.py"   # 369 tests, OK
```

Las tres pruebas están en verde con el código de este documento. El test permanente de la
simplificación no es el `cmp` —que necesita la versión vieja— sino `EquivalenciaTests` en
`tests/normative/test_lg_simplifica_r2.py`: compara cada ayudante nuevo con la forma que sustituye,
fija el **orden de las claves** de la laguna y de la fase, y fija el texto exacto de la evidencia.

### 6.3 Presupuesto que no se puede degradar

`PresupuestoTemporalTests` fija cotas superiores, no igualdades, para que una ronda futura que baje
más siga pasando: fichero ≤ 1800 líneas, ninguna función con `CC > 80`, ninguna de más de 390 líneas,
y el esquema de laguna en ≤ 2 instancias (el ayudante y el caso `periodo_del_ejercicio_sin_redaccion_fijada`,
que tiene `review_required: False` y se deja a propósito).

## 7. Lo que no se ha tocado

- `scripts/lg_auditoria.py`, `lg_backlog.py`, `lg_cola.py`, `lg_grafo.py`, `lg_integracion.py`,
  `lg_monitor.py`: intactos. Sus hallazgos son §4, para el Integrador.
- `scripts/normative_impact.py`: intacto. `lg_temporal.py` lo reutiliza; no se ha duplicado nada suyo.
- `sources/`, `src/`, `clerk.toml`, colas reales, procesos y datos privados: intactos.
- Nada de este documento propone unificar por unificar: R4 y R5 están aquí para decir que **no** se
  toquen.
