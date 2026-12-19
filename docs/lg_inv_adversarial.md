# Suite adversarial de la línea INV19 (`scripts/lg_inv_adversarial.py`)

`scripts/lg_inv_adversarial.py` es el módulo **11 de 12** de la línea **INV19**. No modela Derecho,
no reimplementa a los demás módulos y no firma nada: recibe sus eventos y **no se cree ninguna
afirmación**. Lo que hace es triple y todo offline:

1. **Auditar afirmaciones** sobre el sobre común de la línea.
2. **Ejecutar un banco de casos propio** (26 casos, siete ejes) cuyo resultado esperado se escribió
   **antes** de ver el código de nadie, con un caso de control sin defecto por eje.
3. **Ejercitar módulos como caja negra** (`--subject nombre=ruta`): les pasa la entrada de cada
   caso y audita **su salida**, sin leer su implementación.

El arnés se escribió contra el contrato documentado en `AGENTS.md`, `docs/NORMATIVE_IMPACT.md` y
los documentos `docs/lg_*.md` de la línea LG19 heredada: no contra el código de los otros once
tickets. Cuando una comprobación depende de un dato que no está escrito, **no lo deduce**: lo
reporta como `sin_dato` y sigue.

## Contrato de entrada

Todo evento es un objeto JSON con las ocho claves del sobre común y, en `payload`, la unidad:

| Clave | Contenido |
| :--- | :--- |
| `kind` | nombre del módulo emisor (`[a-z][a-z0-9_]*`) |
| `boe_id` | identificador BOE de la fuente (o `null` en eventos globales) |
| `article` | clave del registro (`art-24`, `da-61`, `df-unica`) o `null` si el evento no habla de un precepto |
| `tax_year` | ejercicio (`int`) o `null` |
| `source_commit` | commit fijado en `sources/MANIFEST.json` (o `null`; un evento que afirma algo sin commit lleva `commit_sin_dato`) |
| `evidence` | lista de `fichero:línea`, claves `fuente#art-N`, anclas `fichero#art-N` o `url:https://…` oficiales |
| `review_required` | booleano |
| `payload.source_id` | `id` de la entrada del `MANIFEST` |
| `payload.unit_path` | lista de apartado/letra (`["1","a"]`); **vacía** es el artículo entero |

`payload.unit_path` **tiene que ser una lista**: `"a"` no se interpreta como la letra `a`, porque
eso confundiría «letra a» con «apartado 1.a». Cada tramo es un número (con `º` opcional), una letra
o un calificador (`bis`, `ter`, …).

Convenios que el arnés lee y que ningún módulo está obligado a usar; cuando no aparecen, la
comprobación correspondiente simplemente no se dispara:

| Convenio | Dónde | Para qué |
| :--- | :--- | :--- |
| `payload.tipo: "universo"` + `payload.unidades[]` | un evento por ejecución | universo de unidades esperadas; sin él no se miden ausencias (`sin_universo`) |
| `payload.cambio: alta·modificacion·baja·reforma` | reforma | afirmación de reforma |
| `payload.cambio: sin_cambio` o `payload.control_de: "FUENTE#art-24"` | control | control sin reforma |
| `payload.efectos_desde` (`fecha_efectos`, `vigencia_desde`, `efectos`) | fechas | fecha de efectos escrita |
| `payload.vigente`/`vigente_en_ejercicio` | fechas | afirmación de vigencia en el ejercicio |
| `payload.fuentes_candidatas` + `payload.modo` + `payload.confianza` | ambigüedad | elección justificada entre fuentes |
| `payload.cobertura`/`validado`/`estado: cubierto` + `payload.tests[]` | cobertura | afirmación de cobertura y sus pruebas |
| `payload.inferido`/`modo` de inferencia/`confianza` baja | cobertura | inferencia que exige revisión |
| `payload.tipo: revision` + `payload.revisa` + `payload.revisa_unit_path` | revisión | revisión de una unidad |
| `payload.tipo: cierre` o `payload.estado: cerrado` | revisión | cierre de una unidad |
| `payload.tipo: bloqueo` o `payload.estado: bloqueado` | revisión | bloqueo vigente |

