# Cobertura normativa medida: norma, artículo y apartado (LG19)

`scripts/lg_backlog.py cobertura` mide, sin red y sin escribir nada, **cuánto del Derecho fijado
en `sources/MANIFEST.json` está formalizado en `src/`**, con tres granularidades (norma, artículo
y apartado), **denominadores explícitos**, **evidencia `fichero:línea`** y **límites declarados**.
Es la medición de la línea Legalize: el inventario (`inventory`) dice qué hay y el backlog
(`tickets`) qué falta; la cobertura dice **cuánto es**, sobre qué universo y con qué prueba.

La regla que gobierna toda la medición es la misma que la del inventario, y se comprueba en cada
ejecución: **no se cuenta como formalizado lo meramente citado**. Copiar el texto legal, mencionar
el artículo en prosa, listarlo en `## Alcance del módulo`, en una tabla, en `docs/COVERAGE.md` o
citarlo en un test es una **cita**; solo la mención dentro de la docstring o del cuerpo de un
`scope` **implementado** cuenta como formalización.

## 1. Los seis ejes, separados

La medición publica seis cosas distintas que nunca se mezclan en un solo número:

| Eje | Qué mide | Dónde se publica |
| :--- | :--- | :--- |
| **Cita** | la unidad aparece en el repo, pero sin evidencia de formalización (prosa, alcance, tabla, metadatos sin `scope`, tests) | `formalizacion.por_eje.cita` |
| **Implementación parcial** | algunos apartados computables tienen evidencia de formalización y otros no | `formalizacion.por_eje.parcial` |
| **Implementación completa** | todos los apartados computables la tienen | `formalizacion.por_eje.completa` |
| **Exclusión** | el repo la excluye con motivo (`no_computacional` en `COVERAGE.md` o frase de exclusión del módulo) | `formalizacion.por_eje.exclusion` |
| **Ambigüedad** | el texto legal trae fórmulas que exigen revisión (`podrá`, `en su caso`, `reglamentariamente`…) | `ambiguedad` |
| **Validación** | el estado declarado en `docs/COVERAGE.md` (`pendiente` … `validado_aeat`) y sus Golden AEAT | `validacion` |

Los cuatro primeros forman el **eje de formalización**: es excluyente y **exhaustivo** sobre las
unidades indexadas, con dos estados administrativos más que también suman al denominador
(`planificado`, ya declarado por un ticket de una oleada, y `sin_evidencia`, que ningún fichero del
repo menciona). Ambigüedad y validación son **ejes propios**: una unidad puede ser `completa` y
ambigua, o `completa` y `sin_declaracion`. Sumarlas al eje de formalización sería contar dos veces
cosas distintas.

Correspondencia con los estados del inventario (`docs/lg_backlog.md` §3):

| Eje de cobertura | Estado del inventario |
| :--- | :--- |
| `completa` | `formalizado` |
| `parcial` | `formalizado_parcial` |
| `cita` | `cita_sin_formalizar` **y** `declarado_sin_formalizar` (una declaración es una cita declarativa) |
| `exclusion` | `exclusion_justificada` |
| `planificado` | `planificado` |
| `sin_evidencia` | `sin_citar` |

El desglose fino se conserva en `formalizacion.por_estado_inventario` y en
`detalle.por_articulo[].estado_inventario`: `cita` agrupa dos estados en el eje, pero ninguno se
pierde.

## 2. Denominadores y tasas

Cada tasa viaja con su numerador y su denominador; sin denominador no hay valor (`null`), no hay
`0` ni `100 %` por conveniencia.

```json
"completa_estricta_preceptos": {
  "valor": 0.0212, "numerador": 122, "denominador": 5748,
  "denominador_id": "preceptos_computables"
}
```

| Denominador | Qué cuenta |
| :--- | :--- |
| `preceptos` | artículos y disposiciones indexados de las **fuentes base** fijadas |
| `preceptos_computables` | `preceptos` − `exclusion`: el universo sobre el que tiene sentido exigir formalización |
| `apartados` | apartados numerados; un precepto sin apartados aporta el apartado `unico` |
| `apartados_computables` | `apartados` − apartados excluidos |
| `unidades_por_nivel` | unidades de cada granularidad, para que ninguna lista de detalle se lea como universo |

Tasas publicadas: `completa_preceptos`, `completa_preceptos_computables`,
`completa_estricta_preceptos`, `parcial_preceptos`, `cita_preceptos`, `exclusion_preceptos`,
`planificado_preceptos`, `sin_evidencia_preceptos`, `completa_apartados`,
`completa_apartados_indexados`, `ambiguedad_preceptos` y `validado_aeat_preceptos`.

**La exclusión justificada sale del denominador computable, no del denominador total**: se publican
las dos tasas para que el efecto se vea y no se esconda en una elección de base.

## 3. Evidencia

