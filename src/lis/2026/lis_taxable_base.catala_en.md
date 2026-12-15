> Module Lis_taxable_base
> Using Fiscal_types

# W4-IS-07 — Concepto y determinación de la base imponible con certificación de completitud, imputación temporal del ordinal 2.º del art. 11.3.1.º y núcleo determinista de la renta de la operación a plazos

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/sociedades.json`, ticket `W4-IS-07`; artículos: LIS 10, LIS 11). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

**Revisión r4 del 2026-12-15, coordinada con la revisión de #29, #28 y #26
(`docs/ADR/038-recongelado-w4-is-07-renta-y-devengo.md` §17).** Sobre el núcleo determinista de la r3
cambian dos cosas y ninguna lectura del BOE: (1) `LisTaxableBase` deja de publicar una cifra suelta y
publica `LisTaxableBaseOutcome` con estado y bloque de importes `optional`; solo hay base con el agregado
de correcciones certificado completo y con la compensación de bases imponibles negativas que publica
`LisLossOffset` con su límite del art. 26.1 acreditado, porque una suma de lo que aporta el llamador no es
una base validada (ADR 038 §17.2); (2) `LisAccountingImputation` **no** recibe ni publica la reversión del
art. 11.5: se retiran `reversal_amount` y el booleano `reversal_of_non_deductible_expense` y la salida
`imputable_reversal_income`, y la reversión pasa a tener propietario único en `W4-IS-11`
(`docs/ADR/039-propuesta-techo-y-reversion.md` §3 y §5). El booleano no podía expresar una reversión
parcial ni una con reversiones previas, y con las dos puertas abiertas la misma reversión podía contarse
dos veces (ADR 038 §17.3).

**Revisión r6 del 2026-12-15, coordinada con la revisión #66 del PR
(`docs/ADR/038-recongelado-w4-is-07-renta-y-devengo.md` §18).** La revisión acepta tres hallazgos del
ordinal 2.º del art. 11.3.1.º y recongela solo ese `scope`: (1) la materialidad se decide entre
PERÍODOS IMPOSITIVOS y no entre fechas, de modo que cada fecha entra con el cierre del período al que
pertenece (`accrual_period_end_date` y `accounting_record_period_end_date`) y el conjunto afectado
(`affected_period_ends`) pasa a ser un interno derivado de los dos cierres en lugar de una entrada del
llamador; (2) con los dos cierres iguales no hay excepción del párrafo segundo ni prueba de cuotas que
aportar (§18.3); (3) la evidencia de cuotas tiene que ser exactamente el conjunto afectado —sin
duplicados, sin ausencias y sin ningún período ajeno— y la prueba se evalúa solo sobre los períodos
afectados, para que la cuota de un ejercicio que no es de ninguno de los dos no pueda mover la
deducción de período (§18.2). La letra de los arts. 10, 11.3.1.º y 11.4 y el contrato de cuotas no
cambian.

**Revisión r7 del 2026-12-15 (§18.1, segunda redacción de la pertenencia al período).** La r6 exigía que
el cierre declarado de una fecha que no cae en el período que se calcula no fuese posterior a
`previous_period_end_date`, y eso dejaba sin cierre posible toda fecha POSTERIOR al período calculado,
que es justo el supuesto que el párrafo segundo nombra —gasto contabilizado en un período posterior—:
el caso material de dos períodos salía `ImputationDatesIncoherent`. La comprobación pasa a ser de
posición, con las tres ramas posibles, y no cambia ninguna declaración: la fecha dentro del período
calculado lleva `period_end_date`; la fecha posterior lleva un cierre posterior a `period_end_date`; y
en el resto el cierre no es posterior a `previous_period_end_date` ni anterior a la propia fecha,
porque ningún período impositivo cierra entre el cierre anterior y el que se calcula.

El componente financiero, la opción por el devengo, el deterioro del párrafo cuarto y el anticipo parcial
siguen fuera: el contrato devuelve estado no determinista y `amounts` `Absent`, y su modelado queda en el
ticket bloqueado `W4-IS-10`. La huella de esta revisión es
`e3b42581398017f758ad01835602996486555a508c17f701a1ac22211a0d25d4`. Una entrega calculada contra una huella anterior no sirve: hay que rehacerla sobre este texto.

No se lanza Coder ni Oracle de este contrato hasta la revisión personal del diff por ChatGPT
(ADR 038 §16.6 y §17.6). W4-IS-11 no se lanza hasta que sus tres dudas (D-11 a D-13) tengan fuente fijada
o firma de revisor jurídico.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin cambios**
(huella `e3b42581398017f758ad01835602996486555a508c17f701a1ac22211a0d25d4`) al implementar el bloque `catala`.

```catala-metadata
declaration structure LisTaxAdjustment:
  # Art. 10.3: corrección del resultado contable por aplicación de los preceptos de esta Ley, con
  # el signo que resulte (positiva si aumenta la base imponible, negativa si la disminuye).
  data adjustment_amount content money

declaration enumeration LisAdjustmentsCertification:
  # Art. 10.3: certificación del agregado de correcciones. Cada corrección la publica el ticket que
  # la posee (W4-IS-01 a W4-IS-04); el llamador no puede declarar completo un agregado al que le
  # falta una (ADR 038 §13 bis y §17.2). Tampoco puede declararlo completo si al período le
  # corresponde una reversión de los arts. 11.5 o 11.6 y su dueño único (`W4-IS-11`) no la ha
  # publicado: la omisión de la reversión aplicable no es una base certificada (ADR 038 §17.9).
  -- AdjustmentsCertifiedComplete
  -- AdjustmentsCertifiedIncomplete

declaration enumeration LisLossOffsetLimitCertification:
  # Art. 10.1 y 26.1: acreditación de que el importe compensado es el que publica W4-IS-05
  # (LisLossOffset) con el límite del art. 26.1 ya aplicado a este período (ADR 025 §2). El límite
  # lo calcula su dueño; este scope no lo recalcula ni lo presume (ADR 038 §17.2).
  -- LossOffsetLimitCertified
  -- LossOffsetLimitNotCertified

declaration enumeration LisTaxableBaseStatus:
  # Art. 10.1 y 10.3: estado del contrato. Solo BaseDeterminedFromCertifiedInputs publica importes;
  # los demás estados no son una cifra y ningún consumidor puede sustituirlos por $0.00
  # (ADR 038 §10.8, §16.2 y §17.2).
  -- BaseDeterminedFromCertifiedInputs
  -- AdjustmentsNotCertifiedComplete
  -- LossOffsetLimitNotCertified

declaration structure LisTaxableBaseAmounts:
  # Art. 10.1: renta del período antes de la compensación y base imponible después de ella. Las dos
  # pueden ser negativas y el signo se conserva (ADR 003 §4.1).
  data income_before_loss_offset content money
  data taxable_base content money

declaration structure LisTaxableBaseOutcome:
  # Art. 10.1 y 10.3: resultado discriminado de la base. `amounts` es `Absent` en todo estado
  # distinto del determinado.
  data base_status content LisTaxableBaseStatus
  data amounts content optional of LisTaxableBaseAmounts

