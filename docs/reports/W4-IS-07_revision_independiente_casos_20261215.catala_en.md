> Using Lis_taxable_base

# Revisión independiente W4-IS-07 — casos calculados a mano desde el BOE

Fichero temporal de la revisión del Integrador. Las cifras se calculan desde
`sources/lis_27_2014/2026/BOE-A-2014-12328.md` (arts. 10.1, 10.3, 11.3.1.º y 11.4) sin leer los
ficheros de test de ninguno de los dos roles. Se borra antes de la PR.

## Base imponible (art. 10.1 y 10.3)

### R1 — base negativa que conserva el signo (art. 10.1)

Resultado contable $1,000.00 sin correcciones y compensación de $1,500.00 ya acotada por su dueño:
la renta del período es $1,000.00 y la base imponible −$500.00. El art. 10.1 minora, no acota en
cero; el límite es el del art. 26.1 y lo aplica W4-IS-05.

```catala
#[test]
declaration scope Test_Review_IS07_R1_Base_Negativa:
  output result scope Lis_taxable_base.LisTaxableBase

scope Test_Review_IS07_R1_Base_Negativa:
  definition result.accounting_result equals $1,000.00
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $1,500.00
  definition result.loss_offset_limit_certification equals LossOffsetLimitCertified
  assertion result.outcome.amounts = Present content Lis_taxable_base.LisTaxableBaseAmounts {
    -- income_before_loss_offset: $1,000.00
    -- taxable_base: -$500.00 }
```

### R2 — frontera `$0`: base exactamente cero

Resultado contable $0.00 sin correcciones y sin compensación: base $0.00, que es una cifra y no una
ausencia. Un céntimo de resultado da una base de un céntimo.

```catala
#[test]
declaration scope Test_Review_IS07_R2_Base_Cero:
  output result scope Lis_taxable_base.LisTaxableBase

scope Test_Review_IS07_R2_Base_Cero:
  definition result.accounting_result equals $0.00
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals LossOffsetLimitCertified
  assertion result.outcome.base_status = Lis_taxable_base.LisTaxableBaseStatus.BaseDeterminedFromCertifiedInputs
  assertion result.outcome.amounts = Present content Lis_taxable_base.LisTaxableBaseAmounts {
    -- income_before_loss_offset: $0.00
    -- taxable_base: $0.00 }
```

```catala
#[test]
declaration scope Test_Review_IS07_R2b_Base_Un_Centimo:
  output result scope Lis_taxable_base.LisTaxableBase

scope Test_Review_IS07_R2b_Base_Un_Centimo:
  definition result.accounting_result equals $0.01
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals LossOffsetLimitCertified
  assertion result.outcome.amounts = Present content Lis_taxable_base.LisTaxableBaseAmounts {
    -- income_before_loss_offset: $0.01
    -- taxable_base: $0.01 }
```

## Renta de la operación a plazos (art. 11.4)

### R3 — calendario vacío y divisor cero

Contraprestación $0.00 y sin vencimientos: no hay cociente (el divisor es cero) y no hay operación a
plazos. El estado no publica importe y no hay ningún `$0.00` que pueda pasar por renta.

```catala
#[test]
declaration scope Test_Review_IS07_R3_Calendario_Vacio:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Review_IS07_R3_Calendario_Vacio:
  definition result.total_consideration equals $0.00
  definition result.operation_rent equals $0.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals []
  definition result.operation_accrual_date equals |2025-12-31|
  definition result.last_or_only_instalment_due_date equals |2025-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.outcome_status = Lis_taxable_base.LisDeferredRentStatus.NotADeferredPriceOperation
  assertion result.outcome.amounts = Absent
```

### R4 — corte del año: el aniversario exacto no es operación a plazos

Devengo |2025-03-15| y último plazo |2026-03-15|: el período transcurrido es exactamente un año y el
art. 11.4 ¶2 exige «superior al año», así que no hay operación a plazos. Un día más sí lo es.