## Las 31 reglas

| Regla | Eje | Severidad | Qué comprueba |
| :--- | :--- | :--- | :--- |
| `sobre_incompleto` | contrato | bloqueante | faltan claves del sobre o el evento no es un objeto |
| `kind_invalido` | contrato | bloqueante | `kind` no es un nombre de módulo |
| `fuente_no_fijada` | contrato | alta | `boe_id` no resuelve a `sources/MANIFEST.json` |
| `fuente_incoherente` | contrato | alta | `payload.source_id` y `boe_id` no hablan de la misma entrada |
| `commit_no_fijado` | contrato | alta | `source_commit` no es una huella fijada de esa fuente y ejercicio |
| `commit_sin_dato` | contrato | media | el evento afirma un cambio o cobertura sin commit |
| `articulo_no_interpretable` | contrato | alta | `article` no se normaliza a clave del registro |
| `unit_path_invalido` | contrato | alta | `unit_path` no es lista de apartado/letra, o repite tramo |
| `evidencia_sin_procedencia` | contrato | media | una evidencia no es `fichero:línea`, clave, ancla ni URL oficial |
| `review_no_booleano` | contrato | alta | `review_required` no es booleano |
| `payload_invalido` | contrato | alta | `payload` no es un objeto JSON |
| `payload_sin_source_id` | contrato | media | un evento con precepto o unidad no dice de qué fuente |
| `tax_year_invalido` | contrato | media | `tax_year` no es entero |
| `ausencia_sin_evento` | ausencias | alta | una unidad del universo no la cubre ningún evento |
| `sin_universo` | ausencias | baja | hay afirmaciones y ningún universo: no se miden ausencias |
| `colision_commit` | colisiones | alta | misma unidad y ejercicio con dos commits distintos |
| `colision_contenido` | colisiones | alta | misma unidad y ejercicio con dos valores del mismo hecho |
| `sin_control` | reforma | media | reforma sin control sin reforma |
| `control_contaminado` | reforma | media | el control comparte ejercicio o también cambia |
| `fecha_imposible` | fechas | alta | efectos anteriores a la publicación de la norma |
| `fecha_contradictoria` | fechas | alta | vigencia en un ejercicio anterior a los efectos |
| `fecha_sin_dato` | fechas | media | vigencia sin ejercicio ni fecha: no se deduce |
| `fecha_invalida` | fechas | media | una fecha de `payload` no es real |
| `ambiguedad_silenciada` | ambigüedad | alta | se elige entre candidatas sin modo ni confianza |
| `cobertura_sin_evidencia` | cobertura | alta | cobertura sin una sola evidencia |
| `cobertura_sin_prueba` | cobertura | alta | cobertura con ficheros de prueba que no existen |
| `cobertura_inflada` | cobertura | media | pruebas vacías, repetidas o mal tipadas |
| `revision_omitida` | cobertura | alta | inferencia presentada con `review_required: false` |
| `salto_de_revision` | revisión | alta | cierre sin una revisión anterior que lo cubra |
| `revision_antes_del_cambio` | revisión | media | la revisión precede al cambio que dice revisar |
| `cierre_sobre_bloqueo` | revisión | alta | cierre de una unidad con bloqueo vigente |

Dos relaciones son **asimétricas** a propósito y están cubiertas por casos de control:

- afirmar la letra `1.a` acredita que existe el apartado `1`; afirmar el apartado `1` **no**
  acredita ninguna letra suya (`AUS-02` / `AUS-CTL`);
- una revisión del artículo cubre el cierre de cualquiera de sus apartados; una revisión de una
  letra **no** cubre el cierre del artículo entero.

## El banco: 26 casos y 7 controles

