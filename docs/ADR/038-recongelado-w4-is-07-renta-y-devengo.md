# ADR-038: Recongelado de `W4-IS-07` — núcleo determinista de la renta a plazos, separación por estado de contrato y ordinal 2.º del art. 11.3.1.º

- **Fecha:** 2026-12-15
- **Estado:** Aceptado para el **núcleo determinista** (§1 a §10 y §13 bis) y para la separación por
  estado de contrato (§16). **No aprueba** las cuestiones interpretativas de §12: quedan abiertas,
  conservan la severidad con la que el fragmento las registró y bloquean el ticket `W4-IS-10` y el
  `validado_aeat` del módulo. Ninguna se cierra por silencio ni por conveniencia de una suite en verde.
  **No autoriza** el lanzamiento del Coder ni del Oracle de este contrato: eso exige la revisión
  personal del diff por ChatGPT (§16.6).
- **Revisiones:** r1, primera recongelación del 2026-12-15; r2, corrección de la revisión GitHub
  `6350916191` (delta fiscal-contable, validación del calendario, prueba con estado desconocido y
  anticipo parcial); **r3**, corrección de la revisión GitHub `6352541136` (separación del alcance
  determinista, resultado discriminado, prueba de no tributación inferior referida a cuotas, registro
  formal de las dudas y exclusiones exigibles). El detalle de r2 está en §15 y el de r3 en §16.
- **Ámbito:** LIS (Ley 27/2014) arts. 10.1, 10.3, 11.1, 11.3.1.º, 11.4, 11.5, 11.6 y 28. **Enmienda**
  la congelación de `W4-IS-07` (`Lis_taxable_base`) en `docs/wave4_backlog/sociedades.json`; **crea**
  los tickets `W4-IS-09` (`Lis_accounting_policy_change`, art. 11.3.2.º) y `W4-IS-10`
  (`Lis_deferred_price_open_interpretations`, cuestiones O-1 a O-4), los dos **bloqueados y sin
  lanzar**; **añade** `W4-IS-04` a los `depends_on` de `W4-IS-07`. **No toca** la congelación de
  `W4-IS-01`, `W4-IS-02`, `W4-IS-03`, `W4-IS-04`, `W4-IS-05`, `W4-IS-06` ni `W4-IS-08`.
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
    en borrador**, y el contrato congelado que las originó: ticket `W4-IS-07`,
    `catala_metadata_sha256` `470699b87edb8971dbe8c7c90c0e683d5ea1113d9f11b43b9affd15c3423ff97`.
  - Las revisiones humanas de la PR #20: GitHub `6350916191` (r2) y GitHub `6352541136` (r3) del
    2026-12-15. Las dos son **revisiones estáticas** del ADR, la `catala-metadata` y el texto fijado;
    ninguna ejecutó Catala.
  - **No** se ha usado como fuente jurídica ningún valor esperado del Oracle de #15, y este ADR no
    propone adaptar ningún caso para obtener una suite en verde: si un caso choca con el texto, se
    escala.

## Contexto y ambigüedad detectada

La congelación original de `W4-IS-07` publicaba, para la operación a plazos del art. 11.4:

```
internal collected_share content decimal
output imputable_income content money
```

con la lectura, en la práctica, `imputable_income = total_consideration × collected_share` y
`collected_share = Σ collected_instalments ÷ total_consideration`. Los dos factores se cancelan y el
resultado es

`imputable_income ≡ Σ collected_instalments`

es decir, **la suma de los cobros**, que solo coincide con la renta cuando el valor contable del
elemento transmitido es cero. Con coste distinto de cero el contrato no publica renta fiscal, y como
el importe era acumulado (no del período), sumarlo ejercicio a ejercicio lo duplica.

El primer recongelado separó renta y contraprestación, ancló la imputación en los vencimientos y publicó
el importe del período como diferencia de acumulados. La revisión r2 añadió el delta fiscal-contable, la
validación del calendario y los tres estados de la prueba de no tributación inferior. La revisión r3
—GitHub `6352541136`— señala lo que faltaba: **el contrato seguía mezclando lecturas literales con
decisiones interpretativas sin aprobar**, publicaba cifras con `money` en scopes cuya lectura está
abierta (deterioro), acreditaba la prueba de no tributación inferior con fechas en vez de con cuotas y
dejaba la puerta estricta en rojo sin ofrecer una separación que permita avanzar en el núcleo sin
rebajar ninguna duda.

| # | Defecto del contrato anterior | Precepto |
| :-: | :--- | :--- |
| D1 | Confunde renta con contraprestación: el producto se cancela y devuelve cobros | art. 11.4, párrafo primero |
| D2 | Publica un importe acumulado sin decir de qué período, así que sumar períodos duplica | art. 10.1 (la base es del período) |
| D3 | La entrada se llama «cobros» (`collected_instalments`) donde el precepto dice «exigibles», y una lista de importes sin fechas no permite repartir por períodos | art. 11.4, párrafo primero |
| D4 | No distingue el devengo de la operación del devengo del impuesto (art. 28) | arts. 11.4, párrafo segundo, y 28 |
| D5 | El ordinal 2.º del art. 11.3.1.º no cabe: gasto devengado antes y contabilizado después, ingreso contabilizado antes, cuentas de reservas, prueba de no tributación inferior y período correcto | art. 11.3.1.º, párrafos primero y segundo |
| D6 | No fija redondeo ni conservación del importe total, y el deterioro del párrafo cuarto resta magnitudes de distinta naturaleza | art. 11.4, párrafos primero y cuarto |
| D7 | El primer recongelado dejaba que el llamador **sumara** la renta a plazos al resultado contable, que ya la incluye: duplicaba la renta | arts. 10.1 y 10.3 |
| D8 | El calendario de vencimientos no se validaba y el tope del 100 % tapaba una lista incompleta o incoherente | art. 11.4, párrafos primero y segundo |
| D9 | El deterioro del párrafo cuarto se cableaba a `pending_rent_not_integrated`, equiparando crédito y renta y eligiendo por la puerta de atrás una lectura abierta | art. 11.4, párrafo cuarto |
| D10 | La prueba de no tributación inferior era un booleano que no distinguía la prueba **negativa** de la prueba **no disponible** | art. 11.3.1.º, párrafo segundo, in fine |
| D11 | El anticipo parcial, el endoso parcial y el descuento parcial no tenían tratamiento declarado | art. 11.4, párrafo tercero |
| D12 | El contrato publicaba `money` en scopes cuya lectura está sin aprobar: un `$0.00` o una cifra cualquiera se podía consumir como renta o como deducción válida | arts. 10.1 y 11.4 |
| D13 | La prueba de no tributación inferior se acreditaba con **fechas** de cierre, no con el cálculo real de las cuotas comparadas | art. 11.3.1.º, párrafo segundo, in fine |
| D14 | Las cuatro cuestiones interpretativas se registraban en el cierre del Planner, que es a la vez el registro de lo que el ticket implementa: mezclaba lo excluido con lo determinista y no dejaba forma de avanzar sin rebajar la severidad | arts. 11.3.1.º y 11.4 |