```catala
#[test]
declaration scope Test_Review_IS07_R4_Aniversario_Exacto:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Review_IS07_R4_Aniversario_Exacto:
  definition result.total_consideration equals $1,000.00
  definition result.operation_rent equals $100.00
  definition result.accounting_rent_in_period equals $100.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $1,000.00
      -- instalment_due_date: |2026-03-15|
    }]
  definition result.operation_accrual_date equals |2025-03-15|
  definition result.last_or_only_instalment_due_date equals |2026-03-15|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.outcome_status = Lis_taxable_base.LisDeferredRentStatus.NotADeferredPriceOperation
  assertion result.outcome.amounts = Absent
```

```catala
#[test]
declaration scope Test_Review_IS07_R4b_Aniversario_Mas_Un_Dia:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Review_IS07_R4b_Aniversario_Mas_Un_Dia:
  definition result.total_consideration equals $1,000.00
  definition result.operation_rent equals $100.00
  definition result.accounting_rent_in_period equals $100.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $1,000.00
      -- instalment_due_date: |2026-03-16|
    }]
  definition result.operation_accrual_date equals |2025-03-15|
  definition result.last_or_only_instalment_due_date equals |2026-03-16|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  # Contraprestación $1,000.00, renta $100.00, exigible todo en el período: proporción 100 %, renta
  # del período $100.00 y nada pendiente. Renta ≠ contraprestación: 100 × 1,0, no 1,000.
  assertion result.outcome.outcome_status = Lis_taxable_base.LisDeferredRentStatus.DeterministicRentComputed
  assertion result.outcome.amounts = Present content Lis_taxable_base.LisDeferredRentAmounts {
    -- period_rent: $100.00
    -- pending_rent_not_integrated: $0.00
    -- tax_adjustment_amount: $0.00 }
```

### R5 — proporción de la mitad en el primer período

Contraprestación $1,500.00 y renta $300.00 (coste distinto del precio). Dos plazos de $750.00:
|2026-09-30| y |2027-09-30|. Devengo |2025-12-31|; el último plazo supera |2026-12-31| → a plazos.
Exigible hasta |2026-12-31| la mitad: 300 × 750 ÷ 1,500 = $150.00. Contabilizada $300.00 → el delta
es −$150.00. Queda pendiente $150.00.

```catala
#[test]
declaration scope Test_Review_IS07_R5_Mitad_Primer_Periodo:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Review_IS07_R5_Mitad_Primer_Periodo:
  definition result.total_consideration equals $1,500.00
  definition result.operation_rent equals $300.00
  definition result.accounting_rent_in_period equals $300.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $750.00
      -- instalment_due_date: |2026-09-30|
    };
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $750.00
      -- instalment_due_date: |2027-09-30|
    }]
  definition result.operation_accrual_date equals |2025-12-31|
  definition result.last_or_only_instalment_due_date equals |2027-09-30|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.outcome_status = Lis_taxable_base.LisDeferredRentStatus.DeterministicRentComputed
  assertion result.outcome.amounts = Present content Lis_taxable_base.LisDeferredRentAmounts {
    -- period_rent: $150.00
    -- pending_rent_not_integrated: $150.00
    -- tax_adjustment_amount: -$150.00 }
```

### R6 — segundo período: la serie conserva la renta

El mismo calendario en el período siguiente: exigible todo, acumulado $300.00, acumulado anterior
$150.00 → renta del período $150.00 y nada pendiente. La suma de los dos períodos es $300.00, que es
la renta de la operación, y la suma de los dos deltas es cero.

```catala
#[test]
declaration scope Test_Review_IS07_R6_Segundo_Periodo:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Review_IS07_R6_Segundo_Periodo:
  definition result.total_consideration equals $1,500.00
  definition result.operation_rent equals $300.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $750.00
      -- instalment_due_date: |2026-09-30|
    };
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $750.00
      -- instalment_due_date: |2027-09-30|
    }]
  definition result.operation_accrual_date equals |2025-12-31|
  definition result.last_or_only_instalment_due_date equals |2027-09-30|
  definition result.period_end_date equals |2027-12-31|
  definition result.previous_period_end_date equals |2026-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.amounts = Present content Lis_taxable_base.LisDeferredRentAmounts {
    -- period_rent: $150.00
    -- pending_rent_not_integrated: $0.00
    -- tax_adjustment_amount: $150.00 }
```