declaration scope LisTaxableBase:
  # Art. 10.1 y 10.3: la base imponible es la renta obtenida en el período minorada por la
  # compensación de bases imponibles negativas de períodos anteriores. El scope no calcula las
  # correcciones ni la compensación: las recibe, las suma y solo publica cifra si el agregado está
  # certificado completo y la compensación acredita su límite (ADR 038 §13 bis y §17.2).
  input accounting_result content money
  input tax_adjustments content list of LisTaxAdjustment
  input adjustments_certification content LisAdjustmentsCertification
  input prior_period_loss_offset content money
  input loss_offset_limit_certification content LisLossOffsetLimitCertification
  internal income_before_loss_offset content money
  internal base_status_when_determined content LisTaxableBaseStatus
  internal amounts_when_determined content LisTaxableBaseAmounts
  output outcome content LisTaxableBaseOutcome

declaration structure LisDeferredInstalment:
  # Art. 11.4, párrafo segundo: cada pago sucesivo (o el único) con su importe y su vencimiento.
  data instalment_amount content money
  data instalment_due_date content date

declaration enumeration LisImputationCriterion:
  # Art. 11.4, párrafo primero: criterio que el núcleo determinista puede afirmar. La opción por el
  # criterio del devengo no se presume (ADR 038 §12 O-3): su caso devuelve
  # AccrualElectionNotAccredited y no publica importe.
  -- DueInstalmentsOfDeferredPrice
  -- AccrualNotADeferredOperation

declaration enumeration LisDeferredRentStatus:
  # Art. 11.4: estado del contrato. Solo DeterministicRentComputed publica importes; los demás
  # estados no son una cifra y no se pueden consumir como renta (ADR 038 §10.8 y §16).
  -- DeterministicRentComputed
  -- DeferredPriceInputsIncoherent
  -- NotADeferredPriceOperation
  -- FinancialComponentNotSeparable
  -- AccrualElectionNotAccredited
  -- PartialEarlyRealisationNotDeterminable

declaration structure LisDeferredRentAmounts:
  # Art. 11.4, párrafos primero a tercero, y arts. 10.1 y 10.3: importes del período. Solo existen
  # cuando outcome_status es DeterministicRentComputed.
  data period_rent content money
  data pending_rent_not_integrated content money
  data tax_adjustment_amount content money

declaration structure LisDeferredRentOutcome:
  # Art. 11.4: resultado discriminado. `amounts` es `Absent` en todo estado distinto del
  # determinista, también cuando el motivo es una cuestión interpretativa abierta.
  data outcome_status content LisDeferredRentStatus
  data imputation_criterion content LisImputationCriterion
  data amounts content optional of LisDeferredRentAmounts

declaration scope LisDeferredPriceOperation:
  # Art. 11.4, párrafos primero a tercero: renta de la operación imputable al período y ajuste
  # fiscal-contable que la lleva al resultado contable. La renta (operation_rent) y la
  # contraprestación (total_consideration) son magnitudes distintas: la proporción se forma con
  # los cobros exigibles sobre la contraprestación total y se aplica a la renta, nunca a los
  # cobros (ADR 038 §1 y §4). El componente financiero, la opción por el devengo y el anticipo
  # parcial quedan fuera del núcleo (ADR 038 §12): con ellos el estado no es determinista y no
  # hay importe publicable.
  input total_consideration content money
  input operation_rent content money
  input accounting_rent_in_period content money
  input instalments content list of LisDeferredInstalment
  input operation_accrual_date content date
  input last_or_only_instalment_due_date content date
  input period_end_date content date
  input previous_period_end_date content date
  input deferred_price_has_financial_component content boolean
  input entity_applies_accrual_criterion content boolean
  input early_realisation_date content optional of date
  input early_realisation_covers_all_deferred_amounts content boolean
  internal deferred_price_period_exceeds_one_year content boolean
  internal period_closes_are_ordered content boolean
  internal instalments_are_ordered_and_not_before_operation_accrual content boolean
  internal last_instalment_matches_maximum_due_date content boolean
  internal instalments_sum_matches_total_consideration content boolean
  internal amounts_are_not_negative content boolean
  internal early_realisation_not_before_operation_accrual content boolean
  internal deferred_price_inputs_are_coherent content boolean
  internal due_instalments_through_period_end content money
  internal due_instalments_through_previous_period_end content money
  internal payable_share_through_period_end content decimal
  internal payable_share_through_previous_period_end content decimal
  internal rent_imputable_through_period_end content money
  internal rent_imputable_through_previous_period_end content money
  internal period_rent_amount content money
  internal pending_rent_amount content money
  internal tax_adjustment_delta content money
  internal outcome_status content LisDeferredRentStatus
  output outcome content LisDeferredRentOutcome

declaration enumeration LisAccountingRecord:
  # Art. 11.3.1.º, párrafo primero: dónde quedó registrado contablemente el ingreso o el gasto.
  -- ProfitAndLossAccount
  -- ReserveAccount
  -- NotRecordedInAccounts

declaration enumeration LisImputationOutcome:
  # Art. 11.3.1.º, párrafos primero y segundo: qué se integra en el período que se calcula.
  -- ImputedInPeriodByAccrual
  -- ImputedInPeriodByAccountingRecord
  -- ImputedInAnotherPeriod
  -- ExpenseNotDeductible

declaration structure LisLowerTaxationComparison:
  # Art. 11.3.1.º, párrafo segundo, in fine: la prueba se refiere al cálculo real de las dos
  # liquidaciones del período —cuota por los apartados anteriores y cuota siguiendo el registro
  # contable—, no a una fecha ni a un importe aislado (ADR 038 §8.c y §16.3). `evidence_period_end`
  # es el cierre del período comparado y la lista es exactamente el conjunto de los períodos
  # afectados: cada uno comparece una sola vez, ninguno puede faltar y ninguno sobra. Un período
  # repetido no es una comparación más, una lista a la que le falta el período del devengo o el del
  # registro contable no acredita nada, y la cuota de un período que no es de ninguno de los dos no
  # puede decidir el período del ítem (ADR 038 §17.9 y §18.2).
  data evidence_period_end content date
  data quota_under_preceding_apartados content money
  data quota_under_accounting_record content money

declaration enumeration LisLowerTaxationProof:
  # Art. 11.3.1.º, párrafo segundo, in fine: resultado de la prueba de no tributación inferior.
  # ProofNotAvailable es un estado propio: no acredita nada y no se confunde con la prueba
  # negativa, que sí decide la excepción (ADR 038 §8.c).
  -- ProvenNoLowerTaxation
  -- ProvenLowerTaxation
  -- ProofNotAvailable

declaration enumeration LisAccountingRecordExceptionStatus:
  # Art. 11.3.1.º, párrafo segundo: por qué la excepción del registro contable se aplica o no.
  -- AccountingRecordExceptionNotApplicable
  -- AccountingRecordExceptionApplied
  -- AccountingRecordExceptionRejectedLowerTaxation
  -- AccountingRecordExceptionRejectedProofNotAvailable