## Decisiones del núcleo determinista

### 1. La renta de la operación es una magnitud distinta de la contraprestación

El art. 11.4, párrafo primero (`:414`) dice: «En el caso de operaciones a plazos o con precio
aplazado, **las rentas** se entenderán obtenidas **proporcionalmente a medida que sean exigibles los
correspondientes cobros**, excepto que la entidad decida aplicar el criterio del devengo».

Hay dos magnitudes y dos papeles, y el precepto no los mezcla:

- la **contraprestación** (`total_consideration`) es el total de los cobros y, por tanto, el
  **denominador** de la proporción;
- la **renta de la operación** (`operation_rent`) es lo que se imputa: la renta que la operación genera
  en la base del art. 10.1, con su signo.

**Decisión.** La proporción se aplica a la renta:

`renta imputable acumulada hasta la fecha = operation_rent × (cobros exigibles hasta la fecha ÷ total_consideration)`

Nunca `×` sobre la contraprestación. La renta de la operación la aporta el llamador porque la LIS no la
calcula en el art. 11: la produce la regla de valoración que corresponda (arts. 10.3, 15 y 17, o el
valor de mercado de los arts. 16 a 18). Cuando el valor contable del elemento transmitido sea cero, las
dos magnitudes coinciden y el resultado anterior «acertaba»; por eso el defecto era invisible en toda
prueba con coste cero. **Un caso con coste distinto de cero es obligatorio en las dos suites** (§13.5).

`operation_rent` es la renta **fiscal** que resulta de esa valoración, y no incluye el ajuste de
valoración de los arts. 16 a 18: ese ajuste es un concepto propio, que publica `W4-IS-04` y entra en
`tax_adjustments` con su signo. Mezclarlo con `operation_rent` haría que el delta de §4 bis midiera dos
cosas a la vez y que un ajuste de valoración se contara dos veces (§13 bis).

### 2. Devengo de la operación y devengo del impuesto son fechas distintas

El art. 28 (`:1538`) tiene una sola frase: «El impuesto se devengará el último día del período
impositivo». No dice cuándo se entiende obtenida una renta, y no puede usarse para eso. El art. 11.4,
párrafo segundo (`:416`) usa «el devengo» en otro sentido: el de **la operación** (la transmisión o el
hecho que genera la renta), porque compara esa fecha con el vencimiento del último o único plazo.

**Decisión.** La entrada se llama `operation_accrual_date` y es la fecha de devengo **de la
operación**, no la del art. 28. El período que se calcula entra por `period_end_date` y
`previous_period_end_date`, que son días de cierre de período impositivo (arts. 27 y 28) y no fechas de
la operación.

### 3. Lo que gobierna la imputación es la exigibilidad, no el cobro, y el calendario se valida

El párrafo primero dice «a medida que sean **exigibles** los correspondientes cobros», y el párrafo
segundo define la operación por la exigibilidad de la contraprestación, no por su cobro efectivo.

**Decisión.** La entrada es `instalments content list of LisDeferredInstalment`, con
`instalment_amount` e `instalment_due_date`. Los intermedios `due_instalments_through_period_end` y
`due_instalments_through_previous_period_end` son la suma de los vencimientos hasta cada cierre, con
tope en `total_consideration` (§10.6).

Una lista de vencimientos puede ser incoherente de seis maneras distintas: importes que no suman la
contraprestación, vencimientos desordenados, un «último plazo» que no es el máximo, un vencimiento
anterior al devengo, cierres de período solapados o una contraprestación negativa. El tope del 100 % no
las detecta: las **tapa**. Por eso el contrato publica el estado discriminado (§10.8) con los internos
`period_closes_are_ordered`, `instalments_are_ordered_and_not_before_operation_accrual`,
`last_instalment_matches_maximum_due_date`, `instalments_sum_matches_total_consideration`,
`amounts_are_not_negative` y `early_realisation_not_before_operation_accrual`. Con un estado distinto
de `DeterministicRentComputed` **no hay resultado publicable**.

### 4. Importe del período, no acumulado: la resta de dos acumulados

El art. 10.1 grava «el importe de la **renta obtenida en el período impositivo**». Una lectura por
diferencia es la lectura literal del precepto, que está escrito en forma acumulativa:

```
rent_imputable_through_period_end            = operation_rent × payable_share_through_period_end
rent_imputable_through_previous_period_end   = operation_rent × payable_share_through_previous_period_end
period_rent                                  = rent_imputable_through_period_end
                                             − rent_imputable_through_previous_period_end
pending_rent_not_integrated                  = operation_rent − rent_imputable_through_period_end
```