### R7 — evento anticipado total (art. 11.4 ¶3)

Anticipo del 100 % el |2026-09-30|: la renta pendiente se entiende obtenida en el período del suceso,
así que el período del anticipo integra los $300.00 completos y no queda pendiente nada. El período
siguiente no integra nada. Es la lectura del párrafo tercero, que habla de la renta pendiente de
imputación y no de la proporción de los cobros.

```catala
#[test]
declaration scope Test_Review_IS07_R7_Anticipo_Total_Periodo_Del_Suceso:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Review_IS07_R7_Anticipo_Total_Periodo_Del_Suceso:
  definition result.total_consideration equals $1,500.00
  definition result.operation_rent equals $300.00
  definition result.accounting_rent_in_period equals $300.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $750.00
      -- instalment_due_date: |2026-09-30|
    };
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $750.00
      -- instalment_due_date: |2027-09-30|
    }]
  definition result.operation_accrual_date equals |2025-12-31|
  definition result.last_or_only_instalment_due_date equals |2027-09-30|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Present content |2026-09-30|
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.amounts = Present content Lis_taxable_base.LisDeferredRentAmounts {
    -- period_rent: $300.00
    -- pending_rent_not_integrated: $0.00
    -- tax_adjustment_amount: $0.00 }
```

### R7b — el período siguiente al anticipo no vuelve a integrar

```catala
#[test]
declaration scope Test_Review_IS07_R7b_Anticipo_Total_Periodo_Posterior:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Review_IS07_R7b_Anticipo_Total_Periodo_Posterior:
  definition result.total_consideration equals $1,500.00
  definition result.operation_rent equals $300.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $750.00
      -- instalment_due_date: |2026-09-30|
    };
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $750.00
      -- instalment_due_date: |2027-09-30|
    }]
  definition result.operation_accrual_date equals |2025-12-31|
  definition result.last_or_only_instalment_due_date equals |2027-09-30|
  definition result.period_end_date equals |2027-12-31|
  definition result.previous_period_end_date equals |2026-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Present content |2026-09-30|
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.amounts = Present content Lis_taxable_base.LisDeferredRentAmounts {
    -- period_rent: $0.00
    -- pending_rent_not_integrated: $0.00
    -- tax_adjustment_amount: $0.00 }
```

### R8 — cierres consecutivos: el mismo cierre no es un período

Si el cierre anterior no es anterior al del período, la diferencia de acumulados no mide un período y
no hay cifra. El estado es el de entradas incoherentes y `amounts` es `Absent`.

```catala
#[test]
declaration scope Test_Review_IS07_R8_Cierres_Iguales:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Review_IS07_R8_Cierres_Iguales:
  definition result.total_consideration equals $1,500.00
  definition result.operation_rent equals $300.00
  definition result.accounting_rent_in_period equals $300.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $750.00
      -- instalment_due_date: |2026-09-30|
    };
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $750.00
      -- instalment_due_date: |2027-09-30|
    }]
  definition result.operation_accrual_date equals |2025-12-31|
  definition result.last_or_only_instalment_due_date equals |2027-09-30|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2026-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.outcome_status = Lis_taxable_base.LisDeferredRentStatus.DeferredPriceInputsIncoherent
  assertion result.outcome.amounts = Absent
```

## Ordinal 2.º del art. 11.3.1.º

### R9 — gasto contabilizado después del devengo, sin tributación inferior (la excepción opera)

Gasto de $1,000.00 devengado el |2026-05-01| y registrado en pérdidas y ganancias el |2027-03-01|.
Art. 11.3.1.º ¶2: la imputación va al período del registro contable —2027—, no al del devengo, y por
tanto este período (que cierra en |2026-12-31|) no deduce nada. Las cuotas comparadas son iguales: no
hay tributación inferior y la excepción se aplica.

