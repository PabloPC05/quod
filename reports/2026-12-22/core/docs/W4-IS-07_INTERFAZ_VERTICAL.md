# W4-IS-07 — interfaz consumible por el agente vertical

Contrato de consumo de `Lis_taxable_base` (módulo
[`src/lis/2026/lis_taxable_base.catala_en.md`](../src/lis/2026/lis_taxable_base.catala_en.md)) para
quien monte el caso vertical de sociedad + socio. Describe **qué puede leer** un consumidor, con qué
tipos, qué significa cada estado y qué no puede hacer con la salida. No añade semántica fiscal: la
fuente es el texto fijado de la LIS de 2026 y la spec congelada del ticket
(`docs/wave4_backlog/sociedades.json`, `W4-IS-07`, huella de la `catala-metadata`
`81f6cd09e788203e7ce8c1c001fe8010c97f39f3689a6a2d1086a5f8af4d7c89`).

Estado real del módulo: **implementado y cruzado, `pendiente` de auditoría**. No está auditado ni
validado, y nada de lo que devuelve se puede presentar como declaración AEAT. Ver
[`docs/reports/W4-IS-07_cruce_ciego_20261215.md`](reports/W4-IS-07_cruce_ciego_20261215.md) para la
evidencia ejecutada y lo que queda abierto.

## 1. Qué publica el módulo

Tres `scope`, cada uno con un resultado discriminado. La regla que gobierna toda la interfaz:

> **El importe solo existe cuando el estado lo dice.** Donde el bloque de importes es `Absent` no hay
> cifra: no es `$0.00` y el consumidor no puede sustituirlo por cero, ni por el resultado de su propio
> cálculo, ni por el del período anterior. Un cero del módulo es una cifra con estado determinista; una
> ausencia es una pregunta sin responder.

| Scope | Qué responde | Resultado |
| :--- | :--- | :--- |
| `LisTaxableBase` | Base imponible del art. 10.1 y 10.3 (renta del período menos compensación de BIN) | `LisTaxableBaseOutcome` |
| `LisDeferredPriceOperation` | Renta imputable del período en una operación a plazos del art. 11.4 | `LisDeferredRentOutcome` |
| `LisAccountingImputation` | En qué período se integra un ingreso o gasto según el art. 11.3.1.º y si es deducible | `LisAccountingImputationOutcome` |

## 2. `LisTaxableBase`

Entradas:

| Campo | Tipo | Quién lo aporta |
| :--- | :--- | :--- |
| `accounting_result` | `money` | El resultado contable del ejercicio (art. 10.3). El Código de Comercio no está fijado en `sources/`: es dato del llamador |
| `tax_adjustments` | `list of LisTaxAdjustment` (`adjustment_amount: money`) | El agregado de correcciones, cada una publicada por su dueño: W4-IS-01 (arts. 12 y 13), W4-IS-03 (art. 15), W4-IS-04 (arts. 16 a 18) y el delta de imputación de este mismo módulo (§3) |
| `adjustments_certification` | `AdjustmentsCertifiedComplete` \| `AdjustmentsCertifiedIncomplete` | Declaración de que al agregado no le falta ninguna corrección aplicable, **incluida** una reversión de los arts. 11.5 o 11.6 si al período le corresponde |
| `prior_period_loss_offset` | `money` | El importe que publica W4-IS-05 (`LisLossOffset`) con el límite del art. 26.1 ya aplicado. Este scope **no** recalcula el límite |
| `loss_offset_limit_certification` | `LossOffsetLimitCertified` \| `LossOffsetLimitNotCertified` | Acreditación de que ese importe es el del art. 26.1 para este período |

Salida `LisTaxableBaseOutcome`:

| `base_status` | `amounts` | Qué puede hacer el consumidor |
| :--- | :--- | :--- |
| `BaseDeterminedFromCertifiedInputs` | `Present { income_before_loss_offset, taxable_base }` | Es la única rama con cifra. Las dos magnitudes pueden ser negativas y el signo se conserva |
| `AdjustmentsNotCertifiedComplete` | `Absent` | Falta alguna corrección. Completar el agregado y volver a llamar |
| `LossOffsetLimitNotCertified` | `Absent` | Falta la acreditación del límite del art. 26.1. Pedirla a W4-IS-05 |

Prioridad cuando fallan las dos certificaciones: se publica `AdjustmentsNotCertifiedComplete`, porque
es la que el llamador puede resolver con su propia lista.

## 3. `LisDeferredPriceOperation`

Entradas: `total_consideration`, `operation_rent` (**distinta** de la contraprestación: es la renta de
la operación), `accounting_rent_in_period`, `instalments` (`list of LisDeferredInstalment` con
`instalment_amount` y `instalment_due_date`), `operation_accrual_date`,
`last_or_only_instalment_due_date`, `period_end_date`, `previous_period_end_date`,
`deferred_price_has_financial_component`, `entity_applies_accrual_criterion`,
`early_realisation_date` (`optional of date`) y `early_realisation_covers_all_deferred_amounts`.

