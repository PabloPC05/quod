# ADR-056: línea LG19 — resolver citas ambiguas, apartados, remisiones con ciclos e impacto transitivo

- **Fecha:** 2026-12-19
- **Estado:** Aceptado (implementado en `scripts/lg_grafo.py`, con 45 tests y medición antes/después
  sobre el corpus fijado; sigue siendo herramienta de auditoría, no puerta de CI)
- **Ámbito:** `scripts/lg_grafo.py`, `tests/normative/test_lg_grafo.py`, `docs/lg_grafo.md`. No toca
  `sources/`, `src/`, el `MANIFEST`, `normative_impact.py` ni ninguna puerta existente.
- **Fuentes:** las 44 entradas de `sources/MANIFEST.json` tal y como están fijadas en `main` el
  2026-12-19; ninguna se refresca aquí.

## 1. Contexto

`scripts/normative_impact.py` (ADR previos del prototipo, `docs/NORMATIVE_IMPACT.md`) deja 6 327
citas sin atribuir en el corpus actual. Las lista con motivo —`fuente_ambigua` 2 813,
`precepto_no_indexado` 2 285, `sin_fuente` 1 219— y no las adivina, que es lo correcto, pero deja
tres preguntas abiertas:

1. ¿se puede atribuir alguna de esas citas **sin inventarla**? El prototipo solo mira el párrafo de
   la cita; un documento tiene más contexto: la sección que la contiene y el propio precepto que
   transcribe.
2. el prototipo ya calcula el `pin` de la cita (`art. 24.1.a`) y lo tira. Sin apartado no se puede
   distinguir quien cita el artículo entero de quien cita un apartado, ni comprobar que el apartado
   exista en el texto fijado.
3. el texto legal está lleno de remisiones entre preceptos («el apartado 2 de este artículo», «el
   artículo 68.4 de esta Ley»). Sin ellas, el impacto de un cambio se queda en quien **cita** el
   precepto y no llega a quien cita a un precepto que depende de él.

## 2. Decisión — resolución: solo cuando las evidencias coinciden

Se añaden tres modos, aplicables **solo** si el prototipo responde `fuente_ambigua` o `sin_fuente`:

| Modo | Evidencia | Fuerza |
| :--- | :--- | :--- |
| `apartado_en_el_texto` | el apartado citado existe en una sola de las normas candidatas | estructura |
| `precepto_transcrito` | el documento transcribe el precepto con su título y casa con una sola fuente | identidad del precepto |
| `norma_en_la_seccion` | la sección presenta una sola norma candidata **antes** de la cita | contexto |

Reglas que se derivan y que son el núcleo de la decisión:

1. **Si dos modos deciden normas distintas, la cita se queda sin resolver** con motivo
   `evidencia_en_conflicto`. Un desacuerdo es información, no un empate que se rompa por mayoría ni
   por orden de llegada. 125 citas están así hoy.
2. **La norma tiene que estar antes de la cita.** Se descartó la variante «la sección nombra la
   norma en cualquier punto»: en
   `src/isd/tests/test_isd_donation_reductions_oracle.catala_en.md`, el apartado «0.1 La cadena del
   art. 20» habla del art. 20 del ISD y menciona la Ley 22/2009 cuarenta líneas más abajo, y esa
   variante atribuía el art. 20 a la Ley 22/2009. Con la regla estricta, la cita la resuelve el
   apartado, que es la evidencia buena.
3. **Todo vínculo nuevo se marca `review_required: true`.** No es una rebaja de la exigencia: es
   decir que la evidencia es contextual. El auditor filtra por `confianza` y tiene `evidence`.
4. **Un apartado que el texto no lleva no rompe el vínculo al precepto** (el precepto existe), pero
   lo marca para revisión y lo dice en la evidencia.
5. **Sin candidatas en el fichero** (`sin_fuente`) se admite la norma que presenta la sección; es el
   mismo criterio, aplicado a un fichero que no menciona `sources/`.

Se descartaron explícitamente: elegir «la norma más probable» por frecuencia, heredar la norma de la
cita anterior del fichero (circular: la cita anterior puede estar mal) y usar la cercanía de líneas
como voto.

## 3. Decisión — apartados en el nodo y en la verificación

El apartado entra en el identificador (`LIRPF_35_2006#art-24.1`) y se verifica contra los marcadores
del texto transcrito (`1\.`, `1.`, `a)`), exigiendo que empiecen la línea: «en el apartado 6» dentro
de un párrafo es una remisión, no el marcador del apartado 6.

En el impacto, dos nodos se solapan si uno es el otro o un apartado suyo:

- cambio en `art-24` → alcanza a `art-24`, `art-24.6` y `art-24.1.a`;
- cambio en `art-24.7` → alcanza a `art-24`, pero **no** a `art-24.6`.