```catala
#[test]
declaration scope Test_Review_IS07_R9_Gasto_Registro_Posterior:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Review_IS07_R9_Gasto_Registro_Posterior:
  definition result.item_is_expense equals true
  definition result.item_amount equals $1,000.00
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2026-05-01|
  definition result.accounting_record_date equals |2027-03-01|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.affected_period_ends equals [|2026-12-31|; |2027-12-31|]
  definition result.no_lower_taxation_evidence equals [
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2026-12-31|
      -- quota_under_preceding_apartados: $200.00
      -- quota_under_accounting_record: $200.00
    };
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2027-12-31|
      -- quota_under_preceding_apartados: $50.00
      -- quota_under_accounting_record: $50.00
    }]
  assertion result.outcome.outcome_status = Lis_taxable_base.LisAccountingImputationStatus.ImputationDetermined
  assertion result.outcome.lower_taxation_proof = Lis_taxable_base.LisLowerTaxationProof.ProvenNoLowerTaxation
  assertion result.outcome.determination = Present content Lis_taxable_base.LisAccountingImputationDetermination {
    -- deductible_expense: $0.00
    -- integrable_income: $0.00
    -- imputation_outcome: ImputedInAnotherPeriod
    -- exception_status: AccountingRecordExceptionApplied }
```

### R10 — el mismo gasto con tributación inferior siguiendo el registro contable

Si seguir el registro contable tributa menos (cuota $120.00 frente a $200.00), el art. 11.3.1.º ¶2
rechaza la excepción y manda el devengo: el gasto se imputa en el período del devengo y se deduce
aquí.

```catala
#[test]
declaration scope Test_Review_IS07_R10_Gasto_Tributacion_Inferior:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Review_IS07_R10_Gasto_Tributacion_Inferior:
  definition result.item_is_expense equals true
  definition result.item_amount equals $1,000.00
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2026-05-01|
  definition result.accounting_record_date equals |2027-03-01|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.affected_period_ends equals [|2026-12-31|; |2027-12-31|]
  definition result.no_lower_taxation_evidence equals [
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2026-12-31|
      -- quota_under_preceding_apartados: $200.00
      -- quota_under_accounting_record: $120.00
    };
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2027-12-31|
      -- quota_under_preceding_apartados: $50.00
      -- quota_under_accounting_record: $50.00
    }]
  assertion result.outcome.outcome_status = Lis_taxable_base.LisAccountingImputationStatus.ImputationDetermined
  assertion result.outcome.lower_taxation_proof = Lis_taxable_base.LisLowerTaxationProof.ProvenLowerTaxation
  assertion result.outcome.determination = Present content Lis_taxable_base.LisAccountingImputationDetermination {
    -- deductible_expense: $1,000.00
    -- integrable_income: $0.00
    -- imputation_outcome: ImputedInPeriodByAccrual
    -- exception_status: AccountingRecordExceptionRejectedLowerTaxation }
```

### R11 — la excepción material sin prueba completa no publica cifra

Faltando la comparación de uno de los dos períodos afectados no hay prueba y el estado es
`ImputationEvidenceIncomplete` con `determination` `Absent`. No se presume la regla general ni se
publica un cero.

```catala
#[test]
declaration scope Test_Review_IS07_R11_Evidencia_Incompleta:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Review_IS07_R11_Evidencia_Incompleta:
  definition result.item_is_expense equals true
  definition result.item_amount equals $1,000.00
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2026-05-01|
  definition result.accounting_record_date equals |2027-03-01|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.affected_period_ends equals [|2026-12-31|; |2027-12-31|]
  definition result.no_lower_taxation_evidence equals [
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2026-12-31|
      -- quota_under_preceding_apartados: $200.00
      -- quota_under_accounting_record: $200.00
    }]
  assertion result.outcome.outcome_status = Lis_taxable_base.LisAccountingImputationStatus.ImputationEvidenceIncomplete
  assertion result.outcome.lower_taxation_proof = Lis_taxable_base.LisLowerTaxationProof.ProofNotAvailable
  assertion result.outcome.determination = Absent
```

### R12 — fechas incoherentes

Con el cierre anterior igual al del período no hay período que calificar: `ImputationDatesIncoherent`
y `determination` `Absent`, aunque la evidencia esté completa.