Salida `LisDeferredRentOutcome`:

| `outcome_status` | `amounts` | Significado |
| :--- | :--- | :--- |
| `DeterministicRentComputed` | `Present { period_rent, pending_rent_not_integrated, tax_adjustment_amount }` | Única rama con cifra |
| `NotADeferredPriceOperation` | `Absent` | El último plazo no supera el año desde el devengo, o la contraprestación es `$0.00`. Se imputa por devengo; la renta es la del criterio general, no la de este scope |
| `DeferredPriceInputsIncoherent` | `Absent` | El calendario no describe un reparto: cierres no consecutivos, vencimientos decrecientes o anteriores al devengo, último plazo que no es el máximo, suma distinta de la contraprestación o importes negativos |
| `FinancialComponentNotSeparable` | `Absent` | O-1, `deferred_price_has_financial_component = true`. No se reparte el componente financiero |
| `AccrualElectionNotAccredited` | `Absent` | O-3, la entidad dice aplicar el devengo y la forma e irrevocabilidad de la opción no están acreditadas |
| `PartialEarlyRealisationNotDeterminable` | `Absent` | O-4, endoso, descuento o cobro anticipado que no alcanza a todos los importes aplazados |

Cómo se consume:

- **`tax_adjustment_amount` es un delta, no la renta.** `period_rent − accounting_rent_in_period`. Es
  lo que va como `LisTaxAdjustment` en `LisTaxableBase.tax_adjustments`: la renta de la operación ya
  está dentro del resultado contable y volver a pasarla la duplicaría. Usar la renta fiscal en lugar
  del delta es el error que el contrato prohíbe.
- **La serie conserva la renta.** La suma de `period_rent` de todos los períodos es la renta de la
  operación, y la suma de `tax_adjustment_amount` es cero cuando el total contabilizado coincide con
  la renta. Es la comprobación de conservación que el consumidor debe mantener.
- **`pending_rent_not_integrated` es renta, no crédito.** No es el importe del crédito pendiente y no
  se puede usar como base de un deterioro: eso es W4-IS-10.
- **`imputation_criterion`** solo puede ser `DueInstalmentsOfDeferredPrice`, o
  `AccrualNotADeferredOperation` cuando el estado es `NotADeferredPriceOperation`. La opción por el
  devengo no se publica como criterio porque no está acreditada.
- **Un anticipo total** (art. 11.4 ¶3) con `early_realisation_covers_all_deferred_amounts = true`
  imputa toda la renta pendiente en el período del suceso; los períodos siguientes publican
  `period_rent = $0.00` con estado determinista.

## 4. `LisAccountingImputation`

Entradas: `item_is_expense`, `item_amount`, `accounting_record` (`ProfitAndLossAccount` |
`ReserveAccount` | `NotRecordedInAccounts`),
`reserve_account_backed_by_legal_or_regulatory_norm`,
`freely_or_accelerated_depreciable_asset`, `accrual_date`, `accrual_period_end_date`,
`accounting_record_date`, `accounting_record_period_end_date`, `period_end_date`,
`previous_period_end_date` y `no_lower_taxation_evidence` (`list of LisLowerTaxationComparison` con
`evidence_period_end`, `quota_under_preceding_apartados` y `quota_under_accounting_record`).

Los dos `…_period_end_date` son el cierre del período impositivo al que pertenece cada fecha,
**acreditado por el llamador**: el contrato comprueba que la fecha cae de verdad en él (cierre igual
a `period_end_date` si y solo si la fecha está en el período que se calcula; cierre posterior a
`period_end_date` si y solo si la fecha es posterior; en el resto, cierre no posterior a
`previous_period_end_date` ni anterior a la fecha) y no presupone que el período sea el año natural.
El conjunto afectado **no se declara**: se deriva de los dos cierres (uno si son iguales, dos si no).

Salida `LisAccountingImputationOutcome`:

| `outcome_status` | `determination` | Qué puede hacer el consumidor |
| :--- | :--- | :--- |
| `ImputationDetermined` | `Present { deductible_expense, integrable_income, imputation_outcome, exception_status }` | Única rama con cifra y calificación |
| `ImputationDatesIncoherent` | `Absent` | El cierre anterior no es anterior al del período, o una fecha no pertenece al período que declara. No hay período que calificar |
| `ImputationEvidenceIncomplete` | `Absent` | La excepción del ¶2 es material y la evidencia de cuotas no es exactamente el conjunto afectado: falta un período, sobra uno o viene repetido (§17.9 y §18.2) |

`lower_taxation_proof` se publica siempre y distingue tres cosas que no son lo mismo:
`ProvenNoLowerTaxation` (la excepción opera), `ProvenLowerTaxation` (prueba negativa: seguir el
registro contable tributa menos y la excepción se rechaza) y `ProofNotAvailable` (no hay prueba; no
acredita nada y no se confunde con la negativa).