Con esa forma se cumplen las tres propiedades que el caso necesita: nada se imputa dos veces, la suma
de los importes de todos los períodos telescopa al último acumulado sin céntimos perdidos (ADR 003
§3.c.4) y el importe pendiente queda disponible para el párrafo cuarto.

### 4 bis. La renta del período entra en la base por su delta fiscal-contable

La base del art. 10.1 parte del **resultado contable** del art. 10.3 y lo corrige «mediante la
aplicación de los preceptos establecidos en esta Ley». La renta de una operación a plazos ya está en ese
resultado contable: sumarla otra vez la duplica.

| Período | Resultado contable | Renta fiscal (art. 11.4) | Ajuste correcto | Ajuste que publicaba el primer recongelado |
| :--- | ---: | ---: | ---: | ---: |
| Y | 400 | 200 | **−200** | +200 |
| Y+1 | 0 | 200 | **+200** | +200 |
| Suma | 400 | 400 | **0** | +400 |

**Decisión.** El scope recibe la renta ya contabilizada en el período (`accounting_rent_in_period`,
dato del llamador) y publica el ajuste como la **diferencia**:

```
tax_adjustment_amount = period_rent − accounting_rent_in_period
```

Con el signo que resulte. El llamador lo convierte en una entrada de `LisTaxAdjustment` y **nunca** pasa
`period_rent` como ajuste. Un delta de cero es una respuesta correcta, no un caso sin probar.

Tres precisiones:

1. **El delta mide solo el desfase de imputación temporal.** La diferencia de valoración de los arts. 16
   a 18 tiene su propio ajuste —la publica `W4-IS-04`— y no entra aquí (§13 bis).
2. **Conservación de la serie.** Si la renta contabilizada total iguala la fiscal, la suma de
   `tax_adjustment_amount` de todos los períodos es exactamente cero; si no iguala, el residuo es
   exactamente el ajuste de valoración. Esa identidad es la prueba de integración (§13.5).
3. **Nada de acumulados.** `accounting_rent_in_period` es la renta contabilizada **en el período**.

### 5. La opción por el criterio del devengo queda fuera del núcleo y devuelve estado no determinista

El párrafo primero termina «excepto que la entidad decida aplicar el criterio del devengo». Es una
opción del contribuyente cuya **forma, plazo e irrevocabilidad** no están en el texto fijado, y la
revisión exige no fundar el núcleo en una lectura no acreditada.

**Decisión.** El núcleo recibe el hecho `entity_applies_accrual_criterion` y **no lo presume**. Si es
`false`, aplica la regla de los vencimientos. Si es `true`, publica
`outcome_status = AccrualElectionNotAccredited`, con `amounts` `Absent`. No hay cifra para una opción cuya forma no está
aprobada; implementarla es el objeto de `W4-IS-10` (O-3).

El hecho de estabilidad de la opción entre períodos sale del contrato del núcleo: solo tiene sentido
para implementar la opción, que no se implementa aquí.

### 6. Cobro anticipado, endoso y descuento: el suceso total imputa toda la renta pendiente; el parcial no se inventa

El párrafo tercero (`:418`) dice: «En caso de producirse el endoso, descuento o cobro anticipado de los
importes aplazados, se entenderá obtenida, en dicho momento, **la renta pendiente de imputación**».

No se imputa la parte proporcional al importe endosado: se imputa **toda** la renta que quedaba
pendiente. El importe del endoso es irrelevante para la regla y no es una entrada.

**Decisión.** Entra la fecha del suceso —`early_realisation_date content optional of date`— y
`early_realisation_covers_all_deferred_amounts`. Con el suceso total, el acumulado se lleva al 100 % de
`operation_rent` en el período del suceso y los posteriores publican cero renta. Con un suceso
**parcial**, el contrato publica `PartialEarlyRealisationNotDeterminable` y no da cifra: el texto fijado
no resuelve el reparto (O-4, `W4-IS-10`). Una cifra inventada sería peor que el hueco.

### 7. El componente financiero del aplazamiento no se reparte en el núcleo

Un precio aplazado con coste financiero explícito o implícito tiene dos componentes: el precio de la
transmisión y la remuneración del tiempo. El art. 11.4 no los separa y el texto fijado no contiene
ninguna regla de reparto del componente financiero; el Código de Comercio y el PGC, que sí la
contendrían, **no están fijados en `sources/`** (el propio art. 10.3 remite a ellos y ADR 011 ya lo deja
como dato del llamador).

**Decisión.** `operation_rent` y `total_consideration` son magnitudes **sin** componente financiero, y
el contrato recibe el hecho `deferred_price_has_financial_component`. Si es `true`, publica
`FinancialComponentNotSeparable` y no da cifra: el reparto del componente financiero es O-1 y su
implementación, `W4-IS-10`. El núcleo no lo calcula ni lo usa para inflar el denominador.

### 8. El ordinal 2.º del art. 11.3.1.º: dos registros, dos direcciones y una prueba por cuotas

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
—elementos que puedan amortizarse libremente o de forma acelerada—. **Decisión:** enumeración
`LisAccountingRecord` (`ProfitAndLossAccount`, `ReserveAccount`, `NotRecordedInAccounts`) más
`reserve_account_backed_by_legal_or_regulatory_norm` y `freely_or_accelerated_depreciable_asset`. Un
gasto no registrado, o registrado en reservas sin norma que lo ampare, **no es deducible** y su
resultado es `ExpenseNotDeductible`; para los ingresos el párrafo primero no impone requisito de
registro —habla solo de gastos—, así que un ingreso no registrado se imputa por su devengo.