```catala
#[test]
declaration scope Test_Review_IS07_R12_Fechas_Incoherentes:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Review_IS07_R12_Fechas_Incoherentes:
  definition result.item_is_expense equals true
  definition result.item_amount equals $1,000.00
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2026-05-01|
  definition result.accounting_record_date equals |2026-11-30|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2026-12-31|
  definition result.affected_period_ends equals [|2026-12-31|; |2027-12-31|]
  definition result.no_lower_taxation_evidence equals [
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2026-12-31|
      -- quota_under_preceding_apartados: $200.00
      -- quota_under_accounting_record: $200.00
    };
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2027-12-31|
      -- quota_under_preceding_apartados: $50.00
      -- quota_under_accounting_record: $50.00
    }]
  assertion result.outcome.outcome_status = Lis_taxable_base.LisAccountingImputationStatus.ImputationDatesIncoherent
  assertion result.outcome.determination = Absent
```

### R13 — gasto y registro en el MISMO período impositivo (art. 11.3.1.º ¶2, «en un período distinto»)

El párrafo segundo solo habla de ítems «imputados contablemente … en un período impositivo distinto de
aquel en el que proceda su imputación temporal». Con el devengo |2026-01-15| y el registro
|2026-11-30| los dos caen en el período que cierra en |2026-12-31|: no hay excepción que aplicar ni
prueba de cuotas que exigir, y la regla general del apartado 1 imputa el gasto a ese período. La
calificación es determinada y el gasto se deduce.

```catala
#[test]
declaration scope Test_Review_IS07_R13_Mismo_Periodo_Sin_Evidencia:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Review_IS07_R13_Mismo_Periodo_Sin_Evidencia:
  definition result.item_is_expense equals true
  definition result.item_amount equals $1,000.00
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2026-01-15|
  definition result.accounting_record_date equals |2026-11-30|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.affected_period_ends equals [|2026-12-31|]
  definition result.no_lower_taxation_evidence equals []
  assertion result.outcome.outcome_status = Lis_taxable_base.LisAccountingImputationStatus.ImputationDetermined
  assertion result.outcome.determination = Present content Lis_taxable_base.LisAccountingImputationDetermination {
    -- deductible_expense: $1,000.00
    -- integrable_income: $0.00
    -- imputation_outcome: ImputedInPeriodByAccrual
    -- exception_status: AccountingRecordExceptionNotApplicable }
```

### R14 — ingreso contabilizado antes del devengo, en el mismo período

Misma lectura del párrafo segundo para un ingreso: devengo |2026-08-01| y registro |2026-02-01|, los
dos dentro del período que cierra en |2026-12-31|. No hay período distinto y la regla general imputa
el ingreso a ese período.

```catala
#[test]
declaration scope Test_Review_IS07_R14_Ingreso_Mismo_Periodo:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Review_IS07_R14_Ingreso_Mismo_Periodo:
  definition result.item_is_expense equals false
  definition result.item_amount equals $500.00
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2026-08-01|
  definition result.accounting_record_date equals |2026-02-01|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.affected_period_ends equals [|2026-12-31|]
  definition result.no_lower_taxation_evidence equals []
  assertion result.outcome.outcome_status = Lis_taxable_base.LisAccountingImputationStatus.ImputationDetermined
  assertion result.outcome.determination = Present content Lis_taxable_base.LisAccountingImputationDetermination {
    -- deductible_expense: $0.00
    -- integrable_income: $500.00
    -- imputation_outcome: ImputedInPeriodByAccrual
    -- exception_status: AccountingRecordExceptionNotApplicable }
```

### R15 — devengo en 29 de febrero: el año se computa redondeando a fin de mes

Devengo |2024-02-29|. Un año después no existe el 29 de febrero de 2025, así que el corte se mide
sobre |2025-02-28|. Un último plazo el |2025-02-28| es exactamente un año —no a plazos— y el
|2025-03-01| ya lo supera —a plazos—.

