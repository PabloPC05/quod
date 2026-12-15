# Propuesta de recongelado — `W4-IS-01`, art. 12.1.b) LIS

- **Estado: propuesta.** No está aprobada, no está aplicada y no la firma el Planner. La redacta la
  rama del fix r3 (`review-fix/is01-ordinal2-r3-20261215`, base `origin/main` `438e3c3d`) porque la
  revisión personal de la PR #23 (`6352541714`) lo pide: el art. 12.1.b) **no se toca** hasta que el
  Planner recongele el contrato de período, y mientras tanto su cálculo queda bloqueado.
- **Ticket:** `W4-IS-01` (`Lis_value_corrections`), fragmento `docs/wave4_backlog/sociedades.json`.
- **Precepto:** LIS art. 12.1.b), `sources/lis_27_2014/2026/BOE-A-2014-12328.md:520-530`.
- **Qué no se toca mientras esté abierta:** la implementación del porcentaje constante
  (`src/lis/2026/lis_value_corrections.catala_en.md:396-418`, intacta en esta rama), el bloque
  `catala-metadata` congelado del ticket, el contrato de `produces`/`consumes`, la fila de
  `docs/COVERAGE.md` (sigue en `pendiente`), ninguna expectativa del Oracle y ninguna entrada de
  `sources/MANIFEST.json`. El cálculo afectado queda **bloqueado y no validado**, no aprobado por
  omisión ni utilizable para decidir una liquidación.

## 1. El hecho que se somete al Planner

El texto fijado dice:

> b) Sea el resultado de aplicar un porcentaje constante sobre el valor pendiente de amortización.
>
> El porcentaje constante se determinará ponderando el coeficiente de amortización lineal obtenido a
> partir del período de amortización según tablas de amortización oficialmente aprobadas, por los
> siguientes coeficientes:
>
> 1.º 1,5, si el elemento tiene un período de amortización inferior a 5 años.
>
> 2.º 2, si el elemento tiene un período de amortización igual o superior a 5 años e inferior a 8 años.
>
> 3.º 2,5, si el elemento tiene un período de amortización igual o superior a 8 años.
>
> El porcentaje constante no podrá ser inferior al 11 por ciento.

El contrato congelado del `scope LisConstantPercentageDepreciation` recibe **solo el período**:

```catala-metadata
declaration scope LisConstantPercentageDepreciation:
  input amortisation_years content integer
  input asset_is_building_furniture_or_fixtures content boolean
  internal weighting_factor content decimal
  internal constant_percentage content decimal
  output constant_percentage_applicable content boolean
  output constant_amortisation_percentage content decimal
```

Con ese contrato hay tres cosas que el módulo no puede hacer bien:

1. **El período no tiene dominio declarado.** No se dice si es el período de la tabla del art.
   12.1.a) —que es función de la clase de elemento y toma un conjunto finito de valores— o el
   período de amortización que elige el contribuyente, que puede ser cualquier entero. Hoy el
   contrato admite cualquier entero y los tests usan `2`, `3`, `7`, `9` y `22` años, que no son
   períodos de la tabla.
2. **Un dato fuera de dominio no tiene forma de declararse.** La salida del porcentaje es `decimal`
   y no `optional`, y `constant_percentage_applicable` es hoy el booleano del veto del precepto
   («Los edificios, mobiliario y enseres no podrán acogerse…»), no un indicador de dato inválido. Por
   eso el módulo fusionado blinda el divisor con `Integer.max of (amortisation_years, 1)` y publica
   `1,5` tanto con un período de cero años como con uno de un año: un dato fuera de dominio
   enmascarado con una cifra inventada, que es lo que prohíbe ADR 003 §4.4, y un valor fuera de la
   convención «un tipo es una fracción en `[0, 1]`» de ADR 003 §3.e.2. **Esta rama no lo corrige**:
   deja la implementación como está y el defecto a la vista.
3. **La clase de borde `zero_divisor` del ticket** declara `zero_divisor_fields:
   ["amortisation_years", "sum_of_digits"]`. Si el Planner declara que un período de cero años no
   es un dato del dominio sino un error del llamador, la clase de borde del ticket cambia, y el
   cambio es del backlog, no del módulo.

## 2. La fuente reglamentaria: el RIS (RD 634/2015) no está fijado

### 2.1 Lo que el texto pide y por qué la norma reglamentaria es pertinente

Dos remisiones del propio art. 12 la hacen material, no accesoria:

- **Art. 12.1.a), párrafo final** (`sources/lis_27_2014/2026/BOE-A-2014-12328.md:518`):
  «Reglamentariamente se podrán modificar los coeficientes y períodos previstos en esta letra o
  establecer coeficientes y períodos adicionales.» La tabla que el Coder transcribió puede cambiar
  por reglamento, y con ella el dominio de períodos del art. 12.1.b).
- **Art. 12.1.b)** (`:522`): el coeficiente lineal se obtiene «a partir del período de
  amortización **según tablas de amortización oficialmente aprobadas**». Las tablas oficiales no las
  aprueba la ley: las aprueba el reglamento.

Sin el reglamento fijado, el modelo solo puede tomar el período como dato del llamador, que es lo
que hace hoy, pero **no puede saber si ese período es de la tabla ni cuál le corresponde**.

### 2.2 Lo que hay en las fuentes fijadas

`sources/MANIFEST.json` tiene 41 entradas. No hay ninguna del Reglamento del Impuesto sobre
Sociedades (RIS, RD 634/2015): las entradas del IS son la ley (`LIS_27_2014`) y nada más; los
reglamentos que sí están fijados son de otros tributos (`RIRPF_439_2007`, `RIVA_1624_1992`,
`RGR_939_2005`, `RGAT_1065_2007`). El repositorio ya lo tenía escrito como deuda:

- `docs/ADR/011-dudas-planner-sociedades.md:214`: «Reglamento del Impuesto (RIS, RD 634/2015) |
  **No disponible** en `legalize-es`».
- `docs/ADR/011-dudas-planner-sociedades.md:299`: «Deuda documental abierta: el RIS (RD 634/2015) no
  está en `legalize-es` … mientras no se fijen, las magnitudes que dependen de ellos son entradas
  del llamador y ningún módulo de la oleada puede pasar a `validado_aeat` por sí solo».
- `docs/ADR/011-dudas-planner-sociedades.md:235` congela la lectura actual: se modelan el porcentaje
  constante con su suelo del 11 por ciento y el límite de la veinteava parte, «fuera» el
  procedimiento reglamentario del plan del art. 12.1.d).

**Conclusión, sin invención:** la norma reglamentaria pertinente existe como norma oficial (el RIS
aprobado por el RD 634/2015), **pero no está en las fuentes fijadas**, de modo que este documento
**no cita ni transcribe ningún artículo del RIS, no le atribuye contenido y no escribe su
identificador del BOE, su commit, su vigencia ni su SHA-256**. Cualquiera de esos datos puesto aquí
de memoria sería una cifra sin fuente, exactamente lo que ADR 003 §4.4 prohíbe.

### 2.3 Incorporación propuesta de la fuente versionada

La vía ya existe en el repositorio y es la única admitida por `sources/README.md` («Fijación»): el
alta se hace con el script, que escribe la entrada del MANIFEST **y** descarga la copia en el mismo
paso, y después se verifica la huella.

```bash
# 1. Alta + descarga (sustituir <BOE-id> por el que traiga el artefacto; no se escribe de memoria)
scripts/fetch_norm.sh --add --id RIS_634_2015 --boe-id <BOE-id> --tax-year 2026 \
  es/<dos primeros caracteres del SHA-1 del identificador>/<BOE-id>.md \
  sources/ris_634_2015/2026/<BOE-id>.md

# 2. Recomprobación de que la copia sigue coincidiendo con el SHA-256 del MANIFEST
scripts/fetch_norm.sh --verify
```

Campos que la entrada tendrá que llevar, y de dónde sale cada uno:

| Campo | Origen | Regla |
| :--- | :--- | :--- |
| `id` | este documento | `RIS_634_2015` |
| `boe_id` | frontmatter del artefacto del BOE | se transcribe; no se adivina |
| `legalize_path` | el layout de legalize-es (`.legalize.yml`) | se resuelve con el script |
| `local_path` | `sources/ris_634_2015/2026/<BOE-id>.md` | hermana de `sources/lis_27_2014/2026/` |
| `tax_year` | este documento | `2026`, el mismo ejercicio que la LIS fijada |
| `commit` | commit de origen del fichero en legalize-es | lo resuelve `fetch_norm.sh`; nunca una rama móvil |
| `sha256`, `bytes` | copia descargada | los calcula el script; se recomprueban con `--verify` |
| `source_updated_at` | frontmatter (última consolidación en el BOE) | es la fecha de la redacción fijada |
| `source_effective_date` | frontmatter `last_updated` | **es la vigencia**: sin ella no se sabe qué redacción del reglamento se está citando |
| `title` | frontmatter | título oficial, para que la cita sea verificable |

