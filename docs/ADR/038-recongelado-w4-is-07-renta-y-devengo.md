# ADR-038: Recongelado de `W4-IS-07` — renta fiscal frente a contraprestación, devengo de la operación frente a devengo del impuesto y ordinal 2.º del art. 11.3.1.º

- **Fecha:** 2026-12-15
- **Estado:** Aceptado para las decisiones de modelado de §1 a §11 (lectura literal del texto fijado).
  **No aprueba** las cuestiones interpretativas de §12: quedan abiertas, con su lectura alternativa y
  su efecto declarados, y bloquean `validado_aeat`, no el modelado. Ninguna de ellas se cierra por
  silencio ni por conveniencia de una suite en verde.
  **Revisión r2 del 2026-12-15** a raíz de la revisión GitHub `6350916191`: §4 bis, §8(c), §9,
  §10.6 a §10.8 y §12 O-4 corrigen el primer recongelado (delta fiscal-contable, validación del
  calendario, prueba de no tributación con estado desconocido y anticipo parcial fuera de alcance).
  No cierra ninguna duda de §12 ni cambia las severidades de O-1, O-2 y O-3. El detalle está en §15.
- **Ámbito:** LIS (Ley 27/2014) arts. 10.1, 10.3, 11.1, 11.3.1.º, 11.3.2.º, 11.4, 11.5, 11.6 y 28.
  **Enmienda** la congelación de `W4-IS-07` (`Lis_taxable_base`) en `docs/wave4_backlog/sociedades.json`
  y **crea** el ticket sucesor `W4-IS-09` (`Lis_accounting_policy_change`, art. 11.3.2.º). **Añade**
  `W4-IS-04` a los `depends_on` de `W4-IS-07`, porque sus correcciones de los arts. 16 a 18 alimentan
  `tax_adjustments` y su diferencia de valoración no puede confundirse con el delta de imputación
  (§4 bis). **No toca** la congelación de `W4-IS-01`, `W4-IS-02`, `W4-IS-03`, `W4-IS-04`, `W4-IS-05`,
  `W4-IS-06` ni `W4-IS-08`.