**(b) Las dos direcciones, que son asimétricas.** La excepción del párrafo segundo alcanza solo a
**gastos contabilizados después** de su devengo y a **ingresos contabilizados antes**. En la dirección
contraria la regla general manda. La asimetría no es un descuido: solo permite seguir el registro
contable cuando ese registro **retrasa el gasto** o **adelanta el ingreso**. **Decisión:** internos
`accounting_record_later_than_accrual` y `accounting_record_earlier_than_accrual`, y la excepción solo
se aplica en el par asimétrico y con la prueba de (c) superada.

**(c) La prueba de no tributación inferior se refiere al cálculo real de las cuotas.** La excepción no
opera si de seguir el registro contable resulta una tributación inferior. Es un juicio sobre **cuotas de
al menos dos períodos**, y por eso no puede calcularse dentro de un scope que mira un período y no
conoce el tipo del art. 29 ni la base del otro período. La revisión r3 cierra el defecto D13: una lista
de fechas no acredita nada.

**Decisión.** Entra `no_lower_taxation_evidence content list of LisLowerTaxationComparison`, donde cada
comparación es

```
evidence_period_end              : date
quota_under_preceding_apartados  : money   # cuota del período por los apartados anteriores
quota_under_accounting_record    : money   # cuota del período siguiendo el registro contable
```

y el estado `LisLowerTaxationProof` **se deriva** de esa evidencia, no se recibe:

- menos de dos comparaciones, o evidencia incompleta → `ProofNotAvailable`;
- alguna cuota con el registro contable **inferior** a la de los apartados anteriores →
  `ProvenLowerTaxation`;
- todas iguales o superiores → `ProvenNoLowerTaxation`.

Con `ProofNotAvailable` la excepción no se aplica y manda la regla general, que es la lectura
conservadora; `ProofNotAvailable` no se confunde con `ProvenLowerTaxation`, y
`accounting_record_exception_status` publica cuál de los dos motivos ha rechazado la excepción. El
cálculo de cada cuota sigue fuera del módulo —exige la liquidación completa—, pero la **evidencia que
se aporta es el cálculo**, no una fecha suelta.

**(d) El ejercicio correcto.** «se imputarán en el período impositivo que corresponda» y «en el período
impositivo en el que se haya realizado la imputación contable» son dos períodos determinables con las
fechas que entran y los dos cierres. Cada evaluación responde **para un período**. Recorriendo los
períodos con la misma entrada, el importe aparece en **exactamente uno**: esa es la prueba de que no hay
doble imputación (§13.5).

**Lo que no se modela aquí.** Que la imputación correcta caiga en un período ya declarado exige una
rectificación (LGT), y eso no es una regla del art. 11.3.1.º: se documenta y se deja al llamador.

### 9. El deterioro del párrafo cuarto sale del núcleo: salida discriminada y O-2 abierta

El párrafo cuarto (`:420`) dice: «No resultará fiscalmente deducible el deterioro de valor de los
créditos **respecto de aquel importe que no haya sido objeto de integración** en la base imponible por
aplicación del criterio establecido en este apartado, hasta que esta se realice».

La magnitud sobre la que se mide ese «importe» es una cuestión interpretativa abierta (O-2). El contrato
anterior publicaba `deductible_impairment_loss content money` con la lectura del reparto proporcional:
un consumidor podía usar `$0.00` como deducción válida sin saber que la lectura estaba sin aprobar.

**Decisión.** El núcleo **no implementa** el deterioro. El scope `LisDeferredInstalmentCreditImpairment`
se modela en `W4-IS-10`, con `contract_state: bloqueado` y sin contrato congelado hasta que O-2 se
cierre; cuando se congele, su salida será discriminada —estado más un importe opcional—, de modo que
mientras O-2 siga abierta no haya cifra que consumir. El núcleo no publica la deducción ni cablea `receivable_not_yet_integrated_amount` a
`pending_rent_not_integrated`: son magnitudes distintas —crédito frente a renta— y su equivalencia solo
se da con valor contable cero.

### 10. Redondeo, conservación y estados

1. **La proporción se compone en `decimal`.** `payable_share_through_period_end` y su hermana son
   cocientes de importes; ninguna razón se calcula en `money`.
2. **Un solo producto y un solo redondeo por acumulado:** `operation_rent × payable_share…` es un
   producto `money × decimal`, que redondea una vez. El importe del período es una **resta** de dos
   `money` ya redondeados, y una resta no redondea.
3. **Conservación por telescopaje.** La suma de `period_rent` de todos los períodos es igual a
   `rent_imputable_through_period_end` del último período, sin céntimos sueltos por construcción.
4. **El signo se conserva.** Una renta negativa (pérdida) se imputa con su signo (ADR 003 §4.1).
5. **Divisores blindados.** `total_consideration` es el único divisor del ticket
   (`zero_divisor_fields`). Con `$0.00` no hay cobros que repartir y el estado es
   `NotADeferredPriceOperation`.
6. **Tope de la proporción en el 100 %: guarda aritmética, no licencia.** Con la entrada válida la
   proporción no puede pasar del 100 % por construcción; el tope solo actúa en la rama incoherente, y
   allí lo que manda es el estado. Un resultado obtenido con el tope actuando no es publicable.
7. **El delta fiscal-contable también conserva.** Es una resta de dos `money` ya redondeados y no
   redondea (ADR 003 §3). La identidad de la serie es una propiedad de integración, no de un scope
   aislado (§13.5).