Toda unidad formalizada o excluida lleva la lista de sitios que lo sostienen, en formato
`fichero:línea`:

| Campo | Contenido |
| :--- | :--- |
| `evidencia` (`por_norma`, `por_articulo`) | hasta 5 evidencias de su eje (la muestra se llama así: `evidencia_muestra` en `por_norma`) |
| `detalle.por_apartado[].evidencia` | forma parte de la unidad medida: lista completa, sin recorte |
| `validacion.filas_sin_unidades` | la línea de `COVERAGE.md` y el motivo por el que no acredita nada |

Un invariante (`formalizacion_tiene_evidencia`) impide publicar una unidad `completa` o `parcial`
sin evidencia: si aparece, la ejecución sale con código 1.

## 4. Instantáneas: el denominador no se duplica

`sources/MANIFEST.json` trae, además de las fuentes base, **instantáneas** (`snapshot_of`) e
**históricas** (`historical_of`). Su texto no crea unidades nuevas:

- el índice de preceptos se construye **solo** sobre las fuentes base (`role: base`);
- la redacción de un precepto que una instantánea declara en su `use_for` se lee de la instantánea,
  y se publica en `source_entry`, con **su** `commit`;
- la unidad se cuenta **una sola vez**, la de la fuente base.

La prueba está en la salida, no en el comentario: `fuentes[]` marca cada entrada con
`suma_al_denominador` y su `motivo` (`instantanea_no_suma`, `historica_no_suma`,
`fuente_base_sin_indice`), `instantaneas[]` lista los preceptos atribuidos a cada una y
`denominadores.duplicados_evitados` cuenta los preceptos que una implementación ingenua contaría
dos veces (en este repo: 7).

Una fuente base sin índice de preceptos (la norma foral de Bizkaia, extraída de PDF) tampoco
inventa unidades: sale con `preceptos_indexados: 0`, `suma_al_denominador: false`,
`motivo: fuente_base_sin_indice` y su aviso en `limites`.

## 5. `completa` frente a `completa estricta`

Una cita **ancha** (`art. 23` dentro del cuerpo de un `scope`) cubre el artículo entero. El
inventario la admite y esta medición no la cambia, pero la **separa**:

- `completa`: todos los apartados computables tienen alguna evidencia, ancha o de apartado;
- **`completa estricta`**: todos los apartados tienen evidencia **de apartado**
  (`evidence_precision: "apartado"`).

`formalizacion.precision.completa` reparte las unidades completas en `apartado` (122), `articulo`
(218) y `mixto` (63) en este repo, y la inconsistencia `formalizacion_por_cita_ancha` lista las 281
que se apoyan en al menos una cita ancha. La tasa conservadora es
`completa_estricta_preceptos` (0,0212): es la que no se puede inflar citando el artículo entero.

## 6. Ambigüedad: se mide, no formaliza ni excluye

`ambiguedad` publica cuántos preceptos traen fórmulas ambiguas, cuántos apartados cuelgan de ellos,
su reparto por eje de formalización y su tasa. Una ambigüedad **no crea `completa`, no crea
`exclusion` y no crea ticket por sí sola**: sube `review_required` del ticket que ya existe y queda
en la evidencia. La inconsistencia `ambiguedad_en_formalizado` (241 unidades) dice justo eso:
formalizar no cierra la revisión.

La detección es **léxica** (`podrá`, `en su caso`, `reglamentariamente`, `a juicio de`…), así que
mide revisión pendiente, no imposibilidad de modelar; la tasa es alta (0,4816) porque muchas
fórmulas potestativas del BOE son perfectamente modelables con `exception`. Está en `limites`.

## 7. Validación: se declara, no se deduce

El eje de validación se lee de las filas de `docs/COVERAGE.md`:

| Campo | Contenido |
| :--- | :--- |
| `validacion.por_estado` | unidades por estado (`pendiente`, `en_curso`, `contrastado`, `auditado`, `validado_aeat`, `sin_declaracion`) |
| `validacion.apartados_declarados` | apartados con fila propia (`Art. 61.3.ª`) |
| `validacion.golden_aeat` | `casos_declarados` (suma de la columna) y `unidades_con_golden` |
| `validacion.filas_sin_unidades` | filas que no resuelven a ningún precepto, con su motivo |
| `validacion.tasa_validado_aeat` | `validado_aeat` / preceptos indexados |

La validación de una unidad se publica como `{estado, lineas, golden, por_apartado}`: `lineas` son
las filas de `COVERAGE.md` que la declaran, `golden` el mayor recuento declarado y `por_apartado`
indica si la declaración fija apartados o el precepto entero.

Reglas duras:

1. **`auditado` y `validado_aeat` solo existen si una fila lo dice.** Ninguna medida de
   formalización los eleva: 5 697 de 5 769 preceptos están `sin_declaracion` aunque 403 estén
   `completa`. Integrar no es validar.