Cómo se consume:

- **La evidencia es exactamente el conjunto afectado.** Una comparación por período afectado, sin
  duplicados, sin ausencias y **sin ningún período que no sea de los dos**: la cuota de un ejercicio
  ajeno a las dos fechas no puede mover la deducción de período (A-3 de la revisión #66). Con la
  lista incompleta, repetida o con una fila de más, el estado es `ImputationEvidenceIncomplete` y no
  hay cifra.
- **Si el devengo y el registro contable caen en el mismo período impositivo**, la excepción del ¶2
  no aplica y no hay prueba que aportar: la evidencia puede ir vacía, la calificación es la de la
  regla general del apartado 1 y el motivo, `AccountingRecordExceptionNotApplicable`. Es el caso
  ordinario de un gasto devengado y contabilizado en el mismo ejercicio y el que la r6 arregló (A-1 y
  A-2 de la revisión #66): con las dos fechas fuera del período calculado el consumidor ya no recibe
  `Absent`, sino `ImputedInAnotherPeriod` con `$0.00`.
- **Un gasto devengado en un período antiguo y registrado en el período que se calcula** se deduce en
  este último, con `ImputedInPeriodByAccountingRecord`, y exige la prueba de los dos períodos. En el
  período del devengo el mismo ítem publica `$0.00` con `ImputedInAnotherPeriod`: la serie suma el
  importe una sola vez.
- **La deducibilidad del gasto y la integración del ingreso son excluyentes.** Exactamente uno de
  `deductible_expense` e `integrable_income` es distinto de `$0.00`, salvo que el ítem se impute en
  otro período, en cuyo caso los dos son `$0.00` y lo dice `imputation_outcome`.
- **`ExpenseNotDeductible`** no es "no deducible en este período": es que el gasto no cumple el
  requisito de registro contable del ¶1 y no lo salva la excepción del elemento amortizable libre o
  acelerado. La reversión de ese gasto no deducible es de W4-IS-11, no de este scope.
- **Un gasto o ingreso se cuenta una sola vez en la serie.** La suma de `deductible_expense` y de
  `integrable_income` por períodos es el importe del ítem, no un múltiplo.

## 5. Cómo se compone con el resto de la sociedad

Orden de llamada que respeta la propiedad de cada magnitud:

1. **Renta del período y delta.** Para cada operación a plazos del ejercicio, llamar a
   `LisDeferredPriceOperation` y recoger `tax_adjustment_amount` como una corrección.
2. **Correcciones.** Sumar las de W4-IS-01, W4-IS-03, W4-IS-04 y los deltas del paso 1. Solo entonces
   se puede declarar `AdjustmentsCertifiedComplete`.
3. **Compensación.** Pedir a W4-IS-05 el importe compensado con el límite del art. 26.1 aplicado, y
   pasar `LossOffsetLimitCertified`.
4. **Base.** `LisTaxableBase` con las dos certificaciones.
5. **Tipo y cuota.** `LisTaxRate` (W4-IS-06) sobre la base. Ojo: la DT 44.ª es transitoria y cambia en
   2027 y 2028; no se extrapola.
6. **Calificación de partidas.** `LisAccountingImputation` por cada ingreso o gasto dudoso, para saber
   si entra en este período o en otro.

Ejemplo sintético y genérico, con las cifras calculadas desde el texto (no es un caso real ni un
golden AEAT): sociedad que vende un elemento en 2026 con contraprestación `$1,500.00` pagadera en dos
plazos de `$750.00` (2026-09-30 y 2027-09-30), devengo 2025-12-31 y renta de la operación
`$300.00`. En el período que cierra en 2026-12-31 lo exigible es la mitad, así que
`period_rent = $150.00`, `pending_rent_not_integrated = $150.00` y, si el resultado contable ya
recoge los `$300.00` completos, `tax_adjustment_amount = -$150.00`. En el período siguiente el delta
es `+$150.00` y la serie suma cero. Con `accounting_result = $400.00` y solo ese ajuste,
`taxable_base = $250.00`; si el agregado no está certificado completo, `amounts` es `Absent` y no hay
base que consumir.

## 6. Lo que el consumidor no puede hacer

- Convertir un `Absent` en `$0.00`, ni completar la cifra con su propio cálculo.
- Recalcular el límite del art. 26.1 o las correcciones de los otros tickets: son de sus dueños.
- Pasar la renta fiscal de la operación a plazos como corrección en lugar del delta (§3).
- Leer `pending_rent_not_integrated` como importe de crédito o como base de deterioro.
- Presentar la salida como declaración ante la AEAT: el módulo no está auditado ni validado, y una
  base con `BaseDeterminedFromCertifiedInputs` solo dice que las entradas estaban certificadas.