8. **Ninguna cifra se publica con estado distinto del determinista.** El contrato es un resultado
   discriminado:

   ```
   LisDeferredRentOutcome
     outcome_status : LisDeferredRentStatus
     imputation_criterion : LisImputationCriterion
     amounts : optional of LisDeferredRentAmounts    # solo con DeterministicRentComputed
   ```

   Los estados no deterministas son `DeferredPriceInputsIncoherent`, `NotADeferredPriceOperation`,
   `FinancialComponentNotSeparable`, `AccrualElectionNotAccredited` y
   `PartialEarlyRealisationNotDeterminable`. Con cualquiera de ellos `amounts` es `Absent`: **no hay un
   `$0.00` que pueda pasar por renta**. El scope contable publica la misma forma con
   `LisAccountingImputationOutcome`, y allí el bloque opcional es `determination`, que junta la
   calificación (`imputation_outcome`, `exception_status`) con los tres importes: o se publica todo o
   no se publica nada.

## 11. Lo que queda fuera, y por qué los sucesores son dos

Fuera del alcance de `W4-IS-07`, citado y no modelado: art. 11.2 (`:404`, criterios de imputación
excepcionales sujetos a aprobación administrativa), art. 11.3.2.º (`:410`, cargos y abonos a reservas
por cambios de criterio contable), art. 11.8, arts. 11.9 y 11.10, art. 11.12, art. 11.13 y la
disposición transitoria primera, párrafo tercero, para operaciones a plazos realizadas en períodos
iniciados antes de 2015
(`:4236`).

**Decisión sobre los sucesores.** Se crean **dos** tickets, y los dos quedan **congelados, bloqueados y
sin lanzar**:

- `W4-IS-09` (`Lis_accounting_policy_change`, art. 11.3.2.º): un régimen completo y autónomo, con su
  propio supuesto de hecho y su propia exclusión de doble cómputo, que no cabe como apéndice sin volver
  a mezclar dos regímenes en una spec. `contract_state: bloqueado`, `launch: false`, `needs_adr: true`.
- `W4-IS-10` (`Lis_deferred_price_open_interpretations`): las cuatro cuestiones interpretativas que el
  núcleo excluye —componente financiero (O-1), medición del «importe que no haya sido objeto de integración» y deterioro (O-2),
  opción por el devengo (O-3) y anticipo parcial (O-4)—, con los cuatro scopes bloqueados y **sin
  `catala_metadata`**: sin fuente o firma jurídica no hay contrato que congelar. Su alta en la cola y su
  revisión son del Integrador.

**No se crea** un ticket para la prueba de no tributación inferior: un scope que recibiera dos cuotas ya
calculadas y devolviera un booleano no calcularía nada, y el juicio exige las dos liquidaciones
completas. Se queda como hecho del llamador con evidencia de cálculo, que es el patrón del repo para las
pruebas que no son cálculo del propio precepto.

## 12. Cuestiones interpretativas abiertas (no aprobadas por este ADR)

**Ninguna de las cuatro se autoaprueba ni se cierra por silencio.** Las cuatro están registradas en
`docs/wave4_backlog/sociedades.json` → `open_doubts` con su identificador (`D-7` a `D-10`), su etiqueta
(O-1 a O-4), la severidad con la que el recongelado de #20 las registró —`D-7` y `D-8` en `alta`, `D-9` en
`media`— y `needs_adr: true` en las cuatro; `D-10` (O-4) se registra aquí por primera vez, con `media`,
porque en las revisiones anteriores la remisión a O-4 no tenía entrada propia. No hay rebaja respecto de
ninguna revisión anterior; bloquean el ticket `W4-IS-10` y el
`validado_aeat` del módulo (`validation_blockers` de `W4-IS-07`), no el modelado del núcleo. La
severidad **no se ha rebajado**: O-1 y O-2 siguen en `alta`, como las registró el fragmento en D-7 y
D-8; O-3 y O-4 en `media`.

| Etiqueta | Registro | Precepto | Severidad | Qué falta para cerrarla |
| :--- | :--- | :--- | :--- | :--- |
| O-1 | `D-7` | LIS 11.4, párrafo primero | `alta` | Fuente fijada (Código de Comercio o PGC en `sources/`) o ADR con firma de revisor jurídico sobre el reparto del componente financiero |
| O-2 | `D-8` | LIS 11.4, párrafo cuarto | `alta` | ADR nuevo o enmienda de este con firma de revisor jurídico, y fuente de la magnitud del crédito |
| O-3 | `D-9` | LIS 11.4, párrafo primero | `media` | Fuente fijada (norma contable o modelo de declaración) o firma de revisor jurídico sobre forma e irrevocabilidad |
| O-4 | `D-10` | LIS 11.4, párrafo tercero | `media` | Fuente fijada (norma contable o consulta vinculante) o firma de revisor jurídico |

**O-1 · Alcance de «las rentas» del art. 11.4 sobre el componente financiero.** Lectura que el núcleo
declara: la proporcionalidad alcanza solo al precio de la transmisión, porque el art. 11.1 ya imputa por
devengo lo que la operación devenga con el paso del tiempo. Efecto de la lectura alternativa: la renta
imputable de cada período sería mayor en la parte financiera y el denominador tendría que incluirla.
**El núcleo no la implementa**: con componente financiero devuelve `FinancialComponentNotSeparable`.

**O-2 · Magnitud sobre la que se mide el «importe que no haya sido objeto de integración».** ¿El importe
del crédito pendiente o la renta pendiente de integrar? Las dos lecturas dan deducciones distintas en
cuanto el deterioro y el crédito no coincidan. **El núcleo no la implementa**: no publica la deducción y
el deterioro queda en `W4-IS-10` con salida discriminada.

**O-3 · Forma, plazo e irrevocabilidad de la opción por el criterio del devengo.** El texto dice
«excepto que la entidad decida aplicar el criterio del devengo» y no fija ni la forma de la decisión, ni
el plazo, ni si se puede revertir, ni su reflejo contable. **El núcleo no la implementa**: con la opción
a `true` devuelve `AccrualElectionNotAccredited`.