2. **Un bloque auditado no valida cada artículo del bloque.** La fila `Arts. 22–24 … auditado`
   marca como `auditado` los tres artículos; si el 22 solo está parcialmente formalizado, la
   inconsistencia `validacion_sin_formalizacion` lo publica con su línea (11 unidades en este repo).
3. **Cuando dos filas tocan la misma unidad gana la más débil** (`pendiente` < `en_curso` <
   `contrastado` < `auditado` < `validado_aeat`): la medición nunca sube el estado declarado.
4. **Una fila que no resuelve a un precepto no acredita nada.** Se expanden los rangos numéricos
   (`Arts. 22–24` → `art-22`, `art-23`, `art-24`), pero una etiqueta que nombra dos normas
   (`Arts. 99–101 LIRPF; 74–112 RIRPF`) no se reparte a la norma más probable: va a
   `filas_sin_unidades` con `etiqueta_multinorma_no_expandida`. En este repo, 22 de las 23 filas
   resuelven (la 31 no).

## 8. Inconsistencias

No son puertas: son la lista de sitios donde lo declarado y lo medido no cuadran, con ejemplos y
evidencia.

| Id | Qué detecta |
| :--- | :--- |
| `validacion_sin_formalizacion` | unidad `auditado`/`validado_aeat` que no se mide como `completa` |
| `fila_validada_sin_unidades` | fila `validado_aeat` que no resuelve a ningún precepto |
| `formalizacion_por_cita_ancha` | unidad `completa` que se apoya en una cita de artículo entero |
| `ambiguedad_en_formalizado` | unidad `completa` con fórmulas ambiguas |
| `evidencia_de_otra_area` | unidad `completa`/`parcial` cuya **única** evidencia está en módulos de la otra área (`src/ccaa/` para una norma estatal o al revés): la atribución por alias de la misma frase puede estar llevando el artículo a la norma equivocada |

## 9. Invariantes: la medición no se publica si no cuadra

Cada ejecución calcula y publica sus invariantes; si alguno falla, la CLI sale con **1**:

| Invariante | Qué garantiza |
| :--- | :--- |
| `ejes_suman_denominador` | `completa + parcial + cita + exclusion + planificado + sin_evidencia == preceptos` |
| `apartados_suman_denominador` | los ejes de los apartados suman los apartados indexados |
| `formalizacion_tiene_evidencia` | ninguna unidad `completa`/`parcial` sin `fichero:línea` |
| `cita_no_es_formalizacion` | ninguna unidad citada o planificada con algún apartado formalizado (debería ser `parcial`) |
| `exclusion_no_suma_al_computable` | el denominador computable excluye las exclusiones justificadas |

## 10. Reproducibilidad

`huella.fuentes` es el SHA-256 de `id|rol|sha256|commit|preceptos_indexados` de cada fuente fijada:
identifica el corpus medido. `huella.medicion` es el SHA-256 de la parte numérica publicada
(denominadores, ejes, apartados, validación, ambigüedad y precisión). Dos ejecuciones sobre el
mismo corpus dan **la misma huella**; un cambio en `sha256`, `commit` o el índice de una fuente
cambia la de fuentes, y un cambio de números cambia la de medición. No hay fecha ni orden de
diccionario en la huella: es comparable entre máquinas y entre ramas.

## 11. CLI

```bash
python3 scripts/lg_backlog.py cobertura --root . --pretty
python3 scripts/lg_backlog.py cobertura --root . --nivel articulo --norma LIRPF_35_2006
python3 scripts/lg_backlog.py cobertura --root . --nivel todo --limite 500
python3 scripts/lg_backlog.py cobertura --root . --fail-under-completa 0.05
```

| Flag | Efecto |
| :--- | :--- |
| `--nivel norma\|articulo\|apartado\|todo` | detalle publicado; los totales se publican siempre (`norma` por defecto) |
| `--norma ID` | recorta las listas de detalle a una norma (los totales siguen siendo del corpus) |
| `--limite N` | máximo de filas de detalle por nivel (`0`, sin límite); si recorta, `detalle.truncado: true` |
| `--fail-under-completa TASA` | sale con 1 si `completa_preceptos_computables` baja de `TASA` (0-1) |
| `--pretty` | JSON con indentación |

Códigos de salida: `0` medición publicada e invariantes en verde; `1` invariante incumplido o
umbral de `--fail-under-completa` no alcanzado; `2` error de uso.

## 12. API

```python
cobertura(root, events=None, *, include_uncited=False, nivel="norma", norma=None, limite=0) -> dict
```

Offline, pura y determinista: lee el repo, no escribe, no descarga y no ejecuta Catala. Reutiliza
`build_inventory` (una sola lectura del corpus) y las filas de `COVERAGE.md`. **No sustituye el
contrato de eventos**: `run(root, events) -> list[dict]` sigue siendo el contrato de la línea
(`docs/lg_backlog.md` §7); la cobertura es medición y no devuelve eventos.