declaration structure LisAccountingImputationDetermination:
  # Art. 11.3.1.º, párrafos primero y segundo: calificación e importes del período. O están todos o
  # no hay determinación: el estado y el bloque no se pueden separar. La reversión del art. 11.5 no
  # se publica aquí: su propietario único es LisNonDeductibleExpenseReversal (W4-IS-11, ADR 039 §3
  # y §5) y este scope solo imputa y califica (ADR 038 §17.3).
  data deductible_expense content money
  data integrable_income content money
  data imputation_outcome content LisImputationOutcome
  data exception_status content LisAccountingRecordExceptionStatus

declaration enumeration LisAccountingImputationStatus:
  # Art. 11.3.1.º: estado del contrato del ordinal 2.º. Con las fechas incoherentes o con la
  # evidencia de cuotas incompleta no se publica importe; el estado no se sustituye por un cero
  # (ADR 038 §10.8, §16.2 y §17.9).
  -- ImputationDetermined
  -- ImputationDatesIncoherent
  -- ImputationEvidenceIncomplete

declaration structure LisAccountingImputationOutcome:
  # Art. 11.3.1.º: resultado discriminado. `determination` es `Absent` en todo estado distinto de
  # ImputationDetermined, también en ImputationEvidenceIncomplete: sin la prueba del párrafo
  # segundo no se sabe en qué período se integra el ítem y no hay calificación que publicar
  # (ADR 038 §17.9).
  data outcome_status content LisAccountingImputationStatus
  data lower_taxation_proof content LisLowerTaxationProof
  data determination content optional of LisAccountingImputationDetermination

declaration scope LisAccountingImputation:
  # Art. 11.3.1.º, párrafos primero y segundo: registro contable y período correcto de imputación
  # (ADR 038 §8). Lo que el precepto compara es el PERÍODO IMPOSITIVO, no la fecha, y por eso cada
  # fecha entra con el cierre del período al que pertenece: `accrual_period_end_date` y
  # `accounting_record_period_end_date`, acreditados por el llamador (ADR 038 §18.1). El conjunto
  # afectado no lo declara el llamador: se deriva de esos dos cierres —uno si son iguales, dos y sin
  # repetir si no lo son— y el contrato publica internamente `affected_period_ends` con él. Una
  # fecha tiene que pertenecer de verdad al período que declara, y del período que se calcula solo se
  # conocen su cierre y el anterior: la comprobación es de posición, con las tres ramas posibles. Si
  # la fecha cae en `(previous_period_end_date, period_end_date]`, su cierre es `period_end_date` y
  # solo entonces. Si cae después de `period_end_date`, su cierre es posterior a `period_end_date` y
  # solo entonces —es el período en el que el gasto se registra más tarde, el supuesto que el párrafo
  # segundo nombra—. Y si no cae ni en el período que se calcula ni después de él, su cierre no es
  # posterior a `previous_period_end_date` ni anterior a la propia fecha, porque un período
  # impositivo no puede cerrar entre el cierre anterior y el que se calcula. No se presupone que el
  # período impositivo coincida con el año natural: solo se comparan cierres y fechas entre sí
  # (ADR 038 §18.1).
  # Con los dos cierres iguales el ítem está en el mismo período impositivo: no hay excepción del
  # párrafo segundo que acreditar, no se pide prueba de cuotas y decide la regla general del
  # apartado 1 (ADR 038 §18.3). Con cierres distintos y la dirección asimétrica del precepto —gasto
  # registrado en un período posterior al del devengo o ingreso registrado en uno anterior— la
  # excepción es material y `no_lower_taxation_evidence` tiene que traer exactamente una comparación
  # por cada período afectado: sin duplicados, sin ausencias y sin ningún período no afectado. Si
  # falta o sobra algo, el estado es `ImputationEvidenceIncomplete` y `determination` es `Absent`:
  # falta la prueba, no se presume la regla general, no se publica una cifra y la cuota de un
  # ejercicio ajeno a los dos no puede mover la deducción de período (ADR 038 §17.9 y §18.2).
  # `ProvenLowerTaxation` es la prueba negativa —se acreditó que seguir el registro contable tributa
  # menos y la excepción no se aplica— y no se confunde con `ProofNotAvailable`, que es la ausencia
  # de prueba (ADR 038 §8.c).
  # La reversión del art. 11.5 y 11.6 no entra en este contrato: la posee y la publica
  # LisNonDeductibleExpenseReversal (W4-IS-11), y aquí no se recibe su importe para que la misma
  # reversión no pueda contarse dos veces (ADR 039 §5 y ADR 038 §17.3).
  input item_is_expense content boolean
  input item_amount content money
  input accounting_record content LisAccountingRecord
  input reserve_account_backed_by_legal_or_regulatory_norm content boolean
  input freely_or_accelerated_depreciable_asset content boolean
  input accrual_date content date
  input accrual_period_end_date content date
  input accounting_record_date content date
  input accounting_record_period_end_date content date
  input period_end_date content date
  input previous_period_end_date content date
  input no_lower_taxation_evidence content list of LisLowerTaxationComparison
  internal dates_are_coherent content boolean
  internal accounting_record_is_effective content boolean
  internal expense_recording_requirement_not_met content boolean
  internal affected_period_ends content list of date
  internal accounting_record_period_later_than_accrual_period content boolean
  internal accounting_record_period_earlier_than_accrual_period content boolean
  internal evidence_periods_are_distinct content boolean
  internal evidence_covers_every_affected_period content boolean
  internal evidence_has_no_unaffected_period content boolean
  internal exception_is_material content boolean
  internal no_lower_taxation_proof_is_complete content boolean
  internal no_lower_taxation_proof_from_evidence content LisLowerTaxationProof
  internal exception_applies_to_accounting_record_period content boolean
  internal imputation_period_is_accounting_record_period content boolean
  internal imputation_outcome_when_determined content LisImputationOutcome
  internal exception_status_when_determined content LisAccountingRecordExceptionStatus
  output outcome content LisAccountingImputationOutcome