```catala
#[test]
declaration scope Test_Review_IS07_R15_Bisiesto_Corte_Exacto:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Review_IS07_R15_Bisiesto_Corte_Exacto:
  definition result.total_consideration equals $1,000.00
  definition result.operation_rent equals $100.00
  definition result.accounting_rent_in_period equals $100.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $1,000.00
      -- instalment_due_date: |2025-02-28|
    }]
  definition result.operation_accrual_date equals |2024-02-29|
  definition result.last_or_only_instalment_due_date equals |2025-02-28|
  definition result.period_end_date equals |2024-12-31|
  definition result.previous_period_end_date equals |2023-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.outcome_status = Lis_taxable_base.LisDeferredRentStatus.NotADeferredPriceOperation
  assertion result.outcome.amounts = Absent
```

```catala
#[test]
declaration scope Test_Review_IS07_R15b_Bisiesto_Un_Dia_Mas:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Review_IS07_R15b_Bisiesto_Un_Dia_Mas:
  definition result.total_consideration equals $1,000.00
  definition result.operation_rent equals $100.00
  definition result.accounting_rent_in_period equals $100.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $1,000.00
      -- instalment_due_date: |2025-03-01|
    }]
  definition result.operation_accrual_date equals |2024-02-29|
  definition result.last_or_only_instalment_due_date equals |2025-03-01|
  definition result.period_end_date equals |2024-12-31|
  definition result.previous_period_end_date equals |2023-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  # Cobros exigibles cero en el período (frontera `$0` del ticket): nada vence hasta |2025-03-01|, la
  # proporción es 0 % y la renta del período es $0.00 con los $100.00 pendientes. Cero es una cifra
  # aquí porque el estado es determinista; no es la ausencia de importe.
  assertion result.outcome.outcome_status = Lis_taxable_base.LisDeferredRentStatus.DeterministicRentComputed
  assertion result.outcome.amounts = Present content Lis_taxable_base.LisDeferredRentAmounts {
    -- period_rent: $0.00
    -- pending_rent_not_integrated: $100.00
    -- tax_adjustment_amount: -$100.00 }
```

### R16 — renta de la operación negativa, imputada con su signo

Contraprestación $1,000.00 y renta −$200.00 (una pérdida). Exigible la mitad: −200 × 0,5 = −$100.00.
No se acota en cero: el signo es del art. 11.4 ¶1 y de la renta, no de la contraprestación.

```catala
#[test]
declaration scope Test_Review_IS07_R16_Renta_Negativa:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Review_IS07_R16_Renta_Negativa:
  definition result.total_consideration equals $1,000.00
  definition result.operation_rent equals -$200.00
  definition result.accounting_rent_in_period equals -$200.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $500.00
      -- instalment_due_date: |2026-09-30|
    };
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $500.00
      -- instalment_due_date: |2027-09-30|
    }]
  definition result.operation_accrual_date equals |2025-12-31|
  definition result.last_or_only_instalment_due_date equals |2027-09-30|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.amounts = Present content Lis_taxable_base.LisDeferredRentAmounts {
    -- period_rent: -$100.00
    -- pending_rent_not_integrated: -$100.00
    -- tax_adjustment_amount: $100.00 }
```

### R17 — conservación en un calendario de cuatro plazos

Contraprestación $1,000.00 en cuatro plazos de $250.00 y renta $400.00. En el primer período vencen
dos plazos, así que lo exigible hasta |2026-12-31| es $500.00: la mitad de la contraprestación y
$200.00 de renta acumulada, con $200.00 pendientes. La serie completa de los períodos suma $400.00,
que es la renta de la operación.

```catala
#[test]
declaration scope Test_Review_IS07_R17_Segundo_De_Cuatro:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Review_IS07_R17_Segundo_De_Cuatro:
  definition result.total_consideration equals $1,000.00
  definition result.operation_rent equals $400.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $250.00
      -- instalment_due_date: |2026-06-30|
    };
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $250.00
      -- instalment_due_date: |2026-12-31|
    };
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $250.00
      -- instalment_due_date: |2027-06-30|
    };
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $250.00
      -- instalment_due_date: |2027-12-31|
    }]
  definition result.operation_accrual_date equals |2025-12-31|
  definition result.last_or_only_instalment_due_date equals |2027-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.amounts = Present content Lis_taxable_base.LisDeferredRentAmounts {
    -- period_rent: $200.00
    -- pending_rent_not_integrated: $200.00
    -- tax_adjustment_amount: $200.00 }
```
