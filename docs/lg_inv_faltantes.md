# Unidades faltantes por ejercicio (INV19)

`scripts/lg_inv_faltantes.py` es el módulo **`inv_faltantes`** de la línea INV19: cruza lo que
dicen los otros tres módulos (`inv_inventario`, `inv_clasifica` e `inv_scopes`) y devuelve el
**backlog de unidades faltantes** de cada ejercicio, priorizado por dependencias y con evidencia
(`fichero:línea`). Cumple el contrato común de la línea (`run(root, events) -> list[dict]`,
offline, puro, stdlib pura y CLI JSON).

No lee el BOE, no lee `src/` y no ejecuta Catala. Su trabajo es el **cruce**, y su regla es una
sola: *lo que un módulo no ha dicho no se rellena a mano*. Un cruce que elige en silencio no es un
cruce; es un promedio.

## 1. Quién aporta qué

| Entrada (`kind`) | Qué se lee | Qué **no** se le pide | Si falta |
| :--- | :--- | :--- | :--- |
| `inv_inventario` | el **universo** de unidades (una por evento), su `estado`/`eje`, su `cuenta` y sus `gaps` | que decida la cobertura final | no hay universo: no se emite nada |
| `inv_clasifica` | las **etiquetas** de cada unidad (`calculo`, `definicion`, `condicion`, `excepcion`, `tramite`, `remision`, `revision`) | que ordene ni que priorice | se pierden los ejes |
| `inv_scopes` | la **implementación**: qué unidad tiene un `scope` con cuerpo, y qué unidad no la reclama nadie | que dictamine el estado del inventario | la cobertura es solo la del inventario |

Se aceptan además los alias cortos `inventario`, `clasifica` y `scopes`/`scope`/`cobertura`. Un
`kind` ajeno a la línea no se interpreta: se cuenta en `otros` del resumen.

El cruce, en las dos direcciones que importan:

1. **Cobertura.** Una unidad está cubierta si `inv_scopes` la declara con un `scope` de cuerpo
   implementado **o** si `inv_inventario` la da por `completa`/`formalizado`. Si los dos no
   coinciden, la unidad sale cubierta (nunca se degrada una cobertura con evidencia) y la
   discrepancia queda a la vista en `desacuerdos` del resumen y en el motivo
   `desacuerdo_inventario_scopes`. En el corpus de hoy son **138 divergencias reales**.
2. **Promesa frente a cobertura.** Un vínculo de `inv_scopes` con `implementacion.cuerpo`
   distinto de `implementado` **no cubre**: es una promesa. La unidad sigue faltante, con el
   motivo `scope_sin_cuerpo` y la promesa listada en `promesas` del resumen (hoy: 34).
3. **Exclusión.** Una exclusión justificada del inventario (`eje: exclusion`, `excluido_por` con
   evidencia) saca la unidad del denominador **solo si trae evidencia** y **nunca** tapa una
   cobertura. Sin evidencia, la unidad sigue faltante y el evento pide revisión
   (`exclusion_sin_evidencia`).

## 2. Unidades y `unit_path`

La unidad es el par `(article, unit_path)`; `article` es la clave del registro (`art-24`, `da-61`,
`dt-9`, `dd-2`, `df-unica`).

| `unit_path` | Unidad | `unit_label` |
| :--- | :--- | :--- |
| `[]` | el precepto entero | `art. 24` |
| `["3"]` | el apartado 3 | `art. 24.3` |
| `["3", "a"]` | la letra a) del apartado 3 | `art. 24.3.a)` |

Se normaliza desde `["3","a"]`, `"3.a"`, `"3.a)"`, `"3/a"` o `{"apartado": "3", "letra": "a"}`. Un
identificador ilegible **no se interpreta**: va a `no_interpretadas` con su motivo y jamás se
cuenta como cubierta. Un ordinal en palabras (`disposición adicional sexagésima primera`) tampoco
se convierte en número: el evento se rechaza con `articulo_no_interpretable`, igual que la cola de
la línea.