**O-4 · Renta que se entiende obtenida en un endoso, descuento o cobro anticipado parcial.** Para el
suceso que alcanza a todos los importes aplazados la lectura es la de §6: toda la renta pendiente. Para
el suceso parcial el texto no fija si se imputa toda la renta pendiente o solo la parte proporcional al
importe anticipado. **El núcleo no la implementa**: devuelve `PartialEarlyRealisationNotDeterminable`.

**Consecuencia de la separación, dicha sin adorno.** Las cuatro dudas ya **no** se registran en el
cierre del Planner del núcleo: ese cierre declara lo que el ticket implementa, y el ticket no implementa
estos casos. Se registran en el **registro formal del fragmento** (`open_doubts`), que `check_repo.py`
valida: una duda abierta de severidad `alta` o con `needs_adr` que no bloquee un ticket o un scope
declarado bloqueado es un **error**, no un aviso, y un ticket con `validation_blockers` no puede estar
`validado_aeat` en `docs/COVERAGE.md`. No se ha rebajado ninguna severidad ni se ha puesto `needs_adr:
false` para que una puerta salga en verde: la puerta estricta de cierres sigue siendo la misma y
`collect_reports.py --strict` sigue fallando en cuanto una duda abierta se declare en un cierre.

## 13. Consecuencias

1. **Spec recongelada.** `docs/wave4_backlog/sociedades.json` publica la nueva `catala_metadata` de
   `W4-IS-07` con su `catala_metadata_sha256` recalculado
   (`999284407369b4f1383247e11da26c2a6962cd829d0ca5f996030c002ba0a687`), y el extracto de la huella
   viaja al esqueleto `src/lis/2026/lis_taxable_base.catala_en.md`. El bloque de `W4-IS-07` dentro de
   `planner_freeze` se sustituye por la spec r3 —para que el fragmento no publique dos contratos
   contradictorios de los mismos scopes— y su huella se recalcula; los otros siete bloques del
   fragmento no cambian.
2. **Contratos conservados.** `LisTaxableBase` (arts. 10.1 y 10.3) y el bloque de reversión
   (`reversal_amount`, `reversal_of_non_deductible_expense`, `imputable_reversal_income`, arts. 11.5 y
   11.6) se mantienen con los mismos nombres y tipos: su lectura no tenía defecto.
3. **Entregas anteriores.** Las entregas de #14 y #15 **quedan anuladas por la spec** y las dos PR
   **siguen abiertas y en borrador** como evidencia del defecto. No se rebasan sobre el recongelado. El plan de migración está en
   `docs/reports/W4-IS-07_recongelado_migracion.md`.
4. **Consumidores.** Ningún módulo de `src/` consume hoy las salidas de `W4-IS-07`. Los consumidores
   afectados son de documentación y de contrato —`docs/SYMBOLS_INDEX.md` (autogenerado),
   `docs/GLOSSARY.md` vía `docs/glossary_proposals/W4-IS.md`, `docs/COVERAGE.md`,
   `docs/CASE_JOINT_TAX_OPTIMIZATION.md` y el cierre del Planner—.
5. **Pruebas exigibles a las dos suites nuevas** (§13.5 del plan de migración):
   - **coste distinto de cero** en al menos dos casos, con `operation_rent ≠ total_consideration`;
   - **varios períodos** de la misma operación, con la suma telescópica exacta;
   - **integración y conservación del delta**: el caso de 400 contable y 200 + 200 fiscal dentro de
     `LisTaxableBase`, con ajustes −200 y +200 y base imponible 200 en cada período; la suma de los
     ajustes de la serie igual a cero; y un caso con diferencia de valoración de `W4-IS-04` en el que el
     residuo sea exactamente el ajuste de valoración y no el delta;
   - **estado no determinista**: entrada incoherente, operación no aplazada, componente financiero,
     opción por el devengo y anticipo parcial; en todos, `amounts` `Absent` y **ninguna** aserción sobre
     una cifra;
   - **fronteras**: `$0` con `zero_divisor`, el corte del año del art. 11.4 en `|fecha + 1 año|` exacto
     y un día a cada lado (`boundary_dates`), lista vacía y de un solo vencimiento
     (`empty_and_singleton_list`) y renta negativa (`negative_money`);
   - **art. 11.3.1.º, párrafo segundo**: gasto devengado antes y contabilizado después con la prueba
     positiva, con la negativa y con `ProofNotAvailable`; ingreso contabilizado antes; las dos
     direcciones contrarias; registro en reservas con y sin norma; gasto no registrado y la excepción
     del elemento amortizable libremente; el mismo ítem evaluado en los dos períodos afectados.
6. **Procedencia.** `W4-IS-07` sigue en `pendiente` en `docs/COVERAGE.md`. Este ADR no valida nada:
   ningún estado pasa a `validado_aeat` ni a `auditado`.

## 13 bis. Dependencias y efectos pendientes (IS-01, IS-03, IS-04, IS-05)

La revisión r3 pide definir la dependencia de IS-04 y los efectos de IS-01 e IS-03. Quedan declarados en
`dependency_effects` del ticket:

- **`W4-IS-04`** (arts. 16 a 18) entra en `depends_on` porque su corrección de valoración alimenta
  `tax_adjustments`. Su ajuste es un concepto propio: **no** entra en `operation_rent`, **no** entra en
  `accounting_rent_in_period` por esta vía y **no** se suma al delta de imputación. La prueba de
  integración exige que el residuo de la serie de ajustes sea exactamente su ajuste de valoración; si se
  contara dos veces, la identidad fallaría.
- **`W4-IS-01`** (arts. 12 y 13) y **`W4-IS-03`** (art. 15) publican correcciones que entran como
  entradas de `tax_adjustments`. El módulo **no** las calcula ni las presume, y no puede deduplicarlas:
  mientras sus contratos no estén cerrados, la base compuesta **no se cita como final** y el optimizador
  la marca `fuera_de_alcance`. La reversión del art. 11.5 y 11.6 sí se modela aquí, pero no decide si el
  gasto era deducible: eso es de IS-03.
