# Propuesta de recongelado — `W4-IS-01`, art. 12.1.b) LIS

- **Estado: propuesta.** No está aprobada, no está aplicada y no la firma el Planner. La redacta la
  rama del fix r2 porque la revisión del orquestador (revisión `6350915666` de la PR #19) lo pide
  expresamente: el defecto que queda en el art. 12.1.b) **no se cierra en el módulo** y necesita
  una decisión de spec. La decisión es del Planner; esta rama no la toma.
- **Ticket:** `W4-IS-01` (`Lis_value_corrections`), fragmento `docs/wave4_backlog/sociedades.json`.
- **Precepto:** LIS art. 12.1.b), `sources/lis_27_2014/2026/BOE-A-2014-12328.md:537-548`.
- **Qué no se toca mientras esté abierta:** el bloque `catala-metadata` congelado del ticket, el
  contrato de `produces`/`consumes`, la fila de `docs/COVERAGE.md` (sigue en `pendiente`) y ninguna
  expectativa del Oracle. El cálculo afectado —el porcentaje constante del art. 12.1.b)— queda
  **bloqueado y no validado**, no aprobado por omisión.

## 1. El hecho que se somete al Planner

El texto fijado dice:

> El porcentaje constante se determinará ponderando el coeficiente de amortización lineal obtenido a
> partir del período de amortización según tablas de amortización oficialmente aprobadas, por los
> siguientes coeficientes: 1.º 1,5, si el elemento tiene un período de amortización inferior a 5
> años. 2.º 2, si el elemento tiene un período de amortización igual o superior a 5 años e inferior a
> 8 años. 3.º 2,5, si el elemento tiene un período de amortización igual o superior a 8 años.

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

Con ese contrato hay dos cosas que el módulo no puede hacer bien, y una tercera que arrastra:

1. **El período no tiene dominio declarado.** No se dice si es el período de la tabla del art.
   12.1.a) —que es función de la clase de elemento y toma un conjunto finito de valores— o el
   período de amortización que elige el contribuyente, que puede ser cualquier entero. Hoy el
   contrato admite cualquier entero y los tests usan `2`, `3`, `7`, `9` y `22` años, que no son
   períodos de la tabla.
2. **Un dato fuera de dominio no tiene forma de declararse.** La salida del porcentaje es `decimal`
   y no `optional`, y `constant_percentage_applicable` es hoy el booleano de la exclusión del texto
   («Los edificios, mobiliario y enseres no podrán acogerse…»), no un indicador de dato inválido. Por
   eso el módulo fusionado blindaba el divisor con `Integer.max of (amortisation_years, 1)` y
   publicaba `1,5` con un período de cero años y con uno de un año: un dato fuera de dominio
   enmascarado con una cifra inventada, que es lo que prohíbe ADR 003 §4.4, y un valor fuera de la
   convención «un tipo es una fracción en `[0, 1]`» de ADR 003 §3.e.2.
3. **La clase de borde `zero_divisor` del ticket** declara `zero_divisor_fields:
   ["amortisation_years", "sum_of_digits"]`. Si el Planner declara que un período de cero años no
   es un dato del dominio sino un error del llamador, la clase de borde de este ticket cambia, y el
   cambio es del backlog, no del módulo.

## 2. Los datos del texto, para que la decisión no dependa de estimaciones

El art. 12.1.a) fija, para cada clase de elemento, un coeficiente lineal máximo y un período de años
máximo. El período máximo de la tabla es un conjunto finito y su mínimo son 4 años
(Cristalería); el resto son 6, 8, 10, 14, 18, 20, 25, 30, 34, 40, 50, 60, 68 y 100. Con esos
períodos, y aplicando el art. 12.1.b) literalmente, el porcentaje constante resulta:

| Período de tabla | Tramo del art. 12.1.b) | Porcentaje constante |
| ---: | :--- | ---: |
| 4 | 1.º (inferior a 5) | 0,375 |
| 6 | 2.º (5 a 7) | 0,3333… |
| 8 | 3.º (8 o más) | 0,3125 |
| 10 | 3.º | 0,25 |
| 14 | 3.º | 0,1786… |
| 18 | 3.º | 0,1389… |
| 20 | 3.º | 0,125 |
| 25 | 3.º | 0,1 → suelo del 11 % → 0,11 |
| 30, 34, 40, 50, 60, 68, 100 | 3.º | por debajo de 0,1 → suelo del 11 % → 0,11 |

Con el período de la tabla el porcentaje siempre cae en `(0, 1]`, los tres tramos del precepto se
distinguen sin ambigüedad y no aparece nunca un valor por encima del 100 por ciento. Con un período
arbitrario, en cambio, el tramo 1.º admite `1` año (150 por ciento) y `0` años (sin cociente), y el
2.º admite `5` y `7` años, que no son períodos de tabla.

## 3. Las tres preguntas

- **Q1 — Naturaleza del período.** ¿`amortisation_years` es (a) el período de la tabla que
  corresponde a la clase del elemento, o (b) el período de amortización elegido por el
  contribuyente, con el límite de que no puede ser inferior al de la tabla? La letra del precepto
  dice «el coeficiente de amortización lineal obtenido a partir del período de amortización según
  tablas de amortización oficialmente aprobadas», que apunta a (a), pero el contrato congelado no
  recibe la clase de elemento y hoy el módulo se comporta como (b) sin decirlo.