## 3. Las tres categorías y el cuadre

Cada unidad del universo cae en **una** categoría, y los contadores del resumen cuadran:

```
unidades = cubiertas + excluidas + faltantes
faltantes = alta + media + baja
denominador = unidades - excluidas
ratio_cobertura = cubiertas / denominador      (null si el denominador es 0)
```

**No se cuenta dos veces.** Las unidades que el inventario publica con `cuenta: false` (el
contenedor de un precepto con apartados y las redacciones sustituidas) no entran en el
denominador: se listan en `no_cuentan` con el `motivo_no_cuenta` que dio el propio inventario
(hoy: 2.742). Ni se descartan ni se suman a escondidas.

## 4. Prioridad

Determinista, con motivos y sin depender del orden de entrada:

| Componente | Puntos |
| :--- | ---: |
| unidad `declarado_sin_formalizar` (se declaró, no se hizo) | +38 |
| unidad `cita_sin_formalizar` (solo aparece citada) | +32 |
| unidad `sin_citar` (nadie la ha mirado) | +25 |
| unidad sin estado en el inventario | +15 |
| eje más fuerte: `excepcion` 18, `transitoria` 14, `remision` 12, `procedimiento` 10, `definicion` 8, `ambiguedad` 6 | completo |
| segundo eje más fuerte | la mitad |
| tercer eje | la cuarta parte |
| cada unidad dependiente (máximo 3) | +5 |
| precepto sin ninguna unidad cubierta | +8 |
| precepto sin apartados declarados (unidad entera) | +8 |
| `inv_scopes` no reclama la unidad (`unidad_sin_scope`) | +10 |
| el precepto está cubierto en bloque, pero no esta unidad | −10 |
| letra o subdivisión (profundidad ≥ 2) | −5 |

`alta` con ≥ 60 puntos, `media` con ≥ 35 y `baja` por debajo. Los ejes llevan **peso decreciente**
y no se suman enteros: casi todo párrafo del BOE remite a otro precepto y casi todos tienen una
fórmula abierta, así que sumarlos convertiría en `alta` el corpus entero. Casos que los tests
fijan:

| Caso | Cuenta | Resultado |
| :--- | :--- | :--- |
| `art-24.1` citado, con excepción y remisión | 32 + 18 + 6 + 8 | `alta` (64) |
| `art-85` entero, sin citar | 25 + 8 + 8 | `media` (41) |
| `art-24.2.a` citado en un precepto con el 24.1 cubierto | 32 − 5 | `baja` (27) |

Una ambigüedad **no crea un faltante**: sube `review_required` del que ya existe y deja el motivo
`ambiguedad_declarada`.

## 5. Dependencias y orden

`depends_on` usa la clave del registro (`LIRPF_35_2006#art-85`), que es la que acepta la cola de la
línea. Sale de las remisiones que declara `inv_clasifica` y **solo crea dependencia si el precepto
destino también falta en la tanda**: un precepto ya cubierto no ordena nada.

- El orden del backlog es primero por nivel topológico (los prerrequisitos antes) y, dentro del
  mismo nivel, por prioridad, puntuación y clave. `payload.order` es la posición 1..N.
- Una remisión que no se puede atribuir, que apunta al propio precepto o que no tiene faltante en
  la tanda queda en `payload.remisiones` con su motivo (`sin_faltante_en_la_tanda`,
  `remision_al_propio_precepto`, `precepto_no_interpretable`): no se borra.
- Un **ciclo** de remisiones se rompe por clave, sus miembros suben `review_required` con el motivo
  `ciclo_de_remisiones` y `contadores.ciclos` los cuenta.

## 6. Denominador por ejercicio

El ejercicio es el que declara `sources/MANIFEST.json`; una unidad no se fecha a ojo. Cada evento
lleva la foto de su norma y ejercicio y la de su precepto:

```json
"denominador": {
  "ejercicio": {"source_id": "LIRPF_35_2006", "boe_id": "BOE-A-2006-20764", "tax_year": 2026,
                "source_commit": "688dc2…", "unidades": 312, "cubiertas": 88, "excluidas": 12,
                "faltantes": 212, "denominador": 300, "ratio_cobertura": 0.2933},
  "articulo": {"unidades": 2, "cubiertas": 1, "excluidas": 0, "faltantes": 1,
               "denominador": 2, "ratio_cobertura": 0.5}
}
```

`denominador` (la CLI y `summary`) devuelve una fila por `(source_id, tax_year)`: dos ejercicios de
la misma norma no se mezclan. Una norma sin fijar no produce eventos: va a `sin_fuente` con el
motivo `fuente_no_fijada`, porque su commit no estaría fijado. El `commit` se copia del `MANIFEST`
tal cual: uno que no es una huella fijada se emite igual (para no perder la unidad del backlog) y
pide revisión con el motivo `commit_no_fijado`.

## 7. Contrato de eventos

```python
def run(root: pathlib.Path, events: list[dict]) -> list[dict]
```

Cada evento es **una unidad faltante**, con el sobre común de la línea (ocho claves, `null` donde
falta el dato):

| Clave del `payload` | Contenido |
| :--- | :--- |
| `schema`, `tipo` | `quod.inv.faltantes.unidad/1` y `faltante` |
| `id` | `INV19-<SOURCE_ID>-<art-N>-<apartado>-<letra>` (estable) |
| `source_id`, `local_path` | entrada del `MANIFEST` y su ruta |
| `article`, `unit_path`, `unit_label` | la unidad |
| `estado`, `destino` | estado del inventario y categoría del cruce |
| `priority`, `priority_score`, `priority_reasons` | prioridad y sus motivos, uno por componente |
| `order` | posición en el backlog (1..N) |
| `depends_on`, `dependents` | claves `NORMA#art-N` que van antes y después |
| `remisiones` | remisiones con `target` y `motivo` (nunca vacías por omisión) |
| `gaps` | ejes mapeados desde las etiquetas de `inv_clasifica` |
| `cobertura` | `articulo_cubierto`, `sin_scope` y los `scopes` implementados, con su evidencia |
| `exclusion` | motivo, evidencia y `con_evidencia` |
| `denominador` | foto del ejercicio y del precepto |
| `motivos_revision`, `fuentes` | por qué pide revisión y qué módulos llegaron |

`evidence` nunca queda vacía: si la unidad no trae `fichero:línea`, la evidencia es el fichero
fijado del `MANIFEST` y el evento sube `review_required` con `sin_evidencia_de_linea`. Los eventos
son consumibles por la cola de la línea sin traducción: el test `TestConsumiblePorLaLinea` los
pasa por `lg_cola.validate_event` y exige cero motivos.

Ejemplo mínimo (recortado):

```json
{
  "kind": "inv_faltantes",
  "boe_id": "BOE-A-2006-20764",
  "article": "art-24",
  "tax_year": 2026,
  "source_commit": "688dc2066620c95c604b1d2673bcc8e1b8c5386b",
  "evidence": ["sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:974"],
  "review_required": false,
  "payload": {
    "tipo": "faltante",
    "id": "INV19-LIRPF_35_2006-art-24-1",
    "source_id": "LIRPF_35_2006",
    "unit_path": ["1"],
    "priority": "alta",
    "priority_score": 64,
    "order": 2,
    "depends_on": ["LIRPF_35_2006#art-85"]
  }
}
```

## 8. Qué se lee exactamente de cada módulo

Se aceptan varias formas por clave para no atar el cruce a un detalle de implementación; el orden
es el declarado y lo que no está **no se inventa**:

| Módulo | Claves |
| :--- | :--- |
| `inv_inventario` | `source_id`, `unit_path`, `nivel`, `cuenta`, `motivo_no_cuenta`, `version.{tax_year,commit}`, `datos.{eje,estado_inventario,gaps,excluido_por}` y `estado`; también la forma por precepto con `unidades[]` |
| `inv_clasifica` | `tipo` (`unidad`/`abstencion`), `source_id`, `unit_path`, `etiquetas` (y `gaps`/`ejes`), `remisiones`, `exclusion` |
| `inv_scopes` | `tipo` (`vinculo`/`huerfano`/`ambiguo`/`medicion`/`resumen`), `source_id`, `unit_path`, `scope`, `module`/`file`, `implementacion.cuerpo`, `clase` |

Los ejes del inventario (`completa`, `parcial`, `cita`, `exclusion`, `planificado`,
`sin_evidencia`) se mapean a estado; las etiquetas de la clasificación se mapean a ejes
(`tramite` → `procedimiento`, `revision` → `ambiguedad`); `calculo` y `condicion` se conservan como
etiquetas pero no mueven la prioridad, porque no discriminan. Una **abstención** de
`inv_clasifica` no es «sin ejes»: se cuenta en `abstenciones` y no se interpreta.

Dos eventos del mismo precepto para la misma unidad se funden sin duplicar: gana el destino más
informativo y se suman evidencias, ejes y motivos.

## 9. CLI

```bash
python3 scripts/lg_inv_faltantes.py run         --root . --events inv19.json --pretty
python3 scripts/lg_inv_faltantes.py faltantes   --root . --events inv19.json
python3 scripts/lg_inv_faltantes.py denominador --root . --events inv19.json --pretty
python3 scripts/lg_inv_faltantes.py summary     --root . --events inv19.json --pretty
```

`--events` acepta un fichero JSON o `-` para stdin; vale una lista de eventos o un objeto con
`events`/`eventos`. Códigos de salida: `0` correcto; `1` con `--fail-on-alta` si hay faltantes de
prioridad alta, con `--fail-on-review` si algún evento pide revisión, o con `--strict` si falta
alguno de los tres módulos; `2` error de uso o eventos ilegibles.

## 10. Qué devuelve el resumen

`summary` (y el comando homónimo) publica, además de los contadores y el `denominador` por
ejercicio:

| Clave | Qué es |
| :--- | :--- |
| `desacuerdos` | unidades donde `inv_scopes` cubre y el inventario no lo da por formalizado |
| `promesas` | vínculos con `scope` sin cuerpo: citan, no implementan |
| `no_cuentan` | unidades con `cuenta: false`, con el motivo del inventario |
| `sin_scope` | preceptos que `inv_scopes` declara sin ningún scope que los reclame |
| `abstenciones`, `modulos` | abstenciones de `inv_clasifica` y tipos de evento vistos por módulo |
| `problemas`, `sin_fuente`, `no_interpretadas` | eventos ilegibles, normas no fijadas y unidades no interpretables |

## 11. Pruebas

`tests/normative/test_lg_inv_faltantes.py` (stdlib, sin red, sin Catala, sin tocar `sources/` ni
`src/`; el repo se construye en un directorio temporal) fija 72 casos:

1. **Contrato**: sobre de ocho claves, `kind`, `article` canónico, `depends_on` con la clave que
   acepta la cola, `null` cuando falta el dato y `evidence` nunca vacía.
2. **Prioridad alta, media y baja**, con la cuenta de puntos a la vista y sin depender del orden de
   entrada; la ambigüedad pide revisión y no crea faltante por sí sola.
3. **Cobertura parcial y denominador**: dos de tres unidades cubiertas, ratio, cuadre de
   contadores y dos ejercicios que no se mezclan.
4. **Cambio**: añadir una cobertura quita el faltante, añadir una unidad lo crea, quitar la
   cobertura lo devuelve, y cambiar de ejercicio no toca el denominador del otro.