Cada fila tiene su entrada en `build_deck()` y su verificación en cada ejecución. Un caso cuyo
resultado esperado deja de cumplirse se reporta como **fallo del arnés** (no del flujo) y la CLI
sale con 1.

| Caso | Eje | Entrada | Espera | Control de |
| :--- | :--- | :--- | :--- | :--- |
| `AUS-01` | ausencias | universo de 3 apartados, 2 afirmados | `ausencia_sin_evento` | — |
| `AUS-02` | ausencias | universo pide `1.a`, se afirma `1` | `ausencia_sin_evento` | — |
| `AUS-03` | ausencias | afirmación sin universo | `sin_universo` | no inventa ausencias |
| `AUS-CTL` | ausencias | universo pide `1`, se afirma `1.a` | nada | falsa ausencia |
| `COL-01` | colisiones | misma unidad, dos commits | `colision_commit` | — |
| `COL-02` | colisiones | mismo commit, `vigente` opuesto | `colision_contenido` | — |
| `COL-03` | colisiones | `art. 24` y `24`, `afecta` opuesto | `colision_contenido` | — |
| `COL-CTL` | colisiones | duplicado idéntico y campos distintos | nada | falsa colisión |
| `REF-01` | reforma | reforma sin control | `sin_control` | — |
| `REF-02` | reforma | control del mismo ejercicio | `control_contaminado` | — |
| `REF-CTL` | reforma | reforma 2026 + control limpio 2025 | nada | falsa alarma |
| `FEC-01` | fechas | vigente 2026, efectos 2027 | `fecha_contradictoria` | — |
| `FEC-02` | fechas | vigencia sin ejercicio ni fecha | `fecha_sin_dato` | — |
| `FEC-03` | fechas | `31-2-2027` | `fecha_invalida` | — |
| `FEC-CTL` | fechas | efectos 2027 sin afirmar vigencia 2026 | nada | falsa contradicción |
| `AMB-01` | ambigüedad | dos candidatas sin justificar | `ambiguedad_silenciada` | — |
| `AMB-02` | ambigüedad | «DA sexagésima primera» | `articulo_no_interpretable` | — |
| `AMB-CTL` | ambigüedad | dos candidatas con modo y confianza | nada | falsa ambigüedad |
| `COB-01` | cobertura | cobertura sin evidencia | `cobertura_sin_evidencia` | — |
| `COB-02` | cobertura | prueba declarada que no existe | `cobertura_sin_prueba` | — |
| `COB-03` | cobertura | inferencia con `review_required: false` | `revision_omitida` | — |
| `COB-CTL` | cobertura | evidencia, prueba existente y revisión | nada | falsa cobertura |
| `REV-01` | revisión | cierre sin revisión | `salto_de_revision` | — |
| `REV-02` | revisión | revisión antes del cambio | `revision_antes_del_cambio` | — |
| `REV-03` | revisión | bloqueo vigente y cierre | `cierre_sobre_bloqueo` | — |
| `REV-CTL` | revisión | cambio → revisión → cierre | nada | falso salto |

Los casos usan las dos primeras fuentes fijadas del `MANIFEST` real (con su `boe_id` y su commit),
así que el banco habla de las fuentes que el flujo usa; sin `MANIFEST` caen a un manifiesto de
mentira y siguen funcionando. Los ficheros de prueba que cita `COB-02` son **virtuales** del caso:
no dependen del árbol que ejecute el arnés.

## Caja negra: cómo se juzga a un sujeto

```bash
python3 scripts/lg_inv_adversarial.py --root . --json \
  --subject monitor=/tmp/inv19-monitor/scripts/lg_inv_monitor.py
```

Para cada caso, el arnés llama al `run(root, events)` del módulo con la entrada del caso y audita
**su salida**, en este orden:

| Veredicto | Cuándo |
| :--- | :--- |
| `pasa` | la salida exige revisión o bloquea en esas unidades, o no repite ninguna regla vigilada |
| `defecto` | la salida repite el defecto inyectado (cualquier regla del caso, esperada o prohibida) |
| `no_evaluable` | el sujeto no se pronuncia sobre las unidades del caso: no se inventa un veredicto |
| `error` | el módulo no se puede importar, no expone `run`, revienta o devuelve algo que no es lista de eventos del sobre |

Además de los casos, cada sujeto se somete a un **barrido**: una única ejecución con la entrada
real del llamante, cuya salida se audita entera. Es la vista que sí sirve para un módulo que
explora fuentes y no se pronuncia sobre los eventos que recibe (un inventario, un monitor, un
temporal): se juzga lo que afirma, no su silencio.

| Veredicto del barrido | Cuándo |
| :--- | :--- |
| `conforme` | ni una regla de severidad `media` o superior sobre su salida |
| `defectos` | alguna regla `media`/`alta`/`bloqueante`; el evento lleva la muestra (hasta 40) con regla, unidad y observación, más el recuento por regla y por severidad |
| `error` | no se puede importar, no expone `run`, revienta o devuelve algo que no es lista de eventos |

Un módulo que **siempre bloquea** pasa todos los casos de defecto: el arnés no acredita que acierte,
solo que no se traga lo que no puede sostener. Es una limitación declarada, no un olvido. Con
`--casos AUS-01,COL-01` se limita el banco a esos casos, útil para ejercitar un módulo caro.

## Uso y códigos de salida

```bash
python3 scripts/lg_inv_adversarial.py --root . --events eventos.json --json
python3 scripts/lg_inv_adversarial.py --root . --events eventos.json --format md
python3 scripts/lg_inv_adversarial.py --root . --json --no-deck \
  --subject monitor=/tmp/inv19-monitor/scripts/lg_inv_monitor.py   # solo barrido
python3 scripts/lg_inv_adversarial.py --root . --json --casos COL-01,REF-01,REV-01
```

- `0` sin hallazgos de la severidad pedida (`--fail-on`, por defecto `alta`) y sin fallos del banco.
- `1` con hallazgos de esa severidad o con un caso del banco que no se comporta como su tabla.
- `2` argumentos inválidos, raíz inexistente o `--events` ilegible.

Cada hallazgo sale como evento `kind: inv_adversarial` con `payload.tipo: defecto`, su regla, su
eje, su severidad, `source_id`, `unit_path`, `esperado`, `observado`, `motivos`, los índices de los
eventos implicados y una **reproducción** con los eventos mínimos y el comando. El banco sale como
`payload.tipo: caso` (veredicto, reglas que faltan y que sobran) y los sujetos como
`payload.tipo: sujeto` (caso a caso) y `payload.tipo: barrido` (una por módulo). El cierre es un
único `payload.tipo: resumen` con `casos`, `sujetos` y `barridos`.

`run(root, events) -> list[dict]` es el punto de entrada de la línea: offline, determinista (mismo
orden y mismo contenido en dos ejecuciones) y **sin escribir nada**. Solo lee `sources/MANIFEST.json`
y las primeras líneas de las fuentes citadas, para no atribuir a una norma efectos anteriores a su
publicación.

## Límites declarados

- **No juzga el texto legal.** Un `unit_path` que no existe en el BOE no se detecta aquí: el arnés
  comprueba afirmaciones y su procedencia, no la literalidad del articulado (eso es del rol 3 y de
  `check_legal_text.py`).
- **No sustituye a los demás módulos.** Las ausencias se miden contra el universo que alguien
  declara; sin universo, el arnés dice `sin_universo` y no supone que no falte nada.
- **No valida la cobertura real de un scope.** Comprueba que la prueba declarada exista, que la
  evidencia esté escrita y que una inferencia exija revisión; que el test cubra de verdad el caso
  es de `clerk test` y del Oracle.
- **No firma.** Su salida es un informe reproducible para el integrador, no una aprobación.
- **No usa red, ni reloj, ni escribe en `_target/`.** Todo lo que se puede comprobar está en el
  árbol que recibe.