```

## 1. Texto literal fijado

Copiado sin modificar de `sources/lis_27_2014/2026/BOE-A-2014-12328.md` (norma `LIS_27_2014` del
`sources/MANIFEST.json`: `BOE-A-2014-12328`, ejercicio 2026). Cada cita del código y de este texto va
por línea del fichero fijado.

### Artículo 10, apartados 1 y 3 (líneas 392 y 396)

Texto literal:

1\. La base imponible estará constituida por el importe de la renta obtenida en el período impositivo minorada por la compensación de bases imponibles negativas de períodos impositivos anteriores.

3\. En el método de estimación directa, la base imponible se calculará, corrigiendo, mediante la aplicación de los preceptos establecidos en esta Ley, el resultado contable determinado de acuerdo con las normas previstas en el Código de Comercio, en las demás leyes relativas a dicha determinación y en las disposiciones que se dicten en desarrollo de las citadas normas.

### Artículo 11.3.1.º, párrafos primero y segundo (líneas 406 y 408)

Texto literal:

3\. 1.º No serán fiscalmente deducibles los gastos que no se hayan imputado contablemente en la cuenta de pérdidas y ganancias o en una cuenta de reservas si así lo establece una norma legal o reglamentaria, a excepción de lo previsto en esta Ley respecto de los elementos patrimoniales que puedan amortizarse libremente o de forma acelerada.

Los ingresos y los gastos imputados contablemente en la cuenta de pérdidas y ganancias o en una cuenta de reservas en un período impositivo distinto de aquel en el que proceda su imputación temporal, según lo previsto en los apartados anteriores, se imputarán en el período impositivo que corresponda de acuerdo con lo establecido en dichos apartados. No obstante, tratándose de gastos imputados contablemente en dichas cuentas en un período impositivo posterior a aquel en el que proceda su imputación temporal o de ingresos imputados en las mismas en un período impositivo anterior, la imputación temporal de unos y otros se efectuará en el período impositivo en el que se haya realizado la imputación contable, siempre que de ello no se derive una tributación inferior a la que hubiere correspondido por aplicación de las normas de imputación temporal prevista en los apartados anteriores.

### Artículo 11.4, párrafos primero a cuarto (líneas 414, 416, 418 y 420)

Texto literal:

4\. En el caso de operaciones a plazos o con precio aplazado, las rentas se entenderán obtenidas proporcionalmente a medida que sean exigibles los correspondientes cobros, excepto que la entidad decida aplicar el criterio del devengo.

Se considerarán operaciones a plazos o con precio aplazado, aquellas cuya contraprestación sea exigible, total o parcialmente, mediante pagos sucesivos o mediante un solo pago, siempre que el período transcurrido entre el devengo y el vencimiento del último o único plazo sea superior al año.

En caso de producirse el endoso, descuento o cobro anticipado de los importes aplazados, se entenderá obtenida, en dicho momento, la renta pendiente de imputación.

No resultará fiscalmente deducible el deterioro de valor de los créditos respecto de aquel importe que no haya sido objeto de integración en la base imponible por aplicación del criterio establecido en este apartado, hasta que esta se realice.

### Artículo 11.5 (línea 422): citado y no modelado

Texto literal:

5\. No se integrará en la base imponible la reversión de gastos que no hayan sido fiscalmente deducibles.

### Artículo 26.1 (línea 1480) y artículo 28 (línea 1538)

Texto literal:

1\. Las bases imponibles negativas que hayan sido objeto de liquidación o autoliquidación podrán ser compensadas con las rentas positivas de los períodos impositivos siguientes con el límite del 70 por ciento de la base imponible previa a la aplicación de la reserva de capitalización establecida en el artículo 25 de esta Ley y a su compensación.

El impuesto se devengará el último día del período impositivo.

El art. 28 no fija cuándo se entiende obtenida una renta: solo la fecha de devengo del impuesto.
Por eso la fecha de devengo **de la operación** entra como `operation_accrual_date` y no se toma del
art. 28 (ADR 038 §2).

## 2. Decisiones de modelado

1. **Renta y contraprestación son magnitudes distintas (ADR 038 §1).** El párrafo primero del
   art. 11.4 imputa «las rentas» a medida que son exigibles «los correspondientes cobros»: la
   contraprestación es el denominador de la proporción y la renta de la operación es lo que se
   imputa. La proporción se aplica a `operation_rent` y nunca a `total_consideration`, porque el
   producto de los cobros por la proporción devuelve cobros y solo coincide con la renta cuando el
   valor contable del elemento transmitido es cero.
2. **Gobierna la exigibilidad, no el cobro (§3).** Cada pago entra como `LisDeferredInstalment` con
   su importe y su vencimiento; el acumulado de cada cierre suma los vencimientos anteriores o
   iguales a la fecha de cierre. La fecha de cobro efectivo no es una entrada del contrato.
3. **Importe del período, no acumulado (§4).** `period_rent` es la diferencia entre el acumulado
   hasta el cierre del período y el acumulado hasta el cierre anterior, ambos redondeados una sola
   vez; una resta de `money` no redondea, así que la serie telescopa al último acumulado sin
   céntimos sueltos (§10.2 y §10.3).
4. **El delta fiscal-contable, no la renta (§4 bis).** La renta de la operación ya está en el
   resultado contable del art. 10.3, de modo que lo que entra en la base es
   `tax_adjustment_amount = period_rent − accounting_rent_in_period`, con el signo que resulte.
   Pasar la renta fiscal como corrección la duplica: con resultado contable de 400 en Y y 0 en Y+1 y
   renta fiscal de 200 en cada período los ajustes son −200 y +200, y su suma es cero. La diferencia
   de valoración de los arts. 16 a 18 tiene su propio ajuste en `W4-IS-04` y no entra aquí (§13 bis).
5. **Divisores blindados y signo conservado (§10.4 y §10.5).** `total_consideration` es el único
   divisor del ticket y nunca se usa sin guarda: con `$0.00` no hay cociente y el estado es
   `NotADeferredPriceOperation`. La proporción se acota en el 100 por cien como guarda aritmética, no
   como umbral legal, y una renta negativa se imputa negativa, sin suelo en cero.
6. **El calendario se valida, no se tapa (§3, D8).** El estado publica si los cierres de período
   están ordenados, si los vencimientos no son anteriores al devengo y no son decrecientes, si el
   «último o único plazo» que compara el párrafo segundo es el máximo de la lista, si la suma de los
   importes iguala la contraprestación y si ningún importe es negativo. Con una sola condición que
   falle el estado es `DeferredPriceInputsIncoherent` y `amounts` es `Absent`: el tope del 100 por
   cien no convierte una entrada incoherente en una cifra publicable (§10.6).
7. **Ningún cero hace de cifra (§10.8 y §16.2).** Los tres scopes publican un estado obligatorio y
   un bloque opcional: `amounts` en la renta y en la base, `determination` en el contable. Con un
   estado distinto del determinista el bloque es `Absent`, de modo que ningún consumidor puede leer
   un `$0.00` como renta cero, deducción cero o base cero.
8. **Las tres cuestiones interpretativas abiertas no se cierran por la puerta de atrás (§5, §7 y
   §12).** Con componente financiero el estado es `FinancialComponentNotSeparable`; con la opción por
   el devengo, `AccrualElectionNotAccredited`; con un endoso, descuento o cobro anticipado que no
   alcanza a todos los importes aplazados, `PartialEarlyRealisationNotDeterminable`. En los tres
   casos no hay importe. El suceso total, en cambio, sí es determinista: el párrafo tercero imputa
   toda la renta pendiente en el período del suceso y los posteriores publican renta cero.
9. **El deterioro del párrafo cuarto no se cablea a la renta pendiente (§9).** `pending_rent_not_integrated`
   es renta, no crédito: la deducción del deterioro se modela en `W4-IS-10`, bloqueado, y este
   ticket no la publica. El importe del crédito pendiente no entra en el contrato.
10. **Base solo con certificación (§17.2).** `LisTaxableBase` publica cifra únicamente con
    `AdjustmentsCertifiedComplete` y `LossOffsetLimitCertified`; con las otras dos certificaciones el
    conjunto de importes es `Absent`. El límite del art. 26.1 lo aplica su dueño (`W4-IS-05`) y este
    scope no lo recalcula.
11. **Ordinal 2.º del art. 11.3.1.º (§8).** El registro en la cuenta de pérdidas y ganancias o en una
    cuenta de reservas amparada por norma legal o reglamentaria es requisito del gasto, con la
    excepción del elemento amortizable libre o aceleradamente; un ingreso no registrado se imputa por
    su devengo. La excepción del párrafo segundo es asimétrica: alcanza al gasto contabilizado en un
    período impositivo posterior al del devengo y al ingreso contabilizado en uno anterior, y solo si de
    seguir el registro contable no resulta una tributación inferior. Aportar el registro contable el
    ingreso es imputarlo en ese período; adelantarlo no lo es. La comparación es de período impositivo
    y no de fecha, y por eso cada fecha entra con el cierre del período al que pertenece
    (`accrual_period_end_date` y `accounting_record_period_end_date`, §18.1). Dos fechas distintas
    dentro del período que se calcula —el intervalo `(previous_period_end_date, period_end_date]`— no
    son un período distinto, y ahí manda la regla general del apartado 1 sin exigir la prueba de
    cuotas de dos períodos.
12. **La prueba de no tributación inferior se deriva de cuotas comparadas, no de fechas (§8.c).**
    `no_lower_taxation_evidence` trae, por período comparado, las dos cuotas completas. Con alguna
    cuota inferior siguiendo el registro contable el estado es `ProvenLowerTaxation` (la prueba
    negativa, que rechaza la excepción) y con todas iguales o superiores, `ProvenNoLowerTaxation`.
13. **§17.9 y §18.2 prevalecen sobre la lectura conservadora de §8.c.** Sin la comparación de cuotas de
    todos los períodos afectados no se sabe si la excepción opera, y la regla general no se presume: por
    eso el contrato publica `ImputationEvidenceIncomplete` y `determination` es `Absent`. El estado
    `ImputationEvidenceIncomplete` solo aparece cuando la excepción es material —gasto contabilizado en
    un período posterior al del devengo o ingreso contabilizado en uno anterior, con registro
    efectivo— y la evidencia no es exactamente el conjunto afectado: falta alguna de las dos
    comparaciones, repite un período o trae un período que no es de ninguno de los dos (§18.2). Un
    período ausente no se suple con otro, un período repetido no es una comparación más y la cuota de un
    ejercicio ajeno no puede mover la deducción de período: la prueba se calcula solo sobre las
    comparaciones de los períodos afectados. Con los dos cierres iguales la excepción no es material y
    no se pide prueba alguna (§18.3).
14. **El cierre declarado tiene que ser el del período de su fecha, en las tres ramas (§18.1, r7).** Del
    período que se calcula solo se conocen su cierre y el anterior, y por eso la pertenencia se comprueba
    por posición: la fecha que cae en `(previous_period_end_date, period_end_date]` lleva
    `period_end_date` y solo entonces; la fecha posterior al período calculado lleva un cierre posterior
    a `period_end_date` y solo entonces —es el período en el que el gasto se registra más tarde, el
    supuesto que el párrafo segundo nombra—; y en el resto el cierre no es posterior a
    `previous_period_end_date` ni anterior a la propia fecha. Un cierre anterior a su propia fecha, uno
    que se cuele entre el cierre anterior y el que se calcula —donde no cierra ningún período— o uno que
    no guarde correspondencia con la posición de la fecha los rechaza el contrato con
    `ImputationDatesIncoherent` y `determination` `Absent`, en vez de derivar de ellos un conjunto
    afectado inventado. El ítem devengado en el período que se calcula y contabilizado en uno posterior
    publica aquí `ImputedInAnotherPeriod` con deducción `$0.00` —la excepción lo lleva al período del
    registro— y el importe aparece en el período del registro contable.
15. **La reversión del art. 11.5 no entra en este contrato (§17.3 y ADR 039 §5).** El scope imputa y
    califica; la reversión de gastos no deducibles la posee y la publica `W4-IS-11`, bloqueado. Aquí no
    se recibe su importe ni un booleano que la describa, para que la misma reversión no pueda contarse
    dos veces.

## 3. Los tres `scope` del ticket

La `catala-metadata` de arriba es la congelada por el Planner (huella
`e3b42581398017f758ad01835602996486555a508c17f701a1ac22211a0d25d4`): el código de abajo la
implementa sin renombrar campos, sin añadir salidas y sin tocar el bloque.

```catala
scope LisTaxableBase:
  # Art. 10.1 y 10.3: la renta del período antes de la compensación es el resultado contable corregido
  # por el agregado de correcciones que publican los tickets que las poseen (W4-IS-01 a W4-IS-04).
  # Suma de importes legales en `money`, sin producto ni división: no redondea (ADR 003 §3.c.3).
  definition income_before_loss_offset equals
    accounting_result
    + (Money.sum of (map each adjustment among tax_adjustments to adjustment.adjustment_amount))

  # Art. 10.1: la base imponible es la renta del período minorada por la compensación de bases
  # imponibles negativas de períodos anteriores. El importe compensado entra ya acotado por el límite
  # del art. 26.1, que aplica su dueño (W4-IS-05); aquí solo se resta. El signo se conserva: una base
  # negativa es una base negativa y no se acota en cero (ADR 003 §4.1).
  definition amounts_when_determined equals
    LisTaxableBaseAmounts {
      -- income_before_loss_offset: income_before_loss_offset
      -- taxable_base: income_before_loss_offset - prior_period_loss_offset
    }

  # Art. 10.3 y ADR 038 §17.2: el único estado que publica cifra. Los otros dos declaran el hecho que
  # falta y no son un importe (§10.8 y §16.2).
  definition base_status_when_determined equals
    LisTaxableBaseStatus.BaseDeterminedFromCertifiedInputs

  definition outcome equals
    LisTaxableBaseOutcome {
      # La incompletitud del agregado se declara antes que la del límite: si faltan las dos cosas, la
      # que el llamador puede completar con su propia lista es la primera.
      -- base_status:
           (if adjustments_certification = AdjustmentsCertifiedComplete
                and loss_offset_limit_certification = LossOffsetLimitCertified
            then base_status_when_determined
            else if adjustments_certification = AdjustmentsCertifiedIncomplete
            then LisTaxableBaseStatus.AdjustmentsNotCertifiedComplete
            else LisTaxableBaseStatus.LossOffsetLimitNotCertified)
      -- amounts:
           (if adjustments_certification = AdjustmentsCertifiedComplete
                and loss_offset_limit_certification = LossOffsetLimitCertified
            then Present content amounts_when_determined
            else Absent)
    }