- **Fuentes:**
  - LIS (`legalize-es`) fijada en `sources/MANIFEST.json` como `LIS_27_2014`: `BOE-A-2014-12328`,
    commit `c6bcc005446b5bcac10ac4994040d0e6d7af09c1`, SHA-256
    `6c1ea52f09b6b3806f44d1b93253add103d9fa161d2a67f77d51b696bb9e17ba`, ejercicio 2026. Todas las
    citas de este ADR se han comprobado contra `sources/lis_27_2014/2026/BOE-A-2014-12328.md` y se dan
    por línea (`:NNNN`).
  - `docs/ADR/003-convenciones-de-modelado.md` §2 (cómputo de plazos con `Date.add_round_down` y
    comparación estricta), §3 (`money` frente a `decimal`, redondeo único) y §4 (conservación del signo
    y precondiciones del llamador).
  - `docs/ADR/011-dudas-planner-sociedades.md` §3 (no existe un art. 28.2 y la justificación del gasto
    no se modela) y §8 (el art. 11.3.1.º se modela con el único requisito de registro que el texto
    impone).
  - `docs/ADR/025-arbitraje-sociedades-is04-is05.md` y `docs/ADR/031-arbitraje-isd-donaciones.md`: el
    precedente de forma —pregunta, decisión con cita literal, quién tenía razón, indicaciones separadas
    por rol— y el de recongelar solo los tickets afectados.
  - La revisión de las dos entregas de `W4-IS-07` (PR #14, Coder, y PR #15, Oracle), ambas **abiertas y
    en borrador**, y el contrato congelado que las originó: `docs/wave4_backlog/sociedades.json`,
    ticket `W4-IS-07`, `catala_metadata_sha256`
    `470699b87edb8971dbe8c7c90c0e683d5ea1113d9f11b43b9affd15c3423ff97`.
  - La revisión humana de la PR #20, GitHub `6350916191` del 2026-12-15, que motivó §15: es una
    revisión estática del ADR, la `catala-metadata` y el texto fijado; no ejecutó Catala. Sus cinco
    puntos se contestan uno por uno en §15, con el cambio que produce cada uno.
  - **No** se ha usado como fuente jurídica ningún valor esperado del Oracle de #15, y este ADR no
    propone adaptar ningún caso para obtener una suite en verde: si un caso choca con el texto, se
    escala.

## Contexto y ambigüedad detectada

La congelación de `W4-IS-07` publicaba, para la operación a plazos del art. 11.4:

```
internal collected_share content decimal
output imputable_income content money
```

con la lectura, en la práctica, `imputable_income = total_consideration × collected_share` y
`collected_share = Σ collected_instalments ÷ total_consideration`. La revisión de #14/#15 detectó el
defecto y es algebraico, no de estilo: los dos factores se cancelan y el resultado es

`imputable_income ≡ Σ collected_instalments`

es decir, **la suma de los cobros**, que solo coincide con la renta cuando el valor contable del
elemento transmitido es cero. Con coste distinto de cero el contrato no publica renta fiscal, y como
el importe era acumulado (no del período), sumarlo ejercicio a ejercicio lo duplica. Un contrato
general que devuelve cobros con el nombre de renta es peor que un hueco: la cifra entra en la base del
art. 10.1 sin que nadie la distinga de una renta.

Al leer el texto fijado completo aparecen seis defectos de contrato, y el recongelado los trata por
separado. La revisión r2 de la PR #20 añade cinco más (D7 a D11), que no nacen del texto sino de cómo
el primer recongelado lo publicaba: el delta que falta, el calendario sin validar, el cableado que
elegía O-2, el booleano de la prueba y el silencio sobre el anticipo parcial.

| # | Defecto del contrato anterior | Precepto |
| :-: | :--- | :--- |
| D1 | Confunde renta con contraprestación: el producto se cancela y devuelve cobros | art. 11.4, párrafo primero |
| D2 | Publica un importe acumulado sin decir de qué período, así que sumar períodos duplica | art. 10.1 (la base es del período) |
| D3 | La entrada se llama «cobros» (`collected_instalments`) donde el precepto dice «exigibles», y una lista de importes sin fechas no permite repartir por períodos | art. 11.4, párrafo primero |
| D4 | No distingue el devengo de la operación del devengo del impuesto (art. 28): el corte del año se hace entre «el devengo» y el último plazo, y el art. 28 no interviene | arts. 11.4, párrafo segundo, y 28 |
| D5 | El ordinal 2.º del art. 11.3.1.º no cabe: gasto devengado antes y contabilizado después, ingreso contabilizado antes, cuentas de reservas, prueba de no tributación inferior y período correcto | art. 11.3.1.º, párrafos primero y segundo |
| D6 | No fija redondeo ni conservación del importe total, y el deterioro del párrafo cuarto resta magnitudes de distinta naturaleza | art. 11.4, párrafos primero y cuarto |
| D7 | El primer recongelado dejaba que el llamador **sumara** la renta a plazos al resultado contable, que ya la incluye: duplicaba la renta | art. 10.1 y 10.3 |
| D8 | El calendario de vencimientos no se validaba y el tope del 100 % tapaba una lista incompleta o incoherente con un resultado aparentemente concluyente | art. 11.4, párrafos primero y segundo |
| D9 | El deterioro del párrafo cuarto se cableaba a `pending_rent_not_integrated`, equiparando crédito y renta y eligiendo por la puerta de atrás la lectura que §12 O-2 deja abierta | art. 11.4, párrafo cuarto |
| D10 | La prueba de no tributación inferior era un booleano que no distinguía la prueba **negativa** de la prueba **no disponible** | art. 11.3.1.º, párrafo segundo, in fine |
| D11 | El anticipo parcial, el endoso parcial y el descuento parcial no tenían tratamiento declarado: se aplicaba la regla del suceso total sin decirlo | art. 11.4, párrafo tercero |

## Decisiones

### 1. La renta de la operación es una magnitud distinta de la contraprestación

El art. 11.4, párrafo primero (`:414`) dice: «En el caso de operaciones a plazos o con precio
aplazado, **las rentas** se entenderán obtenidas **proporcionalmente a medida que sean exigibles los
correspondientes cobros**, excepto que la entidad decida aplicar el criterio del devengo».

Hay dos magnitudes y dos papeles, y el precepto no los mezcla:

- la **contraprestación** (`total_consideration`) es el total de los cobros y, por tanto, el
  **denominador** de la proporción;
- la **renta de la operación** (`operation_rent`) es lo que se imputa, es decir, el numerador
  conceptual: la renta que la operación genera en la base del art. 10.1, con su signo.

**Decisión.** `LisDeferredPriceOperation` recibe las dos por separado y la proporción se aplica a la
renta:

`renta imputable acumulada hasta la fecha = operation_rent × (cobros exigibles hasta la fecha ÷ total_consideration)`

Nunca `× ` sobre la contraprestación. La renta de la operación la aporta el llamador porque la LIS no
la calcula en el art. 11: la produce la regla de valoración que corresponda (arts. 10.3, 15 y 17, o el
valor de mercado de los arts. 16 a 18). Cuando el valor contable del elemento transmitido sea cero, las
dos magnitudes coinciden y el resultado anterior «acertaba»; por eso el defecto era invisible en toda
prueba con coste cero. **Un caso con coste distinto de cero es obligatorio en las dos suites** (§13).

`operation_rent` es la renta **fiscal** que resulta de esa valoración, y no incluye el ajuste de
valoración de los arts. 16 a 18: ese ajuste es un concepto propio, que publica `W4-IS-04` y entra en
`tax_adjustments` con su signo. Mezclarlo con `operation_rent` haría que el delta de §4 bis midiera dos
cosas a la vez y que un ajuste de valoración se contara dos veces.

### 2. Devengo de la operación y devengo del impuesto son fechas distintas

El art. 28 (`:1538`) tiene una sola frase: «El impuesto se devengará el último día del período
impositivo». No dice cuándo se entiende obtenida una renta, y no puede usarse para eso. El art. 11.4,
párrafo segundo (`:416`) usa «el devengo» en otro sentido: el de **la operación** (la transmisión o el
hecho que genera la renta), porque compara esa fecha con el vencimiento del último o único plazo.

**Decisión.** La entrada se llama `operation_accrual_date` y es la fecha de devengo **de la
operación**, no la del art. 28. El período que se calcula entra por `period_end_date` y
`previous_period_end_date`, que son días de cierre de período impositivo (arts. 27 y 28) y no fechas de
la operación. Mezclar las dos clases de fecha es exactamente el error que el contrato anterior no podía
detectar, porque solo tenía una.

### 3. Lo que gobierna la imputación es la exigibilidad, no el cobro

El párrafo primero dice «a medida que sean **exigibles** los correspondientes cobros», y el párrafo
segundo define la operación por la exigibilidad de la contraprestación, no por su cobro efectivo. Un
cobro efectivo anterior o posterior a su vencimiento no mueve la imputación; lo que la mueve es el
vencimiento.

**Decisión.** La lista de entradas deja de ser `collected_instalments content list of money` y pasa a
ser `instalments content list of LisDeferredInstalment`, con `instalment_amount` e
`instalment_due_date`. Con importes sueltos y sin fechas, el reparto por períodos era imposible: el
contrato anterior no podía expresar «cuánto es exigible a 31 de diciembre», que es justo lo que el
precepto pide. Los intermedios `due_instalments_through_period_end` y
`due_instalments_through_previous_period_end` son la suma de los vencimientos hasta cada cierre, con
tope en `total_consideration` (§10.6).

**El calendario se valida, no se supone.** Una lista de vencimientos puede ser incoherente de seis
maneras distintas, y ninguna la detectaba el contrato anterior: importes que no suman la
contraprestación (renta sin imputar), vencimientos desordenados, un «último plazo» que no es el máximo,
un vencimiento anterior al devengo, cierres de período solapados o una contraprestación negativa. El
tope del 100 % de §10.6 no las detecta: las **tapa**, porque acota la proporción y deja un resultado
aparentemente concluyente. Por eso el contrato publica `deferred_price_input_status` con tres estados
—`DeferredPriceInputsCoherent`, `DeferredPriceInputsIncoherent` y
`PartialEarlyRealisationNotDeterminable`— y los internos que lo componen
(`period_closes_are_ordered`, `instalments_are_ordered_and_not_before_operation_accrual`,
`last_instalment_matches_maximum_due_date`, `instalments_sum_matches_total_consideration`,
`amounts_are_not_negative` —sobre la contraprestación y sobre cada importe de la lista—,
`early_realisation_not_before_operation_accrual`, `deferred_price_inputs_are_coherent`), más el hecho
`entity_accrual_election_stable_across_periods` de §5, que entra en la misma conjunción. Con un estado distinto del primero **no hay resultado
publicable**: la cifra existe para que la implementación no aborte, no para que se use (§10.8).

### 4. Importe del período, no acumulado: la resta de dos acumulados

El art. 10.1 grava «el importe de la **renta obtenida en el período impositivo**». Un acumulado
publicado como renta del período es un importe equivocado en cuanto haya más de un período, y sumarlo
duplica (D2). Pero el precepto del art. 11.4 está escrito en forma acumulativa —«a medida que sean
exigibles»—, así que una lectura por diferencia es la lectura literal, no un artificio:

```
rent_imputable_through_period_end            = operation_rent × payable_share_through_period_end
rent_imputable_through_previous_period_end   = operation_rent × payable_share_through_previous_period_end
imputable_income                             = rent_imputable_through_period_end
                                             − rent_imputable_through_previous_period_end
pending_rent_not_integrated                  = operation_rent − rent_imputable_through_period_end
```

**Decisión.** El contrato publica el importe **del período** como diferencia de dos acumulados. Con
esa forma, y solo con ella, se cumplen las tres propiedades que el caso necesita:

1. **Nada se imputa dos veces:** los períodos son incrementos disjuntos de una misma magnitud.
2. **Conservación exacta:** la suma de los importes de todos los períodos telescopa al último
   acumulado, sin arrastrar céntimos perdidos (ADR 003 §3.c.4 y §10, abajo).
3. **`pending_rent_not_integrated`** es el importe que el párrafo cuarto del art. 11.4 necesita y que
   el contrato anterior no publicaba.

### 4 bis. La renta del período entra en la base por su delta fiscal-contable

La base del art. 10.1 parte del **resultado contable** del art. 10.3 y lo corrige «mediante la
aplicación de los preceptos establecidos en esta Ley». La renta de una operación a plazos ya está en
ese resultado contable: el primer recongelado decía que el llamador «añade la renta de la operación a
plazos», y sumarla otra vez la duplica. El defecto se ve en el caso más simple:

| Período | Resultado contable | Renta fiscal (art. 11.4) | Ajuste correcto | Ajuste que publicaba el primer recongelado |
| :--- | ---: | ---: | ---: | ---: |
| Y | 400 | 200 | **−200** | +200 |
| Y+1 | 0 | 200 | **+200** | +200 |
| Suma | 400 | 400 | **0** | +400 |

**Decisión.** El scope recibe la renta ya contabilizada en el período (`accounting_rent_in_period`,
dato del llamador, porque el Código de Comercio y el PGC no están en `sources/`) y publica el ajuste
como la **diferencia** entre la renta fiscal del período y la contabilizada:

```
tax_adjustment_amount = imputable_income − accounting_rent_in_period
```

Con el signo que resulte: negativo si la renta contable excede la fiscal del período, positivo si la
fiscal excede la contable. El llamador convierte ese importe en una entrada de `LisTaxAdjustment` y
**nunca** vuelve a pasar `imputable_income` como ajuste. Un delta de cero (renta contable igual a la
fiscal del período) es la respuesta correcta y no un caso sin probar.

Tres precisiones que el contrato necesita:

1. **El delta mide solo el desfase de imputación temporal.** La diferencia de valoración de los arts.
   16 a 18 tiene su propio ajuste —la publica `W4-IS-04`— y no entra en `operation_rent` ni en
   `accounting_rent_in_period` por esta vía. Por eso `W4-IS-04` pasa a `depends_on` de `W4-IS-07`:
   era productor semántico de `tax_adjustments` sin declararlo, y el delta no se puede componer sin
   saber qué parte del resultado contable es valoración y qué parte es imputación.
2. **Conservación de la serie.** Si la renta contabilizada total de la operación iguala la fiscal
   total, la suma de `tax_adjustment_amount` de todos los períodos es exactamente cero; si no iguala,
   el residuo es exactamente el ajuste de valoración del punto 1. Esa identidad es la prueba de
   integración que falta: **no basta con probar los scopes por separado**, hay que componer
   `LisDeferredPriceOperation.tax_adjustment_amount` dentro de `LisTaxableBase.tax_adjustments` y
   comprobar la base imponible de la serie (§13.5).
3. **Nada de acumulados.** `accounting_rent_in_period` es la renta contabilizada **en el período**, no
   la acumulada: la diferencia de acumulados ya la hace `imputable_income` (§4).

### 5. La elección del criterio del devengo es una opción del sujeto, expresa y con procedencia

El párrafo primero termina «excepto que la entidad decida aplicar el criterio del devengo». Es una
opción del contribuyente, no un hecho que el motor pueda deducir: no hay en el texto fijado ni
condición objetiva ni umbral que la active.

**Decisión.** Entra como hecho explícito (`entity_applies_accrual_criterion`) y su consecuencia es que
la renta se imputa en el período en que se devenga la operación y no en los de los vencimientos. El
resultado no queda implícito: la salida `imputation_criterion` dice cuál de los tres criterios ha
operado —`DueInstalmentsOfDeferredPrice`, `AccrualByEntityElection` o `AccrualNotADeferredOperation`—,
y `deferral_applies` es el interruptor booleano equivalente al primero. Un llamador que solo necesite
la palanca no tiene que interpretar una enumeración; uno que publique procedencia (que es el caso de
`docs/CASE_JOINT_TAX_OPTIMIZATION.md` §5.6) sí tiene el dato.

El scope evalúa **un** período y no puede ver si la entidad cambió de criterio entre ejercicios. Por
eso recibe además `entity_accrual_election_stable_across_periods`: el hecho de que la opción rige con
el mismo sentido en todos los períodos de la operación. Es una condición de comparabilidad de la serie,
no una afirmación sobre la forma o la irrevocabilidad de la opción, que siguen abiertas en O-3; si
falta, el estado es `DeferredPriceInputsIncoherent` y no se publica renta.

**Lo que este ADR no decide** (y no puede inventar): la forma de la opción, su plazo, su
irrevocabilidad y su reflejo contable no están en el texto fijado. Ver §12, O-3.

### 6. Cobro anticipado, endoso y descuento: se imputa toda la renta pendiente

El párrafo tercero (`:418`) dice: «En caso de producirse el endoso, descuento o cobro anticipado de los
importes aplazados, se entenderá obtenida, en dicho momento, **la renta pendiente de imputación**».

No se imputa la parte proporcional al importe endosado o anticipado: se imputa **toda** la renta que
quedaba pendiente, en ese momento. El importe del endoso es irrelevante para la regla, y por eso no es
una entrada del contrato: sería un dato que el precepto no usa.

**Decisión.** Entra la fecha del suceso —`early_realisation_date content optional of date`—, `Present`
si hubo endoso, descuento o cobro anticipado y `Absent` si no lo hubo. Mientras el criterio sea el de
los vencimientos, un suceso ocurrido en el período o antes de su cierre lleva el acumulado al 100 % de
`operation_rent`; los períodos posteriores publican cero renta y `pending_rent_not_integrated` a cero.
Si la entidad aplicó el criterio del devengo no hay renta pendiente y el suceso no altera nada, que es
lo que el precepto dice al hablar de «la renta pendiente de imputación».

**Anticipo parcial.** El precepto dice «de los importes aplazados» y no distingue el suceso total del
parcial; tampoco fija, para el parcial, si la renta que se entiende obtenida es toda la pendiente —la
lectura que aquí se implementa para el total— o la parte proporcional al importe anticipado. No hay
texto fijado que resuelva la alternativa, así que **no se inventa**: el contrato recibe el hecho
`early_realisation_covers_all_deferred_amounts` y, si el suceso no alcanza a todos los importes
aplazados, publica `PartialEarlyRealisationNotDeterminable`, que no es publicable, y deja el caso en
§12 O-4. Un llamador que no pueda acreditar que el suceso es total no obtiene cifra, y eso es la
respuesta correcta: una cifra inventada sería peor que el hueco.

### 7. El componente financiero del aplazamiento no se imputa con esta regla, y se declara por qué

Un precio aplazado con coste financiero explícito o implícito tiene dos componentes: el precio de la
transmisión y la remuneración del tiempo. El art. 11.4 no los separa y el texto fijado no contiene
ninguna regla de reparto del componente financiero; el Código de Comercio y el PGC, que sí la
contendrían, **no están fijados en `sources/`** (el propio art. 10.3 remite a ellos y ADR 011 ya lo
deja como dato del llamador).

**Decisión.** `operation_rent` y `total_consideration` son magnitudes **sin** componente financiero, y
el componente financiero sigue su propio devengo por el art. 11.1 (`:402`). El contrato no lo calcula:
no hay entrada para él ni salida que lo publique, precisamente para que nadie lo cuele en la renta de
la operación ni lo use para inflar el denominador de la proporción, que es lo que ocurriría si una
lista de vencimientos mezclara principal e intereses. El caso lo declara `fuera_de_alcance` mientras no
exista la pieza contable, y §12 O-1 deja constancia de que la calificación de ese componente es una
cuestión interpretativa **no aprobada**.

### 8. El ordinal 2.º del art. 11.3.1.º: dos registros, dos direcciones y una prueba

El ordinal 2.º del art. 11.3.1.º (`:408`) tiene tres piezas que el contrato anterior no podía expresar:

> «Los ingresos y los gastos imputados contablemente en la cuenta de pérdidas y ganancias o en una
> cuenta de reservas en un período impositivo distinto de aquel en el que proceda su imputación
> temporal, según lo previsto en los apartados anteriores, **se imputarán en el período impositivo que
> corresponda** de acuerdo con lo establecido en dichos apartados. No obstante, tratándose de **gastos
> imputados contablemente en dichas cuentas en un período impositivo posterior** a aquel en el que
> proceda su imputación temporal o de **ingresos imputados en las mismas en un período impositivo
> anterior**, la imputación temporal de unos y otros se efectuará **en el período impositivo en el que
> se haya realizado la imputación contable, siempre que de ello no se derive una tributación inferior**
> a la que hubiere correspondido por aplicación de las normas de imputación temporal prevista en los
> apartados anteriores.»

**(a) Registro.** El párrafo primero (`:406`) solo admite dos registros —cuenta de pérdidas y ganancias,
o cuenta de reservas «si así lo establece una norma legal o reglamentaria»— y añade una excepción
—elementos que puedan amortizarse libremente o de forma acelerada—. Eso no es un booleano: son tres
estados y una condición de respaldo legal. **Decisión:** enumeración `LisAccountingRecord`
(`ProfitAndLossAccount`, `ReserveAccount`, `NotRecordedInAccounts`) más
`reserve_account_backed_by_legal_or_regulatory_norm` y `freely_or_accelerated_depreciable_asset`. Un
gasto no registrado, o registrado en reservas sin norma que lo ampare, **no es deducible** y su
resultado es `ExpenseNotDeductible`; para los ingresos el párrafo primero no impone requisito de
registro —habla solo de gastos—, así que un ingreso no registrado se imputa por su devengo.

**(b) Las dos direcciones, que son asimétricas.** La excepción del párrafo segundo alcanza solo a
**gastos contabilizados después** de su devengo y a **ingresos contabilizados antes**. En la dirección
contraria —gasto contabilizado antes, ingreso contabilizado después— la regla general manda: se imputa
en el período que corresponde por los apartados anteriores. La asimetría no es un descuido del texto:
solo permite seguir el registro contable cuando ese registro **retrasa el gasto** o **adelanta el
ingreso**, es decir, cuando la lectura conservadora es la que sube la carga. **Decisión:** internos
`accounting_record_later_than_accrual` y `accounting_record_earlier_than_accrual`, y la excepción solo
se aplica en el par asimétrico y con la prueba de (c) superada.

**(c) La prueba de no tributación inferior.** La excepción no opera si de seguir el registro contable
resulta una tributación inferior. Es un juicio sobre **cuotas de al menos dos períodos**, y por eso no
puede calcularse dentro de un scope que mira un período y no conoce el tipo del art. 29 ni la base del
otro período:

- no cabe deducirlo de la fecha ni del importe (no es una condición objetiva);
- no cabe aproximarlo con el tipo de gravamen de un solo período: el art. 29 y la DT 44.ª cambian por
  ejercicio, y el juicio compara el conjunto de los períodos afectados;
- el repo ya trata este tipo de exigencia como **hecho del llamador con evidencia** cuando la prueba no
  es un cálculo del propio precepto (precedente de método: la «prueba de precio entre partes
  independientes» del art. 37.1.b LIRPF en `W1-08`).

**Decisión.** Entra como hecho explícito, con nombre completo y con **tres estados**:
`no_lower_taxation_than_under_preceding_apartados content LisLowerTaxationProof`, con
`ProvenNoLowerTaxation` («la imputación en el período del registro contable no produce una tributación
inferior a la que habría resultado de los apartados anteriores»), `ProvenLowerTaxation` (la prueba sale
en contra y la excepción no puede aplicarse) y `ProofNotAvailable` (no hay prueba). El booleano anterior
no distinguía los dos últimos y los trataba igual, que es un error de contrato: **no acreditar** la
prueba no es lo mismo que **acreditarla en contra**, y el llamador que no tiene las dos liquidaciones no
puede quedar en la misma casilla que el que las tiene y pierde.

Junto al estado entra `no_lower_taxation_evidence_periods content list of date`, con los cierres de los
períodos cuyas liquidaciones completas se han comparado: la prueba exige al menos dos y sin esa lista el
estado positivo no se presume. `no_lower_taxation_proof_is_complete` es el interno que lo comprueba, y la
excepción solo se aplica con un estado completo y positivo. El resultado no queda en un booleano: la
salida `accounting_record_exception_status` dice si la excepción no es aplicable
(`AccountingRecordExceptionNotApplicable`), si se aplica (`AccountingRecordExceptionApplied`) o si se
rechaza por la prueba negativa (`AccountingRecordExceptionRejectedLowerTaxation`) o por no haber prueba
(`AccountingRecordExceptionRejectedProofNotAvailable`). Así el consumidor ve el motivo, y una suite que
solo compruebe `imputation_outcome` no puede confundir los dos rechazos.

El módulo no presume la prueba: sin ella, la excepción no se aplica y manda la regla general, que es la
lectura conservadora. Su cálculo completo, si alguna vez se automatiza, no es un scope de este ticket
(§11): comparar cuotas exige las dos liquidaciones completas.

**(d) El ejercicio correcto.** «Se imputarán en el período impositivo que corresponda» y «en el período
impositivo en el que se haya realizado la imputación contable» son dos períodos determinables con las
fechas que ya entran (`accrual_date`, `accounting_record_date`) y los dos cierres de período. Cada
evaluación responde **para un período**: `imputation_outcome` dice si el importe se integra en este
(`ImputedInPeriodByAccrual`, `ImputedInPeriodByAccountingRecord`), si pertenece a otro
(`ImputedInAnotherPeriod`) o si no es deducible nunca (`ExpenseNotDeductible`). Recorriendo los
períodos con la misma entrada, el importe aparece en **exactamente uno**: esa es la prueba de que no
hay doble imputación, y es lo que las suite del Coder y del Oracle tienen que enseñar (§13).

**Lo que no se modela aquí.** Que la imputación correcta caiga en un período ya declarado exige una
rectificación (LGT), y eso no es una regla del art. 11.3.1.º: se documenta y se deja al llamador. El
contrato no publica ninguna bandera de «rectificar», porque la LIS no la crea.

### 9. El deterioro del párrafo cuarto se reparte, no se resta

El párrafo cuarto (`:420`) dice: «No resultará fiscalmente deducible el deterioro de valor de los
créditos **respecto de aquel importe que no haya sido objeto de integración** en la base imponible por
aplicación del criterio establecido en este apartado, hasta que esta se realice».

El contrato anterior restaba un importe de crédito a un importe de deterioro
(`impairment_loss_amount − income_not_yet_integrated`), dos magnitudes de distinta naturaleza: con un
crédito de 100 del que 40 ya está integrado y un deterioro de 30, la resta da −70 y la deducción se
anula, cuando la lectura del precepto es que el deterioro atribuible a los 60 no integrados (18) no es
deducible y los 12 restantes sí.

**Decisión.** Se reparte proporcionalmente al importe no integrado, con el total del crédito como
denominador:

```
non_deductible_share        = receivable_not_yet_integrated_amount ÷ total_receivable_amount
non_deductible_impairment   = impairment_loss_amount × non_deductible_share
deductible_impairment_loss  = impairment_loss_amount − non_deductible_impairment   (nunca < $0.00)
```

`total_receivable_amount` es la entrada nueva que faltaba; sin ella el reparto no era expresable. La
lectura alternativa y su efecto están en §12 O-2.

**Provisional y sin cablear.** Esta lectura del párrafo cuarto **no está aprobada**: es la que se
implementa y la que §12 O-2 deja abierta, y bloquea `validado_aeat` y cualquier recomendación de
escenario que dependa de ella. Por eso el contrato **no cablea** `receivable_not_yet_integrated_amount`
a `pending_rent_not_integrated`: son magnitudes distintas —crédito frente a renta— y su equivalencia
solo se da con valor contable cero. El importe entra como dato del llamador, la congelación queda en
`status: pending` y no en `mismatch` disfrazado, y elegir la segunda lectura sin firma jurídica sería
cerrar O-2 por la puerta de atrás.

### 10. Redondeo y conservación

Reglas que la implementación y las dos suites tienen que respetar (ADR 003 §3):

1. **La proporción se compone en `decimal`.** `payable_share_through_period_end` y su hermana son
   cocientes de importes; ninguna razón se calcula en `money`.
2. **Un solo producto y un solo redondeo por acumulado:** `operation_rent × payable_share…` es un
   producto `money × decimal`, que redondea una vez. El importe del período es una **resta** de dos
   `money` ya redondeados, y una resta no redondea.
3. **Conservación por telescopaje.** La suma de `imputable_income` de todos los períodos es igual a
   `rent_imputable_through_period_end` del último período, sin céntimos sueltos por construcción. No
   hay un «período de cierre» que absorba un residuo, porque no hay residuo que absorber.
4. **El signo se conserva.** Una renta negativa (pérdida) se imputa con su signo: el art. 11.4 habla
   de «las rentas» y el art. 10.1 de «el importe de la renta obtenida», sin acotar en cero (ADR 003
   §4.1). La base imponible del art. 10.1 se conserva negativa y el suelo no se aplica aquí.
5. **Divisores blindados.** `total_consideration` y `total_receivable_amount` son los dos únicos
   divisores (`zero_divisor_fields`). Con `total_consideration = $0.00` no hay cobros que repartir y
   el criterio es `AccrualNotADeferredOperation`; con `total_receivable_amount = $0.00` no hay crédito
   y la deducción es `$0.00`. Ninguna de las dos ramas puede abortar por división por cero, y eso se
   prueba con la clase `zero_divisor`.
6. **Tope de la proporción en el 100 %: guarda aritmética, no licencia.** Una lista de vencimientos
   cuyo total exceda la contraprestación es un error del llamador; la proporción se acota en el 100 %
   para no imputar más renta que la que la operación tiene. Es un tope aritmético, no un umbral legal,
   y no entra en `boundary_thresholds`. Pero **no oculta el error**: con la entrada válida (suma de
   vencimientos igual a la contraprestación y todos no negativos) la proporción no puede pasar del
   100 % por construcción, así que el tope solo actúa en la rama incoherente, y allí lo que manda es
   `deferred_price_input_status`. Un resultado obtenido con el tope actuando no es publicable.
7. **El delta fiscal-contable también conserva.** `tax_adjustment_amount` es una resta de dos `money`
   ya redondeados (`imputable_income − accounting_rent_in_period`) y no redondea. La serie de períodos
   cumple: suma de ajustes igual a cero cuando la renta contabilizada total iguala la fiscal, y resto
   igual al ajuste de valoración de `W4-IS-04` cuando no. Es una propiedad de integración, no de un
   scope aislado (§13.5).
8. **Ninguna cifra se publica con entrada inválida.** `deferred_price_input_status` es una capa de
   contrato obligatoria, no un diagnóstico decorativo: el llamador y las dos suites solo pueden consumir
   `imputable_income`, `pending_rent_not_integrated` y `tax_adjustment_amount` cuando el estado es
   `DeferredPriceInputsCoherent`. `DeferredPriceInputsIncoherent` y
   `PartialEarlyRealisationNotDeterminable` bloquean el resultado, y las suites tienen que probar los
   dos estados, no solo el camino feliz.

### 11. Lo que queda fuera, y por qué el sucesor es uno solo

Fuera del alcance de `W4-IS-07`, citado y no modelado: art. 11.2 (`:404`, criterios de imputación
excepcionales sujetos a aprobación administrativa), art. 11.3.2.º (`:410`, cargos y abonos a reservas
por cambios de criterio contable), art. 11.8 (seguros de vida con riesgo de inversión), arts. 11.9 y
11.10 (rentas negativas intragrupo), art. 11.12 (límite del 70 % de las dotaciones con activo por
impuesto diferido), art. 11.13 (quitas y esperas concursales) y la disposición transitoria del art.
11.4 para operaciones realizadas en períodos iniciados antes de 2015 (`:4236`).

**Decisión sobre el sucesor.** Se crea **un** ticket sucesor, `W4-IS-09`
(`Lis_accounting_policy_change`, art. 11.3.2.º), porque ese ordinal es un régimen completo y autónomo
—con su propio supuesto de hecho y su propia exclusión de doble cómputo— y no cabe como apéndice de
`W4-IS-07` sin volver a mezclar dos regímenes en una sola spec. Se añade **congelado y con
`needs_adr: true`**, de modo que queda escrito y **no se lanza**: el alta efectiva en la cola y su
revisión son del Integrador, y este ADR no arranca implementación alguna (§13).

**No se crea** un ticket para la prueba de no tributación inferior de §8(c). Un scope que recibiera dos
cuotas ya calculadas y devolviera un booleano no calcularía nada: el juicio exige las dos
liquidaciones completas, que es lo que el llamador tiene y el módulo no. Se queda como hecho explícito
con evidencia, que es el patrón del repo para las pruebas que no son cálculo del propio precepto. El
componente financiero de §7 tampoco genera ticket: sin el Código de Comercio ni el PGC fijados en
`sources/`, un módulo suyo tendría que inventar la regla de reparto. El **anticipo parcial** de §6
tampoco genera ticket ni scope: el texto fijado no fija su reparto, el contrato lo declara no
determinable y el caso queda en O-4 hasta que exista la fuente o la decisión jurídica.

## 12. Cuestiones interpretativas abiertas (no aprobadas por este ADR)

**Ninguna de las cuatro se autoaprueba ni se cierra por silencio.** Las cuatro **bloquean
`validado_aeat`** y ninguna bloquea el modelado, porque el ADR fija la lectura que se implementa y deja
escrita su alternativa. O-1 y O-2 conservan la severidad **`alta`** con la que el fragmento las
registró (D-7 y D-8), porque las dos pueden cambiar un resultado; O-3 conserva `media` (D-9) y O-4
entra con `media`. El cierre del Planner de la ronda anterior las había anotado como `media`, `media`
y `baja`: esa anotación no se mantiene, porque rebajar la severidad para que
`collect_reports --strict` salga en verde es justo lo que la revisión prohíbe. Consecuencia explícita:
**la puerta estricta queda en rojo por dos dudas reales de severidad alta** y el ticket no se puede
cerrar mientras no haya firma jurídica; eso no invalida el modelado ni la spec, que siguen siendo la
lectura declarada. Mientras falte la firma o la evidencia no se autoriza ninguna recomendación de
escenario que dependa de ellas.

**O-1 · Alcance de «las rentas» del art. 11.4 sobre el componente financiero.** Si el precio aplazado
lleva un componente financiero explícito o implícito, ¿la regla de proporcionalidad del párrafo primero
alcanza también a esa remuneración del tiempo, o solo al precio de la transmisión? Lectura que se
implementa: solo al precio (§7), porque el art. 11.1 ya imputa por devengo lo que la operación devenga
con el paso del tiempo y el art. 11.4 habla de «los correspondientes cobros» de la contraprestación.
Efecto de la lectura alternativa: la renta imputable de cada período sería mayor en la parte financiera
y el denominador tendría que incluirla; cambiaría un resultado, no un caso límite. Falta la firma de un
revisor jurídico con el PGC a la vista.

**O-2 · Magnitud sobre la que se mide el «importe que no haya sido objeto de integración» (art. 11.4,
párrafo cuarto).** ¿Es el importe del crédito pendiente —lectura que se implementa (§9), que exige el
reparto proporcional— o la renta pendiente de integrar, que es lo que literalmente publica
`pending_rent_not_integrated`? La segunda lectura no necesita `total_receivable_amount` y da una
deducción distinta en cuanto el deterioro y el crédito no coincidan. Falta la firma de un revisor
jurídico.

**O-3 · Forma, plazo e irrevocabilidad de la opción por el criterio del devengo (art. 11.4, párrafo
primero).** El texto dice «excepto que la entidad decida aplicar el criterio del devengo» y no fija ni
la forma de la decisión, ni el plazo, ni si se puede revertir, ni su reflejo contable. El contrato la
recibe como hecho; no la presume, no la condiciona por ejercicio y no la revoca. Cerrar la duda exige
la fuente que no está en `sources/` (la norma contable o el modelo de declaración).

**O-4 · Renta que se entiende obtenida en un endoso, descuento o cobro anticipado parcial (art. 11.4,
párrafo tercero).** El párrafo tercero dice que, si se produce «el endoso, descuento o cobro anticipado
de los importes aplazados, se entenderá obtenida, en dicho momento, la renta pendiente de imputación».
Para el suceso que alcanza a todos los importes aplazados la lectura es la de §6: toda la renta
pendiente. Para el suceso parcial el texto no fija si se imputa toda la renta pendiente —lectura
literal de «la renta pendiente de imputación»— o solo la parte proporcional al importe anticipado, y
las dos lecturas dan importes distintos en el mismo período. **No se elige por conveniencia**: el
contrato recibe el hecho `early_realisation_covers_all_deferred_amounts` y, si no cubre todos los
importes, publica `PartialEarlyRealisationNotDeterminable` y no da cifra publicable. Falta la fuente
(la norma contable o una consulta vinculante) o la firma de un revisor jurídico. La remisión anterior a
un «§12 O-4» que no existía se corrige aquí: la prueba de no tributación inferior de §8(c) se remite
solo a §11, que es donde se explica por qué no genera ticket.

## 13. Consecuencias

1. **Spec recongelada.** `docs/wave4_backlog/sociedades.json` publica la nueva `catala_metadata` de
   `W4-IS-07` con su `catala_metadata_sha256` recalculado, y el extracto de la nueva huella viaja al
   esqueleto `src/lis/2026/lis_taxable_base.catala_en.md` para que la spec del módulo no siga
   mintiendo. Los otros siete tickets del fragmento no cambian.
2. **Contratos conservados.** `LisTaxableBase` (arts. 10.1 y 10.3) y el bloque de reversión
   (`reversal_amount`, `reversal_of_non_deductible_expense`, `imputable_reversal_income`, arts. 11.5 y
   11.6) se mantienen con los mismos nombres y tipos: su lectura no tenía defecto. Cambia lo que el
   ADR enmienda y nada más.
3. **Entregas anteriores.** #14 y #15 **quedan abiertas y en borrador** como evidencia del defecto.
   No se rebasan sobre el recongelado: sus casos se calcularon sobre el contrato viejo y ni el Coder ni
   el Oracle antiguos pueden migrarse sin recalcular. El plan de migración —qué caso de cada suite se
   reescribe, cuáles se conservan como regresión del defecto, y cómo se cruzan— está en
   `docs/reports/W4-IS-07_recongelado_migracion.md`, junto con las instrucciones separadas del Coder
   nuevo y del Oracle ciego nuevo.
4. **Consumidores.** Ningún módulo de `src/` consume hoy las salidas de `W4-IS-07`: el llamador compone
   `tax_adjustments` para `LisTaxableBase` y nadie engancha `imputable_income`. Los consumidores
   afectados son de documentación y de contrato —`docs/SYMBOLS_INDEX.md` (autogenerado),
   `docs/GLOSSARY.md` vía `docs/glossary_proposals/W4-IS.md`, `docs/COVERAGE.md`,
   `docs/CASE_JOINT_TAX_OPTIMIZATION.md` y el cierre del Planner— y quedan actualizados en el mismo
   cambio. `W4-IS-08` depende de `W4-IS-07` por `depends_on`, no por interfaz: su spec no cambia.
   `W4-IS-04` **entra** en `depends_on` (D7 y §4 bis): sus correcciones de los arts. 16 a 18 son parte
   del agregado `tax_adjustments` y su diferencia de valoración no se mezcla con el delta de
   imputación. La dependencia es de contrato, no de interfaz: ni la spec ni las salidas de `W4-IS-04`
   cambian.
5. **Pruebas exigibles a las dos suites nuevas** (§4 bis y §5 de
   `docs/reports/W4-IS-07_recongelado_migracion.md` lo detallan):
   - **coste distinto de cero** en al menos dos casos, con `operation_rent ≠ total_consideration`, que es
     el caso que el contrato viejo no podía acertar;
   - **varios períodos** de la misma operación, con la suma telescópica exacta y el importe en un único
     período por ítem;
   - **integración y conservación del delta** (§4 bis): el mismo caso de 400 contable y 200 + 200 fiscal
     dentro de `LisTaxableBase`, con ajustes −200 y +200 y base imponible 200 en cada período; la suma
     de los ajustes de la serie igual a cero; y un caso con diferencia de valoración de `W4-IS-04` en el
     que el residuo de los ajustes sea exactamente el ajuste de valoración y no el delta;
   - **entrada incoherente**: vencimientos que no suman la contraprestación, desordenados, con un
     vencimiento anterior al devengo, con un último plazo que no es el máximo y con cierres solapados;
     en todos, `deferred_price_input_status` distinto de `DeferredPriceInputsCoherent` y **ninguna**
     aserción sobre `imputable_income` como cifra válida;
   - **fronteras**: `$0` con `zero_divisor` en los dos divisores, el corte del año del art. 11.4 con
     `|fecha + 1 año|` exacto y un día a cada lado (`boundary_dates`), lista vacía y de un solo
     vencimiento (`empty_and_singleton_list`) y renta negativa (`negative_money`);
   - **art. 11.3.1.º, párrafo segundo**: gasto devengado antes y contabilizado después con la prueba
     positiva, con la prueba negativa y con `ProofNotAvailable` (los tres desenlaces distintos de
     `accounting_record_exception_status`); ingreso contabilizado antes; la dirección contraria en los
     dos sentidos; registro en reservas con y sin norma que lo ampare; gasto no registrado y la
     excepción del elemento amortizable libremente; y el mismo ítem evaluado en los dos períodos
     afectados.
6. **Procedencia.** `W4-IS-07` sigue en `pendiente` en `docs/COVERAGE.md`. Este ADR no valida nada: fija
   la spec, y la cifra fiscal solo será publicable cuando haya Coder, Oracle ciego nuevo, auditoría
   independiente y Wave Gate 3. Ningún estado pasa a `validado_aeat` ni a `auditado` por este cambio.

## 14. Indicaciones por rol

- **Coder (nuevo, sobre la spec recongelada).** Copia la `catala-metadata` **completa y sin cambios**
  desde `docs/wave4_backlog/sociedades.json`, con la huella que declare el fichero. Prohibido renombrar
  campos, añadir salidas o deducir la renta de los cobros. Divisores guardados como manda §10.5, signo
  conservado como manda §10.4 y un solo redondeo por acumulado como manda §10.2. El delta
  `tax_adjustment_amount` se calcula como manda §4 bis y **no** se sustituye por `imputable_income`. Los
  estados de `deferred_price_input_status` y de `accounting_record_exception_status` se publican
  siempre, también en las ramas inválidas. Los tests cubren §13.5 con los cuatro puntos de frontera por
  umbral.
- **Oracle (nuevo, ciego).** Recibe solo la spec congelada, el texto fijado de los arts. 10, 11 y 28 y
  la ruta de su fichero. No lee el módulo ni los tests del Coder, ni los valores esperados de #15. Sus
  casos se calculan a mano desde el BOE, con coste distinto de cero, varios períodos, el delta
  fiscal-contable, entrada incoherente, los tres desenlaces de la prueba de no tributación inferior y
  las fronteras de §13.5. Si un caso discrepa, se escala con su cierre; no se ajusta.
- **Auditor.** Revisa en el diff que la renta no se ha vuelto a derivar de los cobros, que el ajuste no
  es la renta fiscal sino su delta con la contabilizada, que ningún acumulado se publica como importe
  del período, que el art. 28 no se usa como fecha de imputación, que el tope del 100 % no se usa para
  publicar una entrada incoherente y que las cuatro dudas de §12 no se han cerrado por la puerta de
  atrás (por ejemplo, colando el componente financiero en `operation_rent`, cableando el deterioro a
  `pending_rent_not_integrated` o convirtiendo `ProofNotAvailable` en prueba negativa).

## 15. Cambios de la revisión r2 (GitHub `6350916191`, 2026-12-15)

La revisión fue **estática**: el revisor leyó el ADR, la `catala-metadata` y el texto fijado, y no
ejecutó Catala en su entorno. Sus cinco puntos se contestan aquí con el cambio que produce cada uno; la
huella del contrato pasa de `1edff446d12b9fb92dfbea169e4dbabb5c246ea039af8ae800a2838f0979a4be` a
`e01b3ecfe4271bda1a4a6472c8da2c8eb5276daf0ac20d3d3a6c5d056bab8545`.

| Punto de la revisión | Qué se corrige | Dónde |
| :--- | :--- | :--- |
| 1. Añadir la renta a plazos al resultado contable la duplica; definir el delta fiscal-contable; `W4-IS-04` sin `depends_on` | Se publica `tax_adjustment_amount = imputable_income − accounting_rent_in_period`, con el ejemplo 400 / 200 + 200 → −200 / +200; se prohíbe pasar la renta fiscal como ajuste; `W4-IS-04` entra en `depends_on` y su ajuste de valoración se separa del delta | §4 bis, §13.4 y §13.5 |
| 2. Telescopaje exige calendario coherente y criterio estable; el tope oculta un dato incoherente; no publicar con entrada inválida | Se valida el calendario con `deferred_price_input_status` y sus internos; la opción se declara estable entre períodos; el tope queda como guarda aritmética que no legitima nada; estado distinto de coherente ⇒ resultado no publicable | §3, §5, §10.6 a §10.8 y §13.5 |
| 3. `receivable_not_yet_integrated_amount` no es `pending_rent_not_integrated`; §9 no puede presentar O-2 como cerrada; O-4 inexistente; aclarar anticipos parciales | El importe del crédito vuelve a ser dato del llamador (`status: pending`, `from: null`), §9 se declara provisional y sin cablear, O-2 sigue abierta y O-1/O-2/O-3 conservan severidad y exigencia de firma jurídica; la remisión a O-4 se corrige y el anticipo parcial se documenta como O-4 | §9, §11, §12 y §13.4 |
| 4. El booleano de la prueba no distingue «no disponible» de «negativa»; evidencia por ejercicios | `LisLowerTaxationProof` con `ProvenNoLowerTaxation`, `ProvenLowerTaxation` y `ProofNotAvailable`; `no_lower_taxation_evidence_periods` exige al menos dos cierres; `accounting_record_exception_status` publica el motivo del rechazo | §8(c) y §13.5 |
| 5. Conservar renta/precio, fechas y diferencia de acumulados; IS-09 bloqueado; no fusionar #14/#15 | No se toca lo que la revisión aprueba; `W4-IS-09` sigue `needs_adr: true` y sin lanzar; #14 y #15 siguen abiertas y anuladas por la spec | §2 a §4, §11 y §13.3 |

Lo que la revisión **no** cambia: la lectura de los párrafos primero a cuarto del art. 11.4, la
diferencia de acumulados, la separación entre devengo de la operación y art. 28, el reparto del
deterioro como lectura provisional y el hecho de que ningún módulo de `src/` consume aún estas salidas.