- **`W4-IS-05`** publica `applied_loss_offset`; el contrato no cambia.

Ninguna de estas dependencias añade una salida ni cambia un tipo. Es una dependencia de **contrato y
composición**, no de interfaz.

**Límite explícito de `LisTaxableBase`.** Su salida `taxable_base` es un `money` sin estado: es la
aritmética de lo que el llamador aporta y **no acredita** que `tax_adjustments` esté completo. Mientras
IS-01, IS-02, IS-03 o IS-04 no estén cerrados, la base compuesta no se cita como final ni se usa para
una recomendación de escenario; el optimizador la marca `fuera_de_alcance`. Ponerle un estado al
`scope` obligaría a cambiar su contrato y el de sus consumidores, y no es lo que la revisión pide:
lo que pide es que la exclusión sea visible, y aquí lo es en `dependency_effects` y en esta nota.

## 14. Indicaciones por rol

- **Coder (nuevo, sobre la spec r3).** Copia la `catala-metadata` **completa y sin cambios** desde
  `docs/wave4_backlog/sociedades.json`, con la huella que declare el fichero. Prohibido renombrar campos,
  añadir salidas, derivar la renta de los cobros o publicar `money` fuera del bloque `amounts`. Los
  estados no deterministas se publican siempre y con `amounts` `Absent`; no se sustituyen por `$0.00`.
  Divisores guardados como manda §10.5, signo conservado como manda §10.4 y un solo redondeo por
  acumulado como manda §10.2. El delta `tax_adjustment_amount` se calcula como manda §4 bis y **no** se
  sustituye por `period_rent`. La prueba de no tributación inferior se deriva de las cuotas recibidas,
  nunca de las fechas. Los tests cubren §13.5 con los cuatro puntos de frontera por umbral.
- **Oracle (nuevo, ciego).** Recibe solo la spec congelada, el texto fijado de los arts. 10, 11 y 28 y
  la ruta de su fichero. No lee el módulo ni los tests del Coder, ni los valores esperados de #15. Sus
  casos se calculan a mano desde el BOE, con coste distinto de cero, varios períodos, el delta
  fiscal-contable, los estados no deterministas, las cuotas comparadas de la prueba y las fronteras de
  §13.5. Si un caso discrepa, se escala con su cierre; no se ajusta.
- **Auditor.** Revisa en el diff que la renta no se ha vuelto a derivar de los cobros, que el ajuste es
  el delta y no la renta fiscal, que ningún acumulado se publica como importe del período, que el art. 28
  no se usa como fecha de imputación, que el tope del 100 % no publica una entrada incoherente, que
  ninguna salida `money` sustituye a `amounts` cuando el estado no es determinista y que las cuatro dudas
  de §12 no se han cerrado por la puerta de atrás (componente financiero colado en `operation_rent`,
  deterioro cableado a `pending_rent_not_integrated`, anticipo parcial resuelto por conveniencia o
  `ProofNotAvailable` convertido en prueba negativa).

## 15. Cambios de la revisión r2 (GitHub `6350916191`, 2026-12-15)

La revisión fue **estática**: el revisor leyó el ADR, la `catala-metadata` y el texto fijado, y no
ejecutó Catala. Sus cinco puntos se contestan aquí con el cambio que produce cada uno; la huella del
contrato pasó de `1edff446d12b9fb92dfbea169e4dbabb5c246ea039af8ae800a2838f0979a4be` a
`e01b3ecfe4271bda1a4a6472c8da2c8eb5276daf0ac20d3d3a6c5d056bab8545` (y en r3 a la de §13.1).

| Punto de la revisión | Qué se corrige | Dónde |
| :--- | :--- | :--- |
| 1. Añadir la renta a plazos al resultado contable la duplica; definir el delta fiscal-contable; `W4-IS-04` sin `depends_on` | Se publica `tax_adjustment_amount = period_rent − accounting_rent_in_period`, con el ejemplo 400 / 200 + 200 → −200 / +200; se prohíbe pasar la renta fiscal como ajuste; `W4-IS-04` entra en `depends_on` y su ajuste de valoración se separa del delta | §4 bis, §13 bis y §13.5 |
| 2. Telescopaje exige calendario coherente y criterio estable; el tope oculta un dato incoherente; no publicar con entrada inválida | Se valida el calendario en el estado discriminado; el tope queda como guarda aritmética que no legitima nada; estado distinto de determinista ⇒ `amounts` `Absent` | §3, §10.6 a §10.8 y §13.5 |
| 3. `receivable_not_yet_integrated_amount` no es `pending_rent_not_integrated`; §9 no puede presentar O-2 como cerrada; O-4 inexistente; aclarar anticipos parciales | El importe del crédito no se cablea a la renta pendiente; §9 se declara provisional y el deterioro sale a `W4-IS-10`; O-1 a O-4 siguen abiertas; la remisión a O-4 se corrige y el anticipo parcial se documenta como O-4 | §9, §11, §12 y §16 |
| 4. El booleano de la prueba no distingue «no disponible» de «negativa»; evidencia por ejercicios | `LisLowerTaxationProof` con `ProvenNoLowerTaxation`, `ProvenLowerTaxation` y `ProofNotAvailable`; la evidencia pasa a cuotas comparadas | §8(c) y §16.3 |
| 5. Conservar renta/precio, fechas y diferencia de acumulados; IS-09 bloqueado; no fusionar #14/#15 | No se toca lo que la revisión aprueba; `W4-IS-09` sigue `needs_adr: true` y sin lanzar; #14 y #15 siguen abiertas | §2 a §4, §11 y §13.3 |