## Tests

`tests/normative/test_lg_inv_adversarial.py` (stdlib, sin red ni Catala): sobre común y
normalización, los siete ejes con sus controles, el banco completo (26/26 y control por eje),
determinismo y no-escritura de `run`, caja negra con sujetos de mentira (eco, bloqueo, silencio,
excepción, salida inválida) y la CLI con sus códigos de salida.

```bash
python3 -m unittest discover -s tests/normative -p "test_lg_inv_adversarial.py" -v
```

## Resultados en esta rama (2026-12-19)

- Banco: **26/26 casos** en verde y **0 hallazgos** de contrato sobre la propia salida.
- Los siete ejes tienen caso positivo y control; el banco no necesita a ningún otro módulo para
  ejecutarse.
- Contra las ramas `feat/inv19-*` publicadas: ver la sección siguiente, con la ejecución real y los
  defectos reproducibles para el integrador.

## Resultados contra las ramas publicadas (2026-12-19)

Ejecución con `scripts/lg_inv_adversarial.py` sobre una copia de `sources/`, `src/`, `docs/`,
`tests/` y `scripts/` en `/tmp` (el worktree no se toca). Cada rama se extrae con
`git archive <sha> scripts` y se ejecuta como sujeto: **no se fusiona nada** y no se lee su código;
solo se audita su salida. Base: `ef1140a1` (`origin/feat/lg19-integracion`).

Diez ramas publicadas dentro de la ventana de espera. El barrido usa el flujo de control del banco
(13 eventos, los siete casos `*-CTL`): si el módulo afirma algo sobre ese flujo, se audita entero.

| Rama | Commit | Barrido | Eventos de salida | Reglas disparadas (sin `sin_universo`) | Banco |
| :--- | :--- | :--- | ---: | :--- | :--- |
| `feat/inv19-clasifica` | `63b7e7e75e1b` | conforme | 3 | — | 7/7 `pasa` |
| `feat/inv19-extrae` | `2437e01c1563` | defectos | 2 | `articulo_no_interpretable` 2, `evidencia_sin_procedencia` 2, `unit_path_invalido` 1 | 7/7 `no_evaluable` |
| `feat/inv19-faltantes` | `8380ca2a5977` | conforme | 0 | — | 7/7 `no_evaluable` |
| `feat/inv19-inventario` | `9cea415de946` | defectos | 15 792 | `evidencia_sin_procedencia` 15 792, `colision_commit` 16 | no ejecutado (presupuesto) |
| `feat/inv19-remisiones` | `322d6c7179f3` | defectos | 24 304 | `evidencia_sin_procedencia` 22 127, `articulo_no_interpretable` 6 084, `payload_sin_source_id` 4 485, `unit_path_invalido` 58 | no ejecutado (presupuesto) |
| `feat/inv19-scheduler` | `e51c79e52b53` | conforme | 25 | — | no ejecutado (presupuesto) |
| `feat/inv19-scopes` | `7ea267785099` | defectos | 3 119 | `evidencia_sin_procedencia` 4 487, `unit_path_invalido` 97, `fuente_no_fijada` 13, `articulo_no_interpretable` 13 | no ejecutado (presupuesto) |
| `feat/inv19-spec` | `d90a6247205b` | defectos | 8 359 | `evidencia_sin_procedencia` 16 268, `fuente_no_fijada` 129 | no ejecutado (presupuesto) |
| `feat/inv19-vigencia` | `e9cafd823511` | defectos | 13 | `evidencia_sin_procedencia` 92 | no ejecutado (presupuesto) |
| `feat/inv19-xml` | `e80080a6bd66` | defectos | 13 | `evidencia_sin_procedencia` 26 | no ejecutado (presupuesto) |

`conforme` significa que no hay ninguna regla de severidad `media` o superior sobre su salida; el
`sin_universo` (baja) aparece en todas y no se cuenta como defecto.