Un cambio con apartado impacta a quien cita el artículo entero porque esa cita cubre el artículo
completo; lo contrario se dejó fuera a propósito (sería ruido: todo cambio de un apartado tocaría a
todos los demás).

## 4. Decisión — remisiones con convención declarada, ciclos y procedencia

Se extraen cinco formas, todas ancladas en el marcador literal: artículo de la propia ley o de otra
nombrada, apartado del mismo artículo, apartado de un artículo citado, artículo anterior/siguiente y
«los apartados anteriores de este artículo» (referencia interna, sin arista). La oración es la unidad
de análisis: evita atribuir a una remisión el marcador de otra frase.

**La convención `ley_propia`.** Una referencia a un artículo dentro del texto de una ley, sin norma
nombrada, es de esa ley; así se etiqueta (`confianza: "ley_propia"`), y es una convención, no una
deducción. Deja de aplicarse cuando el precepto va con una norma que no está fijada («el artículo 3
de la Ley 8/1998» → `remision_no_indexada`): se exige que el artículo vaya **con** la norma, no que
la norma aparezca en la oración. La versión laxa (cualquier mención de otra ley en la oración
desactiva la convención) convertía 3 600 remisiones correctas en no resueltas; se descartó.

**Ciclos.** Un ciclo de remisiones es normal en el Derecho («el apartado 2 del artículo 30» y el
artículo 30 remitiendo al 68.4). Se detectan por DFS con colores, se canonizan para no informar el
mismo bucle dos veces y se informan con su camino. Para que el ciclo se cierre, los nodos se
normalizan sin apartado: la remisión al art. 68.4 es una remisión al art. 68. Sin esa normalización
el ciclo `30 → 68.4 → 30` no se detectaba.

**Procedencia.** Cada precepto impactado guarda la cadena completa y los marcadores de cada salto. La
clausura es BFS sobre el grafo de remisiones invertido, con conjunto de visitados: el primer camino
es el más corto y un ciclo no cuelga el recorrido.

## 5. Decisión — impacto transitivo hasta scopes, tests y ADR

Se encadena: precepto cambiado → preceptos que remiten a él → reglas, tests y ADR que lo citan →
scopes de otros módulos que usan ese scope (`Modulo.Scope` mencionado) → tests de esos scopes. El
grafo gana la arista `usa` (scope que menciona otro scope), que el prototipo no tenía, porque sin
ella el impacto se quedaba en el módulo que cita y no llegaba a quien consume su scope.

Profundidad por defecto 4, `max_nodos` 400 por cambio. `review_required` distingue la asociación
directa (test que ejercita el scope citado) del salto transitivo.

## 6. Medición en el corpus actual (2026-12-19)

| | Antes | Después |
| :--- | ---: | ---: |
| Citas no atribuidas en `src/` y ADR | 6 327 | 4 485 |
| Aristas nuevas | — | 763 (2 340 ocurrencias) |
| Remisiones atribuidas | — | 10 895 |
| Remisiones sin atribuir | — | 2 334 |
| Ciclos entre preceptos | — | 649 |

Por modo: `norma_en_la_seccion` 416, `apartado_en_el_texto` 213, `precepto_transcrito` 134. Ni una
cita se ha atribuido sin evidencia; las 125 que tienen evidencia contradictoria siguen sin resolver.

## 7. Consecuencias

- El prototipo no cambia: `normative_impact.py` sigue dando 6 327, de modo que las dos mediciones son
  comparables y nadie hereda un cambio de criterio sin verlo.
- `docs/lg_grafo.md` documenta el contrato de eventos y los comandos; el módulo es el primero de la
  línea `lg_` y expone `run(root, events)` para encadenarse con los siguientes.
- Los tres modos nuevos son inferencias: los 2 575 vínculos marcados para revisión son trabajo del
  rol 3, no un cierre.
- **No se declara disponible** nada de esto como puerta: no está enganchado a `check_repo.py` ni a
  la CI, y no se ha creado umbral de vínculos no resueltos.

## 8. Dudas abiertas

1. **Afinar `use_for` hasta el apartado.** El `MANIFEST` declara «LIRPF art. 101.11» y el prototipo
   aplica la instantánea a todo el art. 101. Hacerlo bien es un cambio de contrato del `MANIFEST`
   (varias entradas), no de este script; se deja como está y se documenta.
2. **1 939 apartados citados sin marcador en el texto.** No se sabe si son citas mal escritas, un
   precepto transcrito con otra numeración o un apartado derogado. Necesita revisión artículo a
   artículo; el grafo solo lo señala.
3. **`norma_en_la_seccion` en secciones largas.** Es el modo más débil y el que más aporta. Un
   umbral de distancia (la norma debe estar a menos de N líneas de la cita) reduciría el riesgo y
   también las atribuciones; hoy no hay evidencia para fijar N y la marca de revisión lo cubre.