Dos cautelas que el Planner debería escribir en el ADR de la incorporación:

1. **Vigencia frente al período impositivo.** El RIS se ha modificado desde 2015; la copia que se
   fije tiene que ser la vigente en el período que se modela (2026) y su `source_effective_date`
   tiene que ser anterior o igual al inicio del período. Si la redacción aplicable al ejercicio no es
   la consolidada actual, hace falta instantánea histórica con `commit` obligatorio, como las
   `pre2027` de la LIRPF.
2. **Una fuente fijada no es una decisión de modelo.** Fijar el RIS no recongela el contrato ni
   cambia el módulo: solo permite que el Planner y el Oracle lean el texto. La recongelación sigue
   siendo el §3 de este documento.

Comprobaciones que quedan a cargo del Planner **cuando la fuente esté fijada** (ninguna se responde
aquí, porque la respuesta está en el texto que aún no está en el repositorio):

- si el RIS desarrolla el método del porcentaje constante o solo las tablas;
- la tabla oficial de coeficientes y períodos por clase de elemento, y si coincide con la del art.
  12.1.a) o la modifica (párrafo final de la letra a);
- si el RIS regula el período elegido por el contribuyente y su relación con el de tabla.

### 2.4 Nota sobre la Ley 22/2003, Concursal

El ordinal 2.º del art. 13.1 remite a «los términos establecidos en la Ley 22/2003, de 9 de julio,
Concursal» (`sources/lis_27_2014/2026/BOE-A-2014-12328.md:592`), y esa ley **tampoco está fijada**.
No hace falta para la conjunción que esta rama implementa —el «salvo» pide los dos hechos y eso se
lee en la LIS—, pero sí para cerrar la duda del §4: si la apertura de la fase de liquidación
presupone el concurso es una cuestión de la ley concursal, no de este módulo. Si el Planner quiere
resolverla con texto, tiene que fijar también esa norma (o el texto refundido que corresponda al
ejercicio) con el mismo procedimiento del §2.3.

## 3. Contrato que se somete: período, elegibilidad y dato inválido

Tres preguntas, y una cuarta que arrastra la clase de borde. Ninguna la puede decidir el Coder.

- **D1 — Naturaleza y dominio del período.** ¿`amortisation_years` es (a) el período de la tabla que
  corresponde a la clase del elemento, o (b) el período elegido por el contribuyente, con el límite
  de no ser inferior al de la tabla? La letra del precepto apunta a (a); el contrato congelado no
  recibe la clase de elemento y hoy el módulo se comporta como (b) sin decirlo.
- **D2 — Elegibilidad.** El veto «Los edificios, mobiliario y enseres no podrán acogerse» llega como
  un booleano (`asset_is_building_furniture_or_fixtures`) y no como clase de activo. Si el período
  se deriva de la tabla, la clase de activo tiene que entrar en el contrato, y con ella el veto se
  vuelve una propiedad de la clase y no un dato suelto del llamador.
- **D3 — Dato inválido.** ¿Qué publica el `scope` con un período fuera de dominio: no aplicabilidad
  del método, error del llamador que el `scope` no corrige, o `optional of decimal` con `Absent` como
  en los tipos medios de ADR 003 §3.e.4? Hoy publica `1,5`, que no es ninguna de las tres.
- **D4 — Clase de borde.** Si el período de cero años es un error del llamador, ¿sigue
  `amortisation_years` en `zero_divisor_fields` o pasa a ser precondición documentada del llamador?
  Es un cambio de `docs/wave4_backlog/sociedades.json`, y lo firma el Planner.

Opciones que se someten, ninguna recomendada como aprobada:

| Opción | Cambio de metadata | Efecto en el contrato | Coste y riesgo |
| :--- | :--- | :--- | :--- |
| **A. El período se deriva de la clase** | sí: alta de `input asset_class content LisDepreciationAssetClass` y retirada o conservación de `amortisation_years` | el llamador deja de elegir el período; el porcentaje se calcula sobre el período de tabla de la clase | es la lectura más pegada a «según tablas», pero rompe a los llamadores actuales y obliga a reescribir los casos de `2`, `3`, `7`, `9` y `22` años del Coder y del Oracle; el Oracle nuevo debe rehacerlos a ciegas |
| **B. El período sigue siendo del llamador, con dominio declarado** | sí, pero solo en la prosa del contrato y en `consumes`: `amortisation_years >= 1` y «período de amortización elegido, no superior al de la tabla de su clase» | el `scope` sigue recibiendo el período; el dato fuera de dominio es error del llamador (ADR 003 §4.4) | no rompe firmas; deja en el aire la comprobación «no superior al de la tabla», que el `scope` no puede hacer sin la clase |
| **C. El período sigue siendo del llamador y la salida pasa a `optional`** | sí: `output constant_amortisation_percentage content optional of decimal` (y decidir qué pasa con `constant_percentage_applicable`) | `Absent` cuando el dato no es del dominio, como en los tipos medios (ADR 003 §3.e.4) | distingue dato inválido de cálculo correcto sin inventar un `0`; cambia la firma y obliga a tocar los dos ficheros de tests y a un Oracle nuevo |
| **D. No se toca el contrato y el `1,5` con 0 años se queda como contrato** | no | el `1,5` deja de ser un defecto y pasa a ser el contrato del supuesto | exigiría un ADR que lo declare por escrito: un dato fuera de dominio publicado como cifra es justo lo que ADR 003 §4.4 prohíbe, y hoy no hay ningún ADR que lo ampare |

Mientras no se decida, **la implementación no se toca**: el blindaje `Integer.max of
(amortisation_years, 1)` sigue en `src/lis/2026/lis_value_corrections.catala_en.md:411` y el
`1,5` con cero años se sigue publicando. Lo único que cambia es que deja de presentarse como
resultado válido: el §5 y el informe de la rama lo declaran fuera de uso decisional.

## 4. Segunda duda de contrato: el «salvo» del ordinal 2.º del art. 13.1

No es la cuestión del 12.1.b), pero se resuelve en la misma pasada de spec. El módulo ya conjunta
los dos hechos —`debtor_declared_in_insolvency_proceedings` **y**
`related_party_liquidation_phase_opened`—, que es lo que dice el texto
(`sources/lis_27_2014/2026/BOE-A-2014-12328.md:592`), y con eso la combinación «apertura de la fase
de liquidación sin declaración de concurso» queda excluida y no deducible. El Planner tiene que
decidir una de estas dos cosas y dejarla escrita en el contrato:

1. que `related_party_liquidation_phase_opened` significa la apertura de la fase de liquidación y
   presupone el concurso, de modo que la pareja incoherente es un dato inválido del llamador —para
   lo que hace falta el texto concursal del §2.4—; o
2. que los dos hechos son independientes en el contrato y el módulo sigue resolviendo la pareja con
   la conjunción del texto, como hace ahora.

Mientras no lo decida, la condición del módulo no cambia: no se añade ningún rechazo artificial ni
se hace deducible lo que el texto excluye.

## 5. Estado del cálculo del art. 12.1.b): bloqueado y fuera de uso decisional

- El porcentaje constante del art. 12.1.b) **no se declara validado**. El ticket sigue en
  `pendiente` en `docs/COVERAGE.md` y esta propuesta no mueve la cola.
- **El caso histórico del Oracle de cero años se conserva y no se arregla.**
  `Test_Oracle_LIS_W4IS01_Constant_Years_0_Divisor_Safe`
  (`src/lis/tests/test_lis_value_corrections_oracle.catala_en.md:825-834`) asevera `1,5` con un
  período de 0 años y sigue en verde **porque la implementación no se ha tocado**, no porque el
  resultado sea correcto. Ese resultado **no es legalmente válido** y **queda excluido de uso
  decisional**: no se puede usar para liquidar, para comparar con una autoliquidación ni como
  evidencia de que el art. 12.1.b) esté modelado. Lo rehará un Oracle nuevo y ciego cuando el
  Planner decida; hasta entonces, ni se ajusta ni se cita como bueno.
- Las dudas de las PR #19 y #23 sobre este punto siguen siendo la evidencia de los defectos: no se
  cierran, no se reescriben y no se presentan como resueltas por esta rama.

## 6. Lo que esta propuesta no hace

- No modifica una línea de la implementación de amortización ni de sus tests.
- No aprueba ninguna de las opciones A a D, no firma el dominio del período y no elige entre
  `optional` y centinela.
- No da de alta la fuente del RIS ni escribe su SHA-256: solo fija el procedimiento y las
  comprobaciones, para que el alta la haga quien pueda descargar y verificar el artefacto.
- No toca `docs/COVERAGE.md`, la cola, el scheduler, `docs/PLAN.md` ni ningún ADR aceptado.
- No declara nada validado por la AEAT ni auditado: la revisión del diff es personal y está fuera de
  esta rama.