5. **Exclusiones**: con evidencia no genera faltante ni cuenta en el denominador; sin evidencia no
   excluye y pide revisión; y nunca tapa una cobertura.
6. **Dependencias**: el precepto al que se remite va antes, la remisión sin faltante queda como
   nota, el ciclo se marca y no se pierde, y una remisión a otra norma fijada se resuelve.
7. **Fuentes ausentes**: sin inventario no hay universo ni eventos, sin `scopes` la cobertura es la
   del inventario, sin `clasifica` no hay ejes, y una norma no fijada no produce nada.
8. **Idempotencia**: dos ejecuciones idénticas byte a byte, el orden de entrada no cambia el
   resultado, nada se escribe en la raíz y los eventos duplicados se funden.
9. **Desacuerdo** inventario ↔ `scopes` y **formas reales** de los tres módulos: evento por unidad
   con `datos`/`cuenta`, contenedor e histórica que no cuentan, vínculo implementado frente a
   promesa, `unidad_sin_scope`, etiquetas mapeadas a ejes y abstención.
10. **CLI** (los cuatro comandos, `--fail-on-alta`, `--strict`, eventos ilegibles y raíz
    inexistente) y **consumo por `lg_cola`**.

```bash
python3 -m unittest tests.normative.test_lg_inv_faltantes -v
```

## 12. Contraste con las ramas de origen

El cruce se probó contra los eventos **reales** de las tres ramas (`feat/inv19-inventario`,
`feat/inv19-clasifica`, `feat/inv19-scopes`, consultadas con `git show`/checkout temporal, sin
fusionarlas entre sí ni con esta), sobre la base `ef1140a1`:

| Medida | Valor |
| :--- | ---: |
| unidades del inventario | 15.792 (10.019 apartados + 5.773 artículos) |
| unidades que cuentan (`cuenta: true`) | 13.050 |
| cubiertas / excluidas / faltantes | 1.340 / 100 / 11.610 |
| prioridad | 1.787 `alta`, 9.546 `media`, 277 `baja` |
| divergencias inventario ↔ scopes | 138 |
| promesas (scope sin cuerpo) | 34 |
| denominadores por `(norma, ejercicio)` | 39 |
| eventos ilegibles de los tres módulos | 0 |

Sirve de contraste, no de puerta: esos números son del corpus de hoy y cambian con las ramas.

## 13. Límites

- **No sustituye a los otros módulos.** Si `inventario`, `clasifica` o `scopes` no llegan, el
  cruce degrada y lo dice (`payload.fuentes`, `--strict`): no hay una segunda lectura del BOE
  escondida aquí.
- **El universo es el que llega.** `lg_inv_inventario.run` devuelve **solo el delta** respecto de
  la historia que recibe; para el denominador completo hay que pasarle al cruce las unidades
  vigentes (la exportación completa o la historia completa). Con un delta, el denominador es el del
  delta y el cruce no lo disimula.
- Un `scope` que cubre el precepto en bloque **no** cubre sus apartados: el apartado sigue faltante
  con `cobertura.articulo_cubierto: true` y menos prioridad. Decidir si el bloque lo resuelve es del
  Planner.
- La prioridad es una regla de desempate editorial, **no** una medida de riesgo jurídico ni una
  estimación de esfuerzo. Cada punto lleva su motivo para que se pueda discutir.
- Solo se ordenan dependencias entre preceptos de la misma tanda. Una remisión a un precepto ya
  cubierto no ordena nada y se queda como nota del evento.
- No hay CI propia de la línea INV19: la suite se ejecuta en local con `unittest` y no está
  enganchada a `ci.yml` ni al workflow de LG19 (que filtra por `scripts/lg_*` y por la rama
  `feat/lg19-*`). El commit que integre INV19 decide dónde corre.
- El módulo no escribe estado derivado ni toca colas vivas: no hay `--apply`, ni caché, ni
  `_target/`. Todo lo que devuelve se puede recalcular desde sus entradas.