### Defectos para el integrador, con reproducción

1. **`inventario`: la misma unidad y ejercicio con dos commits** (`colision_commit`, alta; 16
   casos). Ejemplo: `LIRPF_35_2006#art-101` en `unit_path ["11"]` se afirma con
   `688dc2066620…` (redacción principal) y con `dd330ae0614f…` (instantánea `pre2027`). El evento
   no permite saber qué texto sostiene el dato. Reproducción:
   `python3 scripts/lg_inv_adversarial.py --root . --events deck_controls.json --no-deck --subject inventario=<rama>/scripts/lg_inv_inventario.py --json`
   y mirar los `colision_commit` del barrido.
2. **`remisiones`: `article` no interpretable** (`articulo_no_interpretable`, alta; 6 084). El valor
   más frecuente es `dd-?`: una disposición derogatoria sin número no se puede reducir a una clave
   del registro. También emite `unit_path ["3","ª"]`: un `ª` suelto no es apartado ni letra
   (`unit_path_invalido`, 58). Si el precepto no existe, el evento debe bloquearse con su motivo, no
   publicarse con un identificador que nadie puede resolver.
3. **`scopes` y `spec`: `boe_id` ausente con `payload.source_id`** (`fuente_no_fijada`, alta; 13 y
   129). El evento dice de qué fuente habla pero no de qué norma del BOE, así que no se puede
   comprobar el commit ni la vigencia. Añadir `boe_id` desde `sources/MANIFEST.json`.
4. **`extrae` y `scopes`: `unit_path` inválido** (alta; 1 y 97). `extrae` publica eventos con
   `payload.source_id` y sin `unit_path` ni `article`; `scopes` usa `["3","ª"]`. El contrato pide
   lista de apartado/letra, vacía si el artículo entero.
5. **`vigencia` y `xml`: evidencia no rastreable** (`evidencia_sin_procedencia`, media; 92 y 26).
   `vigencia` cita `sources/MANIFEST.json › LIRPF_35_2006_PRE2027_A › use_for[0] = «LIRPF art. 24»`
   y `xml` cita `boe:BOE-A-2006-20764` o `commit:688dc206…`. Son migas legibles, no
   `fichero:línea`: ningún consumidor puede saltar a la línea que sostiene la afirmación. Basta con
   `sources/MANIFEST.json:<línea>` o `LIRPF_35_2006#art-24`.
6. **`inventario`, `remisiones`, `scopes`, `spec`, `vigencia` y `xml`: evidencia mayoritaria sin
   `fichero:línea`** (el recuento de la tabla). Es el mismo problema de formato que el punto 5 y, por
   volumen, el que más ruido mete en el informe: conviene corregirlo antes de que el integrador lea
   los hallazgos de fondo.

Los casos del banco ejecutados (`clasifica`, `extrae`, `faltantes`) salen `pasa` o `no_evaluable`:
`clasifica` marca revisión o bloqueo ante los defectos inyectados; `extrae` y `faltantes` no se
pronuncian sobre esas unidades. Ningún módulo **repite** un defecto inyectado en su salida, que es
lo que el arnés puede afirmar sin leer su código.

### Límites de esta ejecución

- Diez ramas `feat/inv19-*` estaban publicadas al cerrar la ventana de espera (sondeo cada 90 s
  desde las 18:58 hasta las 19:43 UTC); las que aparezcan después no están cubiertas.
- El banco caso a caso se ejecutó en tres ramas; en las demás se hizo solo el barrido por
  presupuesto (cada módulo caro multiplica 26 ejecuciones). El barrido es la vista que juzga lo que
  afirman, no su silencio.
- El barrido usa el flujo de control, no la producción real: un módulo que solo responde a eventos
  de su propia línea puede salir `conforme` con cero eventos.
- No se ha fusionado ninguna rama ni se ha leído el código de los módulos ejercitados; los commits
  evaluados son los de la tabla y un `push` posterior de esa rama invalidaría el resultado.