## 16. Cambios de la revisión r3 (GitHub `6352541136`, 2026-12-15)

La revisión también es **estática**. Confirma las correcciones de r2 y añade seis exigencias que este
ADR resuelve sin rebajar ninguna severidad y sin cerrar ninguna duda.

### 16.1 Núcleo determinista separado de las decisiones pendientes

`W4-IS-07` publica solo lo que la lectura literal del texto fijado permite sin supuesto controvertido:
`LisTaxableBase` (arts. 10.1 y 10.3), `LisDeferredPriceOperation` (art. 11.4, párrafos primero a
tercero, sin componente financiero, sin opción por el devengo y sin anticipo parcial) y
`LisAccountingImputation` (art. 11.3.1.º, 11.5 y 11.6). Los cuatro casos excluidos tienen dueño
—`W4-IS-10`, bloqueado— y no se cuelan en el núcleo: el contrato devuelve estado no determinista y
`amounts` `Absent`, y `scope_states`/`exclusions` lo declaran de forma legible por máquina.

### 16.2 Resultado discriminado y prohibición del cero como cifra

La revisión pide que «una cifra placeholder no pueda consumirse como válida», también en el scope
contable y en el deterioro. La forma es la misma en los tres: un estado obligatorio y el bloque de
importes `optional`. `LisDeferredRentOutcome`, `LisAccountingImputationOutcome` y la salida del deterioro
de `W4-IS-10` siguen ese patrón. Un consumidor que necesite la renta **tiene que** comprobar el estado:
si no es determinista, `amounts` no existe y no hay `$0.00` que interpretar como renta cero. El
optimizador de `docs/CASE_JOINT_TAX_OPTIMIZATION.md` trata ese caso como `fuera_de_alcance`, no como un
escenario con carga cero.

### 16.3 Prueba de no tributación inferior referida al cálculo real

Se sustituye `no_lower_taxation_evidence_periods: list of date` por
`no_lower_taxation_evidence: list of LisLowerTaxationComparison`, con las dos cuotas completas de cada
período comparado. Las fechas solas ya no acreditan nada; el estado se **deriva** de las cuotas y
`ProofNotAvailable` sigue siendo distinto de `ProvenLowerTaxation` (§8.c).

### 16.4 Registro formal de las dudas y exclusiones exigibles

Las dudas no se borran ni se rebajan: pasan al registro del fragmento con su id, su etiqueta O-x, su
severidad original y `needs_adr: true`, y con `blocks` apuntando al ticket bloqueado. `check_repo.py`
comprueba que cada scope bloqueado cite una duda abierta, que cada exclusión y cada
`validation_blockers` existan, que cada dependencia declarada esté en `depends_on`, que una duda abierta
de severidad `alta` o con `needs_adr` no quede sin efecto y que un ticket con dudas bloqueantes no esté
`validado_aeat` en `docs/COVERAGE.md`. El consumidor y el optimizador ven la exclusión en el contrato y
en el estado del ticket, no en una nota de color.

### 16.5 No se elude ninguna puerta

`collect_reports.py --strict` no se toca: sigue fallando ante una duda abierta de severidad `alta` o con
`needs_adr` declarada en un cierre. Lo que cambia es **qué declara cada cierre**: el del núcleo declara
lo que el núcleo implementa, y las dudas viven en el registro que el validador del fragmento sí mira.
`python3 scripts/check_repo.py` y `python3 scripts/collect_reports.py --strict` se ejecutan y su código
de salida se publica en la PR; no se desactiva ninguna comprobación obligatoria.

### 16.6 Sin Coder ni Oracle hasta la revisión personal del diff

`W4-IS-07` queda con `launch: false` y `launch_gate` explícito: no se emite prompt de Coder ni de Oracle
hasta que ChatGPT revise personalmente el diff y lo apruebe. `W4-IS-10` y `W4-IS-09` quedan además
bloqueados por sus dudas y por `needs_adr`. Ninguna rama de #14/#15/#20 se fusiona ni se cierra en este
cambio.

### 16.7 Resumen de la tabla de cambios

| Punto de la revisión `6352541136` | Qué se corrige | Dónde |
| :--- | :--- | :--- |
| Separar el alcance determinista de las decisiones pendientes, con contrato de resultado opcional/estado obligatorio | Núcleo de tres scopes; cuatro casos excluidos con estado no determinista y `amounts` `Absent`; `W4-IS-10` bloqueado | §16.1, §16.2 y §12 |
| El deterioro sigue `money` sin estado y O-2 bloquea | El deterioro sale del núcleo y su salida discriminada vive en `W4-IS-10` | §9 y §16.2 |
| La prueba de tributación inferior exige evidencias reales de períodos, no fechas | `LisLowerTaxationComparison` con las dos cuotas; estado derivado | §8(c) y §16.3 |
| Mantener el registro original de dudas de severidad alta y las exclusiones exigibles | `open_doubts` D-7 a D-10 con severidad original y `needs_adr: true`; `blocks`, `exclusions`, `validation_blockers` y comprobación en `check_repo.py` | §12 y §16.4 |
| No rebajar severidad ni `needs_adr` para verde; no eludir `check_repo` ni `collect_reports` | Severidades intactas; la puerta estricta no cambia; el cierre del núcleo declara solo lo que implementa | §12, §16.4 y §16.5 |
| Definir dependencia IS-04 y efectos de IS-01/IS-03; planificar la migración | `depends_on` con IS-04 y `dependency_effects` con las cuatro dependencias; plan de migración actualizado | §13 bis y el plan de migración |
| No iniciar Coder ni Oracle hasta la revisión personal de ChatGPT | `launch: false` y `launch_gate` en el ticket; ninguna rama se fusiona | §16.6 |