## 13. Límites

- **El denominador es el corpus fijado, no el Derecho vigente**: mide contra las fuentes de
  `sources/MANIFEST.json`; una norma no fijada no está en el universo y no se echa de menos.
- **El grafo es de citas**: `completa` significa «hay evidencia dentro de `scopes` implementados»,
  no «el modelo hace lo que dice el artículo». La auditoría literal sigue siendo del Blind Auditor.
- **La cita ancha sobre-afirma por diseño**: por eso existe `completa estricta`; la tasa que no se
  puede inflar es esa, y las 281 unidades afectadas están listadas.
- **La ambigüedad es léxica**: mide revisión pendiente; una fórmula potestativa puede ser modelable
  con `exception`.
- **Una etiqueta multinorma de `COVERAGE.md` no se expande**: no se adivina a qué norma pertenece
  cada tramo; se publica con su motivo.
- **`sin_evidencia` es el estado mayoritario** (4 793 de 5 769 en este repo): la cobertura no
  inventa trabajo que ninguna oleada haya pedido; el backlog solo lo genera con `--include-uncited`.
- **La atribución de una cita a una norma es por frase.** Si una frase de un módulo autonómico
  cita `art. 2 ter` y `art. 61 LIRPF`, el alias `LIRPF` puede arrastrar el `art. 2` a la LIRPF: hoy
  son 37 unidades las que se sostienen solo con evidencia de la otra área
  (`evidencia_de_otra_area`). La medición **no las reasigna**: las publica con su evidencia para
  que se revisen a mano, porque reasignarlas movería los estados del inventario y los tickets.
- **No está enganchada a `check_repo.py`** ni a `ci.yml`: la CI de la línea (`legalize.yml`) corre
  los tests, no la medición. Engancharla exige decidir antes un umbral de cobertura, que hoy no
  existe; el `--fail-under-completa` permite hacerlo sin tocar el script.
- **Cada ejecución relee el corpus** (≈19-24 s en este repo: 44 normas, 1 072 módulos, 5 769
  preceptos, 13 050 apartados); `--nivel todo` produce ≈5,6 MB de JSON.

## 14. Ejecución de referencia (2026-12-19, `feat/lg19-r2-cobertura` sobre `ef1140a1`)

```
normas fijadas: 44   en el denominador: 39   instantáneas no contadas: 4   duplicados evitados: 7
preceptos: 5 769   computables: 5 748   excluidos: 21
apartados: 13 050   computables: 12 950   excluidos: 100

completa: 403   parcial: 74   cita: 305   exclusión: 21   planificado: 173   sin evidencia: 4 793
precisión de `completa`: apartado 122 · artículo 218 · mixto 63   (parcial, toda por apartado: 74)

completa/preceptos: 0,0699    completa/computables: 0,0701    completa estricta: 0,0212
parcial: 0,0129   cita: 0,0531   exclusión: 0,0036   planificado: 0,0301   sin evidencia: 0,8308
completa/apartados computables: 0,0928 (1 202/12 950)
ambigüedad: 2 768 preceptos (0,4816)   validado_aeat: 0 (0,0000)

validación: 23 filas · auditado 72 unidades · sin_declaración 5 697 · apartados declarados 3
            rangos expandidos 10 · filas sin unidades 1 · golden declarados 14 en 40 unidades
inconsistencias: validación sin formalización 11 · cita ancha 281 · ambigüedad formalizada 241
                evidencia de otra área 37
invariantes: los cinco en verde
```

Los números son una foto, no un umbral: cambian con el corpus y con cada oleada que formaliza,
valida o excluye preceptos. `huella.fuentes` y `huella.medicion` dicen qué foto es.

## 15. Tests

```bash
python3 tests/normative/test_lg_cobertura_r2.py     # 38 tests, sin red y sin Catala
python3 -m unittest discover -s tests/normative -p "test_lg_*.py"   # la suite LG19 completa
```

Construyen un repo mínimo (`sources/`, `src/`, `docs/`) y fijan: que los ejes suman el
denominador, que una instantánea no duplica unidades, que la prosa y los tests no formalizan, que
`completa` exige todos los apartados y `completa estricta` solo evidencia de apartado, que la
exclusión justificada sale del denominador computable, que la ambigüedad no formaliza, que
`validado_aeat` no se infiere y que un bloque auditado sobre un artículo solo citado se publica como
inconsistencia, que la evidencia de un artículo estatal no puede vivir solo en módulos
autonómicos, la expansión de rangos y el motivo de las etiquetas multinorma, los invariantes, la
determinación de la huella, la CLI con sus códigos de salida y que la ejecución no escribe nada.