scope LisDeferredPriceOperation:
  # Art. 11.4, párrafo segundo: la operación es a plazos si el período transcurrido entre el devengo
  # de la operación y el vencimiento del último o único plazo es superior al año. Se computa con
  # `Date.add_round_down` y comparación estricta (ADR 003 §2.1 y §2.2).
  definition deferred_price_period_exceeds_one_year equals
    last_or_only_instalment_due_date
      > (Date.add_round_down of operation_accrual_date, 1 year)

  # ADR 038 §3: los dos cierres que se restan son períodos consecutivos. Si se solapan, la diferencia
  # de acumulados no mide un período y el estado lo publica en vez de devolver una cifra.
  definition period_closes_are_ordered equals
    previous_period_end_date < period_end_date

  # ADR 038 §3: los vencimientos no son anteriores al devengo y no son decrecientes. La no
  # decrecencia se comprueba por adyacencia sobre las posiciones de la lista, porque sin posiciones
  # una lista ordenada y su permutación son indistinguibles.
  definition instalments_are_ordered_and_not_before_operation_accrual equals
    for all index among (List.sequence of 1, ((number of instalments) + 1)) we have
      match (List.nth_element of instalments, index) with pattern
      -- Absent: false
      -- Present content current_instalment:
           current_instalment.instalment_due_date >= operation_accrual_date
           and (match (List.nth_element of instalments, (index + 1)) with pattern
                -- Absent: true
                -- Present content following_instalment:
                     current_instalment.instalment_due_date
                       <= following_instalment.instalment_due_date)

  # Art. 11.4, párrafo segundo: el «último o único plazo» que el precepto compara con el devengo es
  # el máximo de la lista. Si la entrada declara como último plazo una fecha que no es el máximo, el
  # corte del año se estaría midiendo sobre un dato que no es el de la operación.
  definition last_instalment_matches_maximum_due_date equals
    (for all instalment among instalments we have
       instalment.instalment_due_date <= last_or_only_instalment_due_date)
    and (exists instalment among instalments such that
           instalment.instalment_due_date = last_or_only_instalment_due_date)

  # ADR 038 §3: el calendario reparte la contraprestación entera. Una lista a la que le falta o le
  # sobra un importe no es un reparto, y el tope del 100 por cien la taparía (§10.6).
  definition instalments_sum_matches_total_consideration equals
    (Money.sum of (map each instalment among instalments to instalment.instalment_amount))
      = total_consideration

  # ADR 038 §3: ni la contraprestación ni los vencimientos son negativos. La renta de la operación sí
  # puede serlo —es una pérdida y se imputa con su signo (§10.4)—, así que no entra en esta guarda.
  definition amounts_are_not_negative equals
    total_consideration >= $0
    and (for all instalment among instalments we have instalment.instalment_amount >= $0)

  # Art. 11.4, párrafo tercero, y §3: el endoso, descuento o cobro anticipado no puede ser anterior al
  # devengo de la operación, que es el hecho que genera la renta.
  definition early_realisation_not_before_operation_accrual equals
    match early_realisation_date with pattern
    -- Absent: true
    -- Present content early_date: early_date >= operation_accrual_date

  # ADR 038 §3 y §10.6: las seis condiciones del calendario, juntas. Con una sola que falle no hay
  # estado determinista y no hay cifra.
  definition deferred_price_inputs_are_coherent equals
    period_closes_are_ordered
    and instalments_are_ordered_and_not_before_operation_accrual
    and last_instalment_matches_maximum_due_date
    and instalments_sum_matches_total_consideration
    and amounts_are_not_negative
    and early_realisation_not_before_operation_accrual

  # Art. 11.4, párrafo primero, y §3: los cobros exigibles hasta el cierre, que es la magnitud que el
  # precepto manda considerar. El tope en la contraprestación total es la guarda aritmética del
  # §10.6 y solo puede actuar sobre una entrada que el estado ya declara incoherente.
  definition due_instalments_through_period_end equals
    Money.min of
      (Money.sum of (map each instalment among
          (list of instalment among instalments such that
             instalment.instalment_due_date <= period_end_date)
        to instalment.instalment_amount)),
      (Money.max of $0, total_consideration)

  definition due_instalments_through_previous_period_end equals
    Money.min of
      (Money.sum of (map each instalment among
          (list of instalment among instalments such that
             instalment.instalment_due_date <= previous_period_end_date)
        to instalment.instalment_amount)),
      (Money.max of $0, total_consideration)

  # Art. 11.4, párrafo primero, y §10.1: la proporción se compone en `decimal` sobre el único divisor
  # del ticket y se acota en el 100 por cien. Con contraprestación cero no hay cociente: la guarda
  # deja `0 %` y el estado publica que no es una operación a plazos (§10.5).
  definition payable_share_through_period_end equals
    if total_consideration > $0 then
      Decimal.min of 100%,
        ((decimal of due_instalments_through_period_end)
          / (decimal of total_consideration))
    else 0%

  definition payable_share_through_previous_period_end equals
    if total_consideration > $0 then
      Decimal.min of 100%,
        ((decimal of due_instalments_through_previous_period_end)
          / (decimal of total_consideration))
    else 0%

  # Art. 11.4, párrafos primero y tercero, y §10.2: la renta imputable acumulada es un solo producto
  # `money × decimal` sobre la renta de la operación —nunca sobre la contraprestación—, y con el
  # suceso del párrafo tercero que alcanza a todos los importes aplazados toda la renta pendiente se
  # entiende obtenida en el período del suceso (§6).
  definition rent_imputable_through_period_end equals
    match early_realisation_date with pattern
    -- Absent: operation_rent * payable_share_through_period_end
    -- Present content early_date:
         (if early_realisation_covers_all_deferred_amounts and early_date <= period_end_date
          then operation_rent
          else operation_rent * payable_share_through_period_end)

  definition rent_imputable_through_previous_period_end equals
    match early_realisation_date with pattern
    -- Absent: operation_rent * payable_share_through_previous_period_end
    -- Present content early_date:
         (if early_realisation_covers_all_deferred_amounts
              and early_date <= previous_period_end_date
          then operation_rent
          else operation_rent * payable_share_through_previous_period_end)

  # Art. 10.1 y §4: el importe del período es la diferencia de dos acumulados ya redondeados; una
  # resta no redondea y la serie telescopa al último acumulado sin céntimos sueltos (§10.3). El signo
  # se conserva (§10.4).
  definition period_rent_amount equals
    rent_imputable_through_period_end - rent_imputable_through_previous_period_end

  # Art. 11.4, párrafo cuarto, y §9: la renta que aún no se ha integrado es la diferencia entre la
  # renta de la operación y su acumulado. No es el importe del crédito pendiente: esa magnitud es del
  # deterioro, que no se modela aquí, y su equivalencia solo se da con valor contable cero.
  definition pending_rent_amount equals
    operation_rent - rent_imputable_through_period_end

  # Art. 10.3 y §4 bis: la renta a plazos ya está en el resultado contable, así que lo que entra en la
  # base es el delta `renta fiscal del período − renta contabilizada en el período`, con el signo que
  # resulte. Pasar la renta fiscal como ajuste duplicaría la renta.
  definition tax_adjustment_delta equals
    period_rent_amount - accounting_rent_in_period

  # ADR 038 §10.8 y §16.2: el estado se publica siempre y solo el determinista lleva importes. Se
  # resuelve en este orden: la calificación de la operación (corte del año y divisor), la coherencia
  # del calendario y las tres cuestiones interpretativas que el núcleo no decide —componente
  # financiero (O-1), opción por el devengo (O-3) y anticipo parcial (O-4)—.
  definition outcome_status equals
    if not (deferred_price_period_exceeds_one_year and total_consideration > $0) then
      NotADeferredPriceOperation
    else if not deferred_price_inputs_are_coherent then
      DeferredPriceInputsIncoherent
    else if deferred_price_has_financial_component then
      FinancialComponentNotSeparable
    else if entity_applies_accrual_criterion then
      AccrualElectionNotAccredited
    else if not early_realisation_covers_all_deferred_amounts
      and not (early_realisation_date = Absent) then
      PartialEarlyRealisationNotDeterminable
    else DeterministicRentComputed

  # ADR 038 §10.8, §16.2 y §5: resultado discriminado. El criterio que el núcleo puede afirmar es el
  # de los cobros exigibles; la opción por el devengo no se publica como criterio porque no está
  # acreditada, y por eso el único caso en que el criterio es el devengo es el de la operación que no
  # es a plazos.
  definition outcome equals
    LisDeferredRentOutcome {
      -- outcome_status: outcome_status
      -- imputation_criterion:
           (if outcome_status = NotADeferredPriceOperation
            then AccrualNotADeferredOperation
            else DueInstalmentsOfDeferredPrice)
      -- amounts:
           (if outcome_status = DeterministicRentComputed
            then Present content (LisDeferredRentAmounts {
              -- period_rent: period_rent_amount
              -- pending_rent_not_integrated: pending_rent_amount
              -- tax_adjustment_amount: tax_adjustment_delta })
            else Absent)
    }