- **Q2 — Qué publica el `scope` con un dato fuera de dominio.** ¿No es aplicable el método, es un
  dato inválido del llamador que el `scope` no corrige, o hay que devolver `optional` con `Absent`
  como en los tipos medios de ADR 003 §3.e.4? La respuesta decide si el contrato necesita un
  `optional` y si `constant_percentage_applicable` puede usarse para esto o necesita su propio
  campo.
- **Q3 — Clase de borde del ticket.** ¿Sigue `amortisation_years` en `zero_divisor_fields` o pasa a
  ser una precondición documentada del llamador? Es un cambio de `docs/wave4_backlog/sociedades.json`
  y lo firma el Planner.

## 4. Segunda pregunta de contrato: el «salvo» del art. 13.1, ordinal 2.º

No es la cuestión del 12.1.b), pero se resuelve en la misma pasada de spec. El módulo ya conjunta
los dos hechos —`debtor_declared_in_insolvency_proceedings` **y**
`related_party_liquidation_phase_opened`—, que es lo que dice el texto, y con eso la combinación
«apertura de la fase de liquidación sin declaración de concurso» queda excluida y no deducible. El
Planner tiene que decidir una de estas dos cosas y dejarla escrita en el contrato:

1. que `related_party_liquidation_phase_opened` significa la apertura de la fase de liquidación y
   presupone el concurso, de modo que la pareja incoherente es un dato inválido del llamador; o
2. que los dos hechos son independientes en el contrato y el módulo sigue resolviendo la pareja con
   la conjunción del texto, como hace ahora.

Mientras no lo decida, la condición del módulo no cambia: no se añade ningún rechazo artificial ni
se hace deducible lo que el texto excluye.

## 5. Opciones que se someten (ninguna recomendada como aprobada)

| Opción | Cambio de metadata | Efecto en el contrato | Coste y riesgo |
| :--- | :--- | :--- | :--- |
| **A. El período se deriva de la clase** | sí: alta de `input asset_class content LisDepreciationAssetClass` y retirada o conservación de `amortisation_years` | el llamador deja de elegir el período; el porcentaje se calcula sobre el período de tabla de la clase | es la lectura más pegada a «según tablas», pero rompe a los llamadores actuales y obliga a reescribir los casos de `2`, `3`, `7`, `9` y `22` años del Coder y del Oracle; el Oracle nuevo debe rehacerlos a ciegas |
| **B. El período sigue siendo del llamador, con dominio declarado** | sí, pero solo en la prosa del contrato y en `consumes`: `amortisation_years >= 1` y «período de amortización elegido, no superior al de la tabla de su clase» | el `scope` sigue recibiendo el período; el dato fuera de dominio es error del llamador (ADR 003 §4.4) | no rompe firmas; deja en el aire la comprobación «no superior al de la tabla», que el `scope` no puede hacer sin la clase |
| **C. El período sigue siendo del llamador y la salida pasa a `optional`** | sí: `output constant_amortisation_percentage content optional of decimal` (y decidir qué pasa con `constant_percentage_applicable`) | `Absent` cuando el dato no es del dominio, como en los tipos medios (ADR 003 §3.e.4) | es la solución que distingue dato inválido de cálculo correcto sin inventar un `0`; cambia la firma y obliga a tocar los dos ficheros de tests y a un Oracle nuevo |
| **D. No se toca el contrato y el `0` con `applicable = false` se queda como contrato** | no | el `0` deja de ser un centinela y pasa a ser el contrato del supuesto no aplicable | es lo que hay hoy en la rama del fix, y solo vale si el Planner lo aprueba por escrito; un `0` como contrato sin ADR es exactamente el tipo de decisión que no puede tomar el Coder |

**Lo que ya está aplicado y no depende de esta decisión** (commit `a52d3d0b`): retirar el blindaje
del divisor y no publicar `1,5`. Eso no es una opción de spec: es ADR 003 §4.4 (un dato fuera de
dominio no se enmascara) y §3.e.2 (un tipo es una fracción en `[0, 1]`). Lo que la rama **no**
decide es cuál es el dominio, si la clase de activo entra en el contrato y si la salida debe ser
`optional`.

## 6. Qué queda bloqueado hasta que el Planner decida

- El cálculo del porcentaje constante del art. 12.1.b) **no se declara validado** y el ticket sigue
  en `pendiente` en `docs/COVERAGE.md`. Nadie mueve la cola por esta rama.
- El caso `Test_Oracle_LIS_W4IS01_Constant_Years_0_Divisor_Safe` del Oracle ciego aseveraba `1,5` y
  con el cambio determinista queda en rojo. **No se ha tocado**: lo tiene que rehacer un Oracle
  nuevo y ciego leyendo el texto, y si el Planner elige la opción C el caso cambia de forma.
- El cruce Coder × Oracle de esta rama se publica con ese rojo a la vista, sin ajustar ninguna
  expectativa y sin tocar el informe de rechazo de la PR #19.
- Si el Planner elige A, B o C, el recongelado entra por su rama, con su huella nueva, su ADR si
  procede y un Oracle nuevo; esta propuesta no se autoaprueba.
