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

El componente financiero, la opción por el devengo, el deterioro del párrafo cuarto y el anticipo parcial
siguen fuera: el contrato devuelve estado no determinista y `amounts` `Absent`, y su modelado queda en el
ticket bloqueado `W4-IS-10`. La huella de esta revisión es
`81f6cd09e788203e7ce8c1c001fe8010c97f39f3689a6a2d1086a5f8af4d7c89`. Una entrega calculada contra una huella anterior no sirve: hay que rehacerla sobre este texto.

No se lanza Coder ni Oracle de este contrato hasta la revisión personal del diff por ChatGPT
(ADR 038 §16.6 y §17.6). W4-IS-11 no se lanza hasta que sus tres dudas (D-11 a D-13) tengan fuente fijada
o firma de revisor jurídico.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin cambios**
(huella `81f6cd09e788203e7ce8c1c001fe8010c97f39f3689a6a2d1086a5f8af4d7c89`) al implementar el bloque `catala`.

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
  # es el cierre del período comparado: cada período afectado comparece una sola vez y ninguno
  # puede faltar. Un período repetido no es una comparación más, y una lista a la que le falta el
  # período del devengo o el del registro contable no acredita nada (ADR 038 §17.9).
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
  # (ADR 038 §8). La prueba de no tributación inferior se deriva de cuotas comparadas, no de fechas.
  # `affected_period_ends` declara los períodos que la excepción alcanza —el del devengo y el del
  # registro contable, al menos dos y sin repetir— y `no_lower_taxation_evidence` tiene que traer
  # una comparación por cada uno, sin duplicados ni ausencias. Si la excepción es material —gasto
  # contabilizado en un período posterior al del devengo o ingreso contabilizado en uno anterior— y
  # la evidencia no cubre todos los períodos afectados, el estado es `ImputationEvidenceIncomplete`
  # y `determination` es `Absent`: falta la prueba, y no se presume la regla general ni se publica
  # una cifra (ADR 038 §17.9). `ProvenLowerTaxation` es la prueba negativa —se acreditó que seguir
  # el registro contable tributa menos y la excepción no se aplica— y no se confunde con
  # `ProofNotAvailable`, que es la ausencia de prueba (ADR 038 §8.c).
  # La reversión del art. 11.5 y 11.6 no entra en este contrato: la posee y la publica
  # LisNonDeductibleExpenseReversal (W4-IS-11), y aquí no se recibe su importe para que la misma
  # reversión no pueda contarse dos veces (ADR 039 §5 y ADR 038 §17.3).
  input item_is_expense content boolean
  input item_amount content money
  input accounting_record content LisAccountingRecord
  input reserve_account_backed_by_legal_or_regulatory_norm content boolean
  input freely_or_accelerated_depreciable_asset content boolean
  input accrual_date content date
  input accounting_record_date content date
  input period_end_date content date
  input previous_period_end_date content date
  input affected_period_ends content list of date
  input no_lower_taxation_evidence content list of LisLowerTaxationComparison
  internal dates_are_coherent content boolean
  internal accounting_record_is_effective content boolean
  internal expense_recording_requirement_not_met content boolean
  internal accounting_record_later_than_accrual content boolean
  internal accounting_record_earlier_than_accrual content boolean
  internal affected_periods_are_distinct content boolean
  internal evidence_periods_are_distinct content boolean
  internal evidence_covers_every_affected_period content boolean
  internal exception_is_material content boolean
  internal no_lower_taxation_proof_is_complete content boolean
  internal no_lower_taxation_proof_from_evidence content LisLowerTaxationProof
  internal exception_applies_to_accounting_record_period content boolean
  internal imputation_period_is_accounting_record_period content boolean
  internal imputation_outcome_when_determined content LisImputationOutcome
  internal exception_status_when_determined content LisAccountingRecordExceptionStatus
  output outcome content LisAccountingImputationOutcome
```