scope LisAccountingImputation:
  # ADR 038 §18.1: el conjunto afectado no lo declara el llamador. Se deriva de los dos cierres que
  # acompañan a las fechas —los elementos no se repiten: si los cierres son iguales hay un solo
  # período afectado y, si no, dos—, de modo que no puede declararse un período de más ni de menos.
  definition affected_period_ends equals
    if accrual_period_end_date = accounting_record_period_end_date then
      [accrual_period_end_date]
    else [accrual_period_end_date; accounting_record_period_end_date]

  # ADR 038 §10.8, §17.9 y §18.1 (revisión r7): los dos cierres que el scope maneja son períodos
  # consecutivos. Si se solapan, la fecha del registro contable no determina un período y no hay
  # calificación que publicar. Además, cada fecha tiene que pertenecer de verdad al período que declara,
  # y del período que se calcula solo se conocen su cierre y el anterior: la comprobación es de posición
  # y tiene las tres ramas posibles. Si la fecha cae en `(previous_period_end_date, period_end_date]`,
  # su cierre es `period_end_date` y solo entonces. Si cae después de `period_end_date`, su cierre es
  # posterior a `period_end_date` y solo entonces: es el período en el que el gasto se registra más
  # tarde, el supuesto que el párrafo segundo nombra, y sin esta rama se quedaba sin cierre posible. Y
  # si no cae ni en el período que se calcula ni después de él, su cierre no es posterior a
  # `previous_period_end_date` ni anterior a la propia fecha, porque un período impositivo no puede
  # cerrar entre el cierre anterior y el que se calcula. Se rechazan así el cierre anterior a su propia
  # fecha, el cierre que se cuela en el hueco, el cierre posterior a `period_end_date` de una fecha que
  # no lo es, y el cierre que no es posterior a `period_end_date` cuando la fecha sí lo es. No se
  # presupone que el período impositivo sea el año natural: solo se comparan cierres y fechas entre sí.
  definition dates_are_coherent equals
    previous_period_end_date < period_end_date
    # La fecha no puede ser posterior al cierre del período que declara.
    and accrual_date <= accrual_period_end_date
    and accounting_record_date <= accounting_record_period_end_date
    # Rama primera: cierre del período que se calcula si y solo si la fecha cae en él.
    and (if accrual_period_end_date = period_end_date then
           (previous_period_end_date < accrual_date
            and accrual_date <= period_end_date)
         else not (previous_period_end_date < accrual_date
                   and accrual_date <= period_end_date))
    and (if accounting_record_period_end_date = period_end_date then
           (previous_period_end_date < accounting_record_date
            and accounting_record_date <= period_end_date)
         else not (previous_period_end_date < accounting_record_date
                   and accounting_record_date <= period_end_date))
    # Rama segunda: cierre posterior al período que se calcula si y solo si la fecha es posterior a él.
    and (if accrual_period_end_date > period_end_date then
           accrual_date > period_end_date
         else not (accrual_date > period_end_date))
    and (if accounting_record_period_end_date > period_end_date then
           accounting_record_date > period_end_date
         else not (accounting_record_date > period_end_date))
    # Rama tercera: ningún período impositivo cierra entre el cierre anterior y el que se calcula.
    and not (previous_period_end_date < accrual_period_end_date
             and accrual_period_end_date < period_end_date)
    and not (previous_period_end_date < accounting_record_period_end_date
             and accounting_record_period_end_date < period_end_date)

  # Art. 11.3.1.º, párrafo primero, y §8.a: el requisito de registro contable lo impone el precepto a
  # los gastos, y lo cumplen la cuenta de pérdidas y ganancias y la cuenta de reservas dotada al
  # amparo de una norma legal o reglamentaria. Un ingreso no registrado se imputa por su devengo.
  definition accounting_record_is_effective equals
    accounting_record = ProfitAndLossAccount
    or (accounting_record = ReserveAccount
        and (reserve_account_backed_by_legal_or_regulatory_norm or not item_is_expense))

  # Art. 11.3.1.º, párrafo primero, y §8.a: un gasto no registrado, o registrado en reservas sin norma
  # que lo ampare, no es deducible, salvo la excepción de los elementos patrimoniales que puedan
  # amortizarse libremente o de forma acelerada.
  definition expense_recording_requirement_not_met equals
    item_is_expense
    and not freely_or_accelerated_depreciable_asset
    and not accounting_record_is_effective

  # §8.b, §18.3 y ADR 038 §18.1: las dos direcciones del párrafo segundo, que son asimétricas. El
  # párrafo segundo del art. 11.3.1.º (`sources/lis_27_2014/2026/BOE-A-2014-12328.md:410`) dice
  # «gastos imputados contablemente en dichas cuentas en un período impositivo posterior a aquel en el
  # que proceda su imputación temporal o de ingresos imputados en las mismas en un período impositivo
  # anterior», y ADR 038 §17.9.3 lo recoge igual. La magnitud que compara el precepto es el PERÍODO
  # IMPOSITIVO y no la fecha, así que la comparación se hace entre los dos cierres declarados: con los
  # dos cierres iguales el ítem está en el mismo período, no hay excepción del párrafo segundo que
  # acreditar, no se pide prueba de cuotas y decide la regla general del apartado 1 (§18.3).
  definition accounting_record_period_later_than_accrual_period equals
    accounting_record_period_end_date > accrual_period_end_date

  definition accounting_record_period_earlier_than_accrual_period equals
    accounting_record_period_end_date < accrual_period_end_date

  # ADR 038 §17.9 y §18.2: los períodos de la evidencia comparecen una sola vez. Un período repetido no
  # es una comparación más.
  definition evidence_periods_are_distinct equals
    for all index among
        (List.sequence of 1, ((number of no_lower_taxation_evidence) + 1)) we have
      match (List.nth_element of no_lower_taxation_evidence, index) with pattern
      -- Absent: false
      -- Present content comparison:
           number of (list of other among no_lower_taxation_evidence such that
             other.evidence_period_end = comparison.evidence_period_end) = 1

  # ADR 038 §17.9 y §18.2: una comparación por cada período afectado, sin ausencias. El período del
  # devengo y el del registro contable no se suplen con otro.
  definition evidence_covers_every_affected_period equals
    for all affected_period_end among affected_period_ends we have
      number of (list of comparison among no_lower_taxation_evidence such that
        comparison.evidence_period_end = affected_period_end) = 1

  # ADR 038 §18.2: ninguna comparación puede ser de un período que no esté entre los afectados. La
  # cuota de un ejercicio ajeno a los dos no es una prueba de más: es evidencia que no se puede usar
  # para decidir el período del ítem (A-3 de la revisión #66).
  definition evidence_has_no_unaffected_period equals
    for all index among
        (List.sequence of 1, ((number of no_lower_taxation_evidence) + 1)) we have
      match (List.nth_element of no_lower_taxation_evidence, index) with pattern
      -- Absent: false
      -- Present content comparison:
           number of (list of affected_period_end among affected_period_ends such that
             affected_period_end = comparison.evidence_period_end) = 1

  # ADR 038 §17.9, §18.2 y §18.3: la excepción es material solo en el par asimétrico del párrafo
  # segundo —gasto contabilizado en un período posterior al del devengo o ingreso contabilizado en uno
  # anterior— y con registro contable efectivo. Fuera de ese par no hay excepción que acreditar y la
  # falta de evidencia no impide determinar el período. Con los dos cierres iguales la excepción no es
  # material: no se pide prueba y decide la regla general del apartado 1 (A-1 y A-2 de la revisión #66).
  definition exception_is_material equals
    accounting_record_is_effective
    and ((item_is_expense and accounting_record_period_later_than_accrual_period)
         or ((not item_is_expense) and accounting_record_period_earlier_than_accrual_period))

  # ADR 038 §18.2: la prueba está completa cuando la evidencia es exactamente el conjunto afectado: sin
  # duplicados, sin ausencias y sin períodos ajenos. No se exige un número mínimo de comparaciones
  # porque el conjunto afectado ya tiene uno o dos elementos, y con uno solo la excepción no es material
  # (§18.3).
  definition no_lower_taxation_proof_is_complete equals
    evidence_periods_are_distinct
    and evidence_covers_every_affected_period
    and evidence_has_no_unaffected_period

  # Art. 11.3.1.º, párrafo segundo, in fine, y §8.c con §18.2: el estado se deriva de las cuotas
  # comparadas, no de las fechas, y solo se miran las comparaciones de los períodos afectados. Alguna
  # cuota inferior siguiendo el registro contable es la prueba negativa, que rechaza la excepción; sin
  # evidencia exacta el estado propio es `ProofNotAvailable`, que no acredita nada y no se confunde con
  # ella.
  definition no_lower_taxation_proof_from_evidence equals
    if not no_lower_taxation_proof_is_complete then ProofNotAvailable
    else if (exists comparison among no_lower_taxation_evidence such that
               (comparison.evidence_period_end = accrual_period_end_date
                or comparison.evidence_period_end = accounting_record_period_end_date)
               and comparison.quota_under_accounting_record
                     < comparison.quota_under_preceding_apartados)
    then ProvenLowerTaxation
    else ProvenNoLowerTaxation

  # §8.b y §8.c: la excepción solo opera si el registro contable retrasa el gasto o adelanta el
  # ingreso y la prueba de no tributación inferior la acompaña.
  definition exception_applies_to_accounting_record_period equals
    exception_is_material
    and no_lower_taxation_proof_from_evidence = ProvenNoLowerTaxation

  # §8.d: el período del registro contable es el que se calcula cuando su fecha cae dentro de los dos
  # cierres del período.
  definition imputation_period_is_accounting_record_period equals
    accounting_record_date > previous_period_end_date
    and accounting_record_date <= period_end_date

  # Art. 11.3.1.º, párrafos primero y segundo, y §8: la calificación del ítem en el período que se
  # calcula. El gasto no registrado no es deducible; la excepción del párrafo segundo manda cuando
  # opera; y en el resto decide el devengo de los apartados anteriores.
  definition imputation_outcome_when_determined equals
    if expense_recording_requirement_not_met then ExpenseNotDeductible
    else if exception_applies_to_accounting_record_period then
      (if imputation_period_is_accounting_record_period
       then ImputedInPeriodByAccountingRecord
       else ImputedInAnotherPeriod)
    else if accrual_date > previous_period_end_date and accrual_date <= period_end_date then
      ImputedInPeriodByAccrual
    else ImputedInAnotherPeriod

  # §8.c y §17.9: el motivo de la aplicación o del rechazo, sin confundir la prueba negativa con la
  # ausencia de prueba.
  definition exception_status_when_determined equals
    if not exception_is_material then AccountingRecordExceptionNotApplicable
    else if no_lower_taxation_proof_from_evidence = ProvenNoLowerTaxation then
      AccountingRecordExceptionApplied
    else if no_lower_taxation_proof_from_evidence = ProvenLowerTaxation then
      AccountingRecordExceptionRejectedLowerTaxation
    else AccountingRecordExceptionRejectedProofNotAvailable

  # Art. 11.3.1.º y ADR 038 §10.8, §16.2, §17.9 y §18: el estado y el bloque van juntos. Con las fechas
  # incoherentes, o con la excepción material y la evidencia que no es exactamente el conjunto
  # afectado, `determination` es `Absent`: no hay importe, ni calificación, ni un cero que consumir. Los
  # importes del período son el del ítem cuando se integra en este período —por devengo o por registro
  # contable— y cero cuando se integra en otro, sin presumir la regla general ni inventar una cifra.
  definition outcome equals
    LisAccountingImputationOutcome {
      # La incoherencia de fechas se declara antes que la falta de evidencia: sin período no hay nada
      # que comparar.
      -- outcome_status:
           (if not dates_are_coherent then ImputationDatesIncoherent
            else if exception_is_material and not no_lower_taxation_proof_is_complete
            then ImputationEvidenceIncomplete
            else ImputationDetermined)
      -- lower_taxation_proof: no_lower_taxation_proof_from_evidence
      -- determination:
           (if dates_are_coherent
                and not (exception_is_material and not no_lower_taxation_proof_is_complete)
            then Present content (LisAccountingImputationDetermination {
              -- deductible_expense:
                   (if item_is_expense
                        and (imputation_outcome_when_determined = ImputedInPeriodByAccrual
                             or imputation_outcome_when_determined
                                  = ImputedInPeriodByAccountingRecord)
                    then item_amount
                    else $0)
              -- integrable_income:
                   (if not item_is_expense
                        and (imputation_outcome_when_determined = ImputedInPeriodByAccrual
                             or imputation_outcome_when_determined
                                  = ImputedInPeriodByAccountingRecord)
                    then item_amount
                    else $0)
              -- imputation_outcome: imputation_outcome_when_determined
              -- exception_status: exception_status_when_determined })
            else Absent)
    }
```
