> Using Lis_taxable_base

# Auditoría independiente de W4-IS-07 (r5) — casos propios calculados desde el texto fijado

Casos del **Blind Auditor** (rol 3 de `AGENTS.md` §2) sobre el núcleo determinista de los arts. 10 y 11
de la LIS de 2026. Las cifras se calculan a mano desde `sources/lis_27_2014/2026/BOE-A-2014-12328.md`
(art. 10.1, art. 10.3, art. 11.3.1.º párrafos primero y segundo, art. 11.4 párrafos primero a tercero)
y desde la `catala-metadata` congelada; no se ha leído el fichero de tests del Coder ni el del Oracle
para escribir ninguna expectativa.

Se ejecuta como fichero temporal dentro de `src/lis/tests/` y se borra del árbol antes del commit: el
contrato de ficheros del rol auditor solo admite su cierre JSON (`AGENTS.md` §5.8). La copia que queda
en `docs/reports/` es la evidencia reproducible.

Convención de las etiquetas: **A** base imponible (art. 10), **B** renta de la operación a plazos
(art. 11.4), **C** ordinal 2.º del art. 11.3.1.º. Los casos C14 a C17 son los que la revisión
`6357639813` pedía aislar: devengo y registro contable **los dos fuera** del período calculado. Se
asertan sobre el comportamiento del módulo tal como está, con el cálculo del BOE escrito al lado en el
comentario, porque el contrato congelado no puede decidirlos y el defecto no se corrige desde este rol.

## A. Base imponible (art. 10.1 y 10.3)

### A1 — renta del período, correcciones con signo y base negativa

Art. 10.1: la base es la renta del período minorada por la compensación de bases negativas anteriores;
el art. 10.3 corrige el resultado contable con el signo de cada precepto. Resultado contable $1,000.00,
correcciones +$250.00 y −$400.00 (renta del período $850.00) y compensación ya acotada por su dueño de
$1,200.00: base −$350.00. La base negativa se conserva, no se acota en cero.

```catala
#[test]
declaration scope Test_Audit_IS07_A1_Base_Negativa:
  output result scope Lis_taxable_base.LisTaxableBase

scope Test_Audit_IS07_A1_Base_Negativa:
  definition result.accounting_result equals $1,000.00
  definition result.tax_adjustments equals [
    Lis_taxable_base.LisTaxAdjustment { -- adjustment_amount: $250.00 };
    Lis_taxable_base.LisTaxAdjustment { -- adjustment_amount: -$400.00 }]
  definition result.adjustments_certification equals AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $1,200.00
  definition result.loss_offset_limit_certification equals LossOffsetLimitCertified
  assertion result.outcome.base_status = Lis_taxable_base.LisTaxableBaseStatus.BaseDeterminedFromCertifiedInputs
  assertion result.outcome.amounts = Present content Lis_taxable_base.LisTaxableBaseAmounts {
    -- income_before_loss_offset: $850.00
    -- taxable_base: -$350.00 }
```

### A2 — frontera `$0`: base exactamente cero, que es cifra y no ausencia

```catala
#[test]
declaration scope Test_Audit_IS07_A2_Base_Cero:
  output result scope Lis_taxable_base.LisTaxableBase

scope Test_Audit_IS07_A2_Base_Cero:
  definition result.accounting_result equals $0.00
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals LossOffsetLimitCertified
  assertion result.outcome.amounts = Present content Lis_taxable_base.LisTaxableBaseAmounts {
    -- income_before_loss_offset: $0.00
    -- taxable_base: $0.00 }
```

### A3 — un céntimo de renta y un céntimo de corrección

```catala
#[test]
declaration scope Test_Audit_IS07_A3_Base_Un_Centimo:
  output result scope Lis_taxable_base.LisTaxableBase

scope Test_Audit_IS07_A3_Base_Un_Centimo:
  definition result.accounting_result equals $0.01
  definition result.tax_adjustments equals [
    Lis_taxable_base.LisTaxAdjustment { -- adjustment_amount: $0.01 }]
  definition result.adjustments_certification equals AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.01
  definition result.loss_offset_limit_certification equals LossOffsetLimitCertified
  assertion result.outcome.amounts = Present content Lis_taxable_base.LisTaxableBaseAmounts {
    -- income_before_loss_offset: $0.02
    -- taxable_base: $0.01 }
```

### A4 — agregado incompleto y límite sin acreditar: manda la incompletitud del agregado

ADR 038 §17.2: sin `AdjustmentsCertifiedComplete` no hay base. Con las dos certificaciones en contra,
el estado que se publica es el que el llamador puede resolver con su propia lista.

```catala
#[test]
declaration scope Test_Audit_IS07_A4_Ambas_Sin_Certificar:
  output result scope Lis_taxable_base.LisTaxableBase

scope Test_Audit_IS07_A4_Ambas_Sin_Certificar:
  definition result.accounting_result equals $1,000.00
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals AdjustmentsCertifiedIncomplete
  definition result.prior_period_loss_offset equals $500.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitNotCertified
  assertion result.outcome.base_status = Lis_taxable_base.LisTaxableBaseStatus.AdjustmentsNotCertifiedComplete
  assertion result.outcome.amounts = Absent
```

### A5 — agregado completo y límite del art. 26.1 sin acreditar: no hay cifra

```catala
#[test]
declaration scope Test_Audit_IS07_A5_Limite_Sin_Acreditar:
  output result scope Lis_taxable_base.LisTaxableBase

scope Test_Audit_IS07_A5_Limite_Sin_Acreditar:
  definition result.accounting_result equals $1,000.00
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $500.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitNotCertified
  assertion result.outcome.base_status = Lis_taxable_base.LisTaxableBaseStatus.LossOffsetLimitNotCertified
  assertion result.outcome.amounts = Absent
```

### A6 — lista vacía de correcciones certificada completa

El art. 10.3 admite un agregado vacío: un resultado contable sin correcciones es una base. La lista
vacía con la certificación completa publica cifra y no un aviso.

```catala
#[test]
declaration scope Test_Audit_IS07_A6_Agregado_Vacio:
  output result scope Lis_taxable_base.LisTaxableBase

scope Test_Audit_IS07_A6_Agregado_Vacio:
  definition result.accounting_result equals $2,500.00
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals LossOffsetLimitCertified
  assertion result.outcome.base_status = Lis_taxable_base.LisTaxableBaseStatus.BaseDeterminedFromCertifiedInputs
  assertion result.outcome.amounts = Present content Lis_taxable_base.LisTaxableBaseAmounts {
    -- income_before_loss_offset: $2,500.00
    -- taxable_base: $2,500.00 }
```

## B. Renta de la operación a plazos (art. 11.4)

### B1 — dos plazos, período del primer vencimiento

Art. 11.4 ¶1: la renta se entiende obtenida proporcionalmente a medida que son exigibles los cobros.
Contraprestación $1,500.00 en dos plazos de $750.00 (|2026-09-30| y |2027-09-30|), devengo
|2025-12-31|, renta de la operación $300.00, resultado contable que ya recoge los $300.00 completos.
Cierre |2026-12-31|: exigible el 50 % de la contraprestación, renta imputable $150.00, renta pendiente
$150.00 y delta fiscal-contable −$150.00.

```catala
#[test]
declaration scope Test_Audit_IS07_B1_Primer_Periodo:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Audit_IS07_B1_Primer_Periodo:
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
  assertion result.outcome.imputation_criterion = Lis_taxable_base.LisImputationCriterion.DueInstalmentsOfDeferredPrice
  assertion result.outcome.amounts = Present content Lis_taxable_base.LisDeferredRentAmounts {
    -- period_rent: $150.00
    -- pending_rent_not_integrated: $150.00
    -- tax_adjustment_amount: -$150.00 }
```

### B2 — el período siguiente cierra la serie: delta +$150.00

Mismo calendario y mismo resultado contable, que no vuelve a recoger renta en |2027|: la renta
imputable acumulada al cierre |2027-12-31| es la renta entera, así que el período imputa $150.00 y el
delta es +$150.00. B1 más B2 suman cero en el ajuste y $300.00 en la renta: la conservación del §3 de la
interfaz vertical.

```catala
#[test]
declaration scope Test_Audit_IS07_B2_Segundo_Periodo:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Audit_IS07_B2_Segundo_Periodo:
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

### B3 — tres plazos con redondeo: la serie telescopa y suma la renta

Contraprestación $1,000.00 en tres plazos de $333.33, $333.33 y $333.34, renta $100.00, resultado
contable que recoge los $100.00 en el primer período. Cocientes: 33,333 %, 66,666 % y 100 %. Rentas
acumuladas redondeadas: $33.33, $66.67 y $100.00; rentas del período $33.33, $33.34 y $33.33, que suman
$100.00. Deltas: −$66.67, +$33.34 y +$33.33, que suman $0.00.

Verificación a mano: 100,00 × 0,33333 = 33,333 → $33.33; 100,00 × 0,66666 = 66,666 → $66.67;
100,00 × 1 = $100.00. La resta de acumulados no redondea (ADR 003 §3.d).

```catala
#[test]
declaration scope Test_Audit_IS07_B3a_Primero_De_Tres:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Audit_IS07_B3a_Primero_De_Tres:
  definition result.total_consideration equals $1,000.00
  definition result.operation_rent equals $100.00
  definition result.accounting_rent_in_period equals $100.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $333.33
      -- instalment_due_date: |2026-06-30|
    };
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $333.33
      -- instalment_due_date: |2027-06-30|
    };
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $333.34
      -- instalment_due_date: |2028-06-30|
    }]
  definition result.operation_accrual_date equals |2025-12-31|
  definition result.last_or_only_instalment_due_date equals |2028-06-30|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.amounts = Present content Lis_taxable_base.LisDeferredRentAmounts {
    -- period_rent: $33.33
    -- pending_rent_not_integrated: $66.67
    -- tax_adjustment_amount: -$66.67 }
```

```catala
#[test]
declaration scope Test_Audit_IS07_B3b_Segundo_De_Tres:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Audit_IS07_B3b_Segundo_De_Tres:
  definition result.total_consideration equals $1,000.00
  definition result.operation_rent equals $100.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $333.33
      -- instalment_due_date: |2026-06-30|
    };
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $333.33
      -- instalment_due_date: |2027-06-30|
    };
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $333.34
      -- instalment_due_date: |2028-06-30|
    }]
  definition result.operation_accrual_date equals |2025-12-31|
  definition result.last_or_only_instalment_due_date equals |2028-06-30|
  definition result.period_end_date equals |2027-12-31|
  definition result.previous_period_end_date equals |2026-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.amounts = Present content Lis_taxable_base.LisDeferredRentAmounts {
    -- period_rent: $33.34
    -- pending_rent_not_integrated: $33.33
    -- tax_adjustment_amount: $33.34 }
```

```catala
#[test]
declaration scope Test_Audit_IS07_B3c_Tercero_De_Tres:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Audit_IS07_B3c_Tercero_De_Tres:
  definition result.total_consideration equals $1,000.00
  definition result.operation_rent equals $100.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $333.33
      -- instalment_due_date: |2026-06-30|
    };
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $333.33
      -- instalment_due_date: |2027-06-30|
    };
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $333.34
      -- instalment_due_date: |2028-06-30|
    }]
  definition result.operation_accrual_date equals |2025-12-31|
  definition result.last_or_only_instalment_due_date equals |2028-06-30|
  definition result.period_end_date equals |2028-12-31|
  definition result.previous_period_end_date equals |2027-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.amounts = Present content Lis_taxable_base.LisDeferredRentAmounts {
    -- period_rent: $33.33
    -- pending_rent_not_integrated: $0.00
    -- tax_adjustment_amount: $33.33 }
```

### B4 — corte del año: el aniversario exacto no es operación a plazos

Art. 11.4 ¶2 exige que el período entre el devengo y el vencimiento del último o único plazo sea
**superior** al año. Devengo |2025-03-15| y único plazo |2026-03-15|: exactamente un año, no superior.

```catala
#[test]
declaration scope Test_Audit_IS07_B4_Aniversario_Exacto:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Audit_IS07_B4_Aniversario_Exacto:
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
  assertion result.outcome.imputation_criterion = Lis_taxable_base.LisImputationCriterion.AccrualNotADeferredOperation
  assertion result.outcome.amounts = Absent
```

### B5 — 29 de febrero: el año se computa redondeando a fin de mes

Devengo |2024-02-29|: el año se cumple el |2025-02-28| (ADR 003 §2.2), así que un plazo al |2025-02-28|
no supera el año y uno al |2025-03-01| sí.

```catala
#[test]
declaration scope Test_Audit_IS07_B5a_Bisiesto_Aniversario:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Audit_IS07_B5a_Bisiesto_Aniversario:
  definition result.total_consideration equals $1,000.00
  definition result.operation_rent equals $100.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $1,000.00
      -- instalment_due_date: |2025-02-28|
    }]
  definition result.operation_accrual_date equals |2024-02-29|
  definition result.last_or_only_instalment_due_date equals |2025-02-28|
  definition result.period_end_date equals |2025-12-31|
  definition result.previous_period_end_date equals |2024-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.outcome_status = Lis_taxable_base.LisDeferredRentStatus.NotADeferredPriceOperation
  assertion result.outcome.amounts = Absent
```

```catala
#[test]
declaration scope Test_Audit_IS07_B5b_Bisiesto_Un_Dia_Mas:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Audit_IS07_B5b_Bisiesto_Un_Dia_Mas:
  definition result.total_consideration equals $1,000.00
  definition result.operation_rent equals $100.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $1,000.00
      -- instalment_due_date: |2025-03-01|
    }]
  definition result.operation_accrual_date equals |2024-02-29|
  definition result.last_or_only_instalment_due_date equals |2025-03-01|
  definition result.period_end_date equals |2025-12-31|
  definition result.previous_period_end_date equals |2024-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.outcome_status = Lis_taxable_base.LisDeferredRentStatus.DeterministicRentComputed
  assertion result.outcome.amounts = Present content Lis_taxable_base.LisDeferredRentAmounts {
    -- period_rent: $100.00
    -- pending_rent_not_integrated: $0.00
    -- tax_adjustment_amount: $100.00 }
```

### B6 — nada exigible en el período: renta del período cero y renta pendiente intacta

```catala
#[test]
declaration scope Test_Audit_IS07_B6_Nada_Exigible:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Audit_IS07_B6_Nada_Exigible:
  definition result.total_consideration equals $1,000.00
  definition result.operation_rent equals $300.00
  definition result.accounting_rent_in_period equals $100.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $1,000.00
      -- instalment_due_date: |2027-06-30|
    }]
  definition result.operation_accrual_date equals |2025-12-31|
  definition result.last_or_only_instalment_due_date equals |2027-06-30|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.amounts = Present content Lis_taxable_base.LisDeferredRentAmounts {
    -- period_rent: $0.00
    -- pending_rent_not_integrated: $300.00
    -- tax_adjustment_amount: -$100.00 }
```

### B7 — lista vacía con contraprestación positiva: el calendario no describe un reparto

```catala
#[test]
declaration scope Test_Audit_IS07_B7_Lista_Vacia:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Audit_IS07_B7_Lista_Vacia:
  definition result.total_consideration equals $1,000.00
  definition result.operation_rent equals $300.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals []
  definition result.operation_accrual_date equals |2025-12-31|
  definition result.last_or_only_instalment_due_date equals |2027-06-30|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.outcome_status = Lis_taxable_base.LisDeferredRentStatus.DeferredPriceInputsIncoherent
  assertion result.outcome.amounts = Absent
```

### B8 — divisor cero: contraprestación de $0.00

No hay cociente ni operación a plazos: la guarda del divisor no publica un reparto inventado.

```catala
#[test]
declaration scope Test_Audit_IS07_B8_Divisor_Cero:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Audit_IS07_B8_Divisor_Cero:
  definition result.total_consideration equals $0.00
  definition result.operation_rent equals $0.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals []
  definition result.operation_accrual_date equals |2025-12-31|
  definition result.last_or_only_instalment_due_date equals |2027-06-30|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.outcome_status = Lis_taxable_base.LisDeferredRentStatus.NotADeferredPriceOperation
  assertion result.outcome.amounts = Absent
```

### B9 — la suma de los plazos no es la contraprestación

Un reparto al que le sobra un importe no es un reparto: el tope del 100 % no puede taparlo.

```catala
#[test]
declaration scope Test_Audit_IS07_B9_Suma_Distinta:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Audit_IS07_B9_Suma_Distinta:
  definition result.total_consideration equals $1,000.00
  definition result.operation_rent equals $300.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $600.00
      -- instalment_due_date: |2026-06-30|
    };
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $500.00
      -- instalment_due_date: |2027-06-30|
    }]
  definition result.operation_accrual_date equals |2025-12-31|
  definition result.last_or_only_instalment_due_date equals |2027-06-30|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.outcome_status = Lis_taxable_base.LisDeferredRentStatus.DeferredPriceInputsIncoherent
  assertion result.outcome.amounts = Absent
```

### B10 — vencimientos decrecientes

```catala
#[test]
declaration scope Test_Audit_IS07_B10_Vencimientos_Decrecientes:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Audit_IS07_B10_Vencimientos_Decrecientes:
  definition result.total_consideration equals $1,000.00
  definition result.operation_rent equals $300.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $500.00
      -- instalment_due_date: |2027-06-30|
    };
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $500.00
      -- instalment_due_date: |2026-06-30|
    }]
  definition result.operation_accrual_date equals |2025-12-31|
  definition result.last_or_only_instalment_due_date equals |2027-06-30|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.outcome_status = Lis_taxable_base.LisDeferredRentStatus.DeferredPriceInputsIncoherent
  assertion result.outcome.amounts = Absent
```

### B11 — plazo anterior al devengo de la operación

```catala
#[test]
declaration scope Test_Audit_IS07_B11_Plazo_Antes_Del_Devengo:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Audit_IS07_B11_Plazo_Antes_Del_Devengo:
  definition result.total_consideration equals $1,000.00
  definition result.operation_rent equals $300.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $400.00
      -- instalment_due_date: |2025-06-30|
    };
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $600.00
      -- instalment_due_date: |2027-06-30|
    }]
  definition result.operation_accrual_date equals |2025-12-31|
  definition result.last_or_only_instalment_due_date equals |2027-06-30|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.outcome_status = Lis_taxable_base.LisDeferredRentStatus.DeferredPriceInputsIncoherent
  assertion result.outcome.amounts = Absent
```

### B12 — el último plazo declarado no es el máximo de la lista

```catala
#[test]
declaration scope Test_Audit_IS07_B12_Ultimo_Plazo_No_Maximo:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Audit_IS07_B12_Ultimo_Plazo_No_Maximo:
  definition result.total_consideration equals $1,000.00
  definition result.operation_rent equals $300.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $500.00
      -- instalment_due_date: |2026-06-30|
    };
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $500.00
      -- instalment_due_date: |2027-06-30|
    }]
  definition result.operation_accrual_date equals |2025-12-31|
  definition result.last_or_only_instalment_due_date equals |2027-01-01|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.outcome_status = Lis_taxable_base.LisDeferredRentStatus.DeferredPriceInputsIncoherent
  assertion result.outcome.amounts = Absent
```

### B13 — cierres no consecutivos

```catala
#[test]
declaration scope Test_Audit_IS07_B13_Cierres_No_Consecutivos:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Audit_IS07_B13_Cierres_No_Consecutivos:
  definition result.total_consideration equals $1,000.00
  definition result.operation_rent equals $300.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $500.00
      -- instalment_due_date: |2026-06-30|
    };
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $500.00
      -- instalment_due_date: |2027-06-30|
    }]
  definition result.operation_accrual_date equals |2025-12-31|
  definition result.last_or_only_instalment_due_date equals |2027-06-30|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2026-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.outcome_status = Lis_taxable_base.LisDeferredRentStatus.DeferredPriceInputsIncoherent
  assertion result.outcome.amounts = Absent
```

### B14 — importe de plazo negativo

Primer plazo −$100.00 y segundo $1,100.00: el orden, la suma y el máximo se cumplen; la negatividad no.

```catala
#[test]
declaration scope Test_Audit_IS07_B14_Plazo_Negativo:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Audit_IS07_B14_Plazo_Negativo:
  definition result.total_consideration equals $1,000.00
  definition result.operation_rent equals $300.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: -$100.00
      -- instalment_due_date: |2026-06-30|
    };
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: $1,100.00
      -- instalment_due_date: |2027-06-30|
    }]
  definition result.operation_accrual_date equals |2025-12-31|
  definition result.last_or_only_instalment_due_date equals |2027-06-30|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.outcome_status = Lis_taxable_base.LisDeferredRentStatus.DeferredPriceInputsIncoherent
  assertion result.outcome.amounts = Absent
```

### B15 — contraprestación negativa: no hay operación a plazos

La guarda del corte del año y del divisor se resuelve antes que la de negatividad, así que una
contraprestación negativa no publica reparto. Se aserta el estado observado.

```catala
#[test]
declaration scope Test_Audit_IS07_B15_Contraprestacion_Negativa:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Audit_IS07_B15_Contraprestacion_Negativa:
  definition result.total_consideration equals -$1,000.00
  definition result.operation_rent equals -$300.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals [
    Lis_taxable_base.LisDeferredInstalment {
      -- instalment_amount: -$1,000.00
      -- instalment_due_date: |2027-06-30|
    }]
  definition result.operation_accrual_date equals |2025-12-31|
  definition result.last_or_only_instalment_due_date equals |2027-06-30|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.outcome_status = Lis_taxable_base.LisDeferredRentStatus.NotADeferredPriceOperation
  assertion result.outcome.amounts = Absent
```

### B16 — anticipo total (art. 11.4 ¶3): toda la renta pendiente en el período del suceso

```catala
#[test]
declaration scope Test_Audit_IS07_B16_Anticipo_Total:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Audit_IS07_B16_Anticipo_Total:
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
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Present content |2026-05-31|
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.outcome_status = Lis_taxable_base.LisDeferredRentStatus.DeterministicRentComputed
  assertion result.outcome.amounts = Present content Lis_taxable_base.LisDeferredRentAmounts {
    -- period_rent: $300.00
    -- pending_rent_not_integrated: $0.00
    -- tax_adjustment_amount: $300.00 }
```

### B17 — anticipo parcial: el núcleo no lo decide

```catala
#[test]
declaration scope Test_Audit_IS07_B17_Anticipo_Parcial:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Audit_IS07_B17_Anticipo_Parcial:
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
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Present content |2026-05-31|
  definition result.early_realisation_covers_all_deferred_amounts equals false
  assertion result.outcome.outcome_status = Lis_taxable_base.LisDeferredRentStatus.PartialEarlyRealisationNotDeterminable
  assertion result.outcome.amounts = Absent
```

### B18 — componente financiero y opción por el devengo: estados no deterministas

O-1 y O-3 del ADR 038 §12: el núcleo no separa el componente financiero ni presume la opción.

```catala
#[test]
declaration scope Test_Audit_IS07_B18a_Componente_Financiero:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Audit_IS07_B18a_Componente_Financiero:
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
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals true
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.outcome_status = Lis_taxable_base.LisDeferredRentStatus.FinancialComponentNotSeparable
  assertion result.outcome.amounts = Absent
```

```catala
#[test]
declaration scope Test_Audit_IS07_B18b_Opcion_Por_Devengo:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Audit_IS07_B18b_Opcion_Por_Devengo:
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
  definition result.entity_applies_accrual_criterion equals true
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.outcome_status = Lis_taxable_base.LisDeferredRentStatus.AccrualElectionNotAccredited
  assertion result.outcome.amounts = Absent
```

### B19 — renta negativa (pérdida de la operación) con el signo conservado

El art. 11.4 imputa «las rentas»: una pérdida se imputa con su signo y el delta se calcula con la renta
negativa.

```catala
#[test]
declaration scope Test_Audit_IS07_B19_Renta_Negativa:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Audit_IS07_B19_Renta_Negativa:
  definition result.total_consideration equals $1,500.00
  definition result.operation_rent equals -$300.00
  definition result.accounting_rent_in_period equals -$300.00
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
  assertion result.outcome.amounts = Present content Lis_taxable_base.LisDeferredRentAmounts {
    -- period_rent: -$150.00
    -- pending_rent_not_integrated: -$150.00
    -- tax_adjustment_amount: $150.00 }
```

## C. Ordinal 2.º del art. 11.3.1.º

### C1 — gasto devengado y contabilizado en el mismo período (el borde que se corrigió)

Art. 11.3.1.º ¶2: la excepción se refiere a un «período impositivo distinto» y a un gasto contabilizado
en un período **posterior**. Devengo |2026-11-30| y registro |2026-12-15|, los dos dentro del período
que cierra en |2026-12-31|: no hay excepción que aplicar, rige el apartado 1 y el gasto se deduce aquí.
No se exige la prueba de cuotas de dos períodos porque no hay dos períodos.

```catala
#[test]
declaration scope Test_Audit_IS07_C1_Gasto_Mismo_Periodo:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Audit_IS07_C1_Gasto_Mismo_Periodo:
  definition result.item_is_expense equals true
  definition result.item_amount equals $1,000.00
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2026-11-30|
  definition result.accounting_record_date equals |2026-12-15|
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

### C2 — ingreso devengado y contabilizado en el mismo período, registro anterior al devengo

```catala
#[test]
declaration scope Test_Audit_IS07_C2_Ingreso_Mismo_Periodo:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Audit_IS07_C2_Ingreso_Mismo_Periodo:
  definition result.item_is_expense equals false
  definition result.item_amount equals $500.00
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2026-11-30|
  definition result.accounting_record_date equals |2026-03-15|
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

### C3 — gasto material con la prueba de cuotas completa e igual: la excepción opera

Devengo |2025-06-30| (período anterior) y registro |2026-03-01| (período calculado): el gasto se imputa
en el período del registro contable. Cuotas iguales en los dos períodos afectados: seguir el registro no
tributa menos y la excepción del ¶2 se aplica.

```catala
#[test]
declaration scope Test_Audit_IS07_C3_Material_Con_Prueba_Igual:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Audit_IS07_C3_Material_Con_Prueba_Igual:
  definition result.item_is_expense equals true
  definition result.item_amount equals $1,000.00
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2025-06-30|
  definition result.accounting_record_date equals |2026-03-01|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.affected_period_ends equals [|2025-12-31|; |2026-12-31|]
  definition result.no_lower_taxation_evidence equals [
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2025-12-31|
      -- quota_under_preceding_apartados: $200.00
      -- quota_under_accounting_record: $200.00
    };
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2026-12-31|
      -- quota_under_preceding_apartados: $250.00
      -- quota_under_accounting_record: $250.00
    }]
  assertion result.outcome.outcome_status = Lis_taxable_base.LisAccountingImputationStatus.ImputationDetermined
  assertion result.outcome.lower_taxation_proof = Lis_taxable_base.LisLowerTaxationProof.ProvenNoLowerTaxation
  assertion result.outcome.determination = Present content Lis_taxable_base.LisAccountingImputationDetermination {
    -- deductible_expense: $1,000.00
    -- integrable_income: $0.00
    -- imputation_outcome: ImputedInPeriodByAccountingRecord
    -- exception_status: AccountingRecordExceptionApplied }
```

### C4 — cuota inferior siguiendo el registro contable: prueba negativa y rechazo de la excepción

Art. 11.3.1.º ¶2 in fine: la excepción exige «que de ello no se derive una tributación inferior». Cuota
de $120.00 frente a $200.00 en el período del devengo: se rechaza la excepción y manda el devengo, que
cae en el período anterior, así que este período no deduce nada.

```catala
#[test]
declaration scope Test_Audit_IS07_C4_Tributacion_Inferior:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Audit_IS07_C4_Tributacion_Inferior:
  definition result.item_is_expense equals true
  definition result.item_amount equals $1,000.00
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2025-06-30|
  definition result.accounting_record_date equals |2026-03-01|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.affected_period_ends equals [|2025-12-31|; |2026-12-31|]
  definition result.no_lower_taxation_evidence equals [
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2025-12-31|
      -- quota_under_preceding_apartados: $200.00
      -- quota_under_accounting_record: $120.00
    };
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2026-12-31|
      -- quota_under_preceding_apartados: $250.00
      -- quota_under_accounting_record: $250.00
    }]
  assertion result.outcome.outcome_status = Lis_taxable_base.LisAccountingImputationStatus.ImputationDetermined
  assertion result.outcome.lower_taxation_proof = Lis_taxable_base.LisLowerTaxationProof.ProvenLowerTaxation
  assertion result.outcome.determination = Present content Lis_taxable_base.LisAccountingImputationDetermination {
    -- deductible_expense: $0.00
    -- integrable_income: $0.00
    -- imputation_outcome: ImputedInAnotherPeriod
    -- exception_status: AccountingRecordExceptionRejectedLowerTaxation }
```

### C5 — excepción material con una sola comparación: evidencia incompleta

ADR 038 §17.9 y art. 11.3.1.º ¶2: con la excepción material y sin la comparación de cuotas de todos los
períodos afectados no se sabe si la excepción opera. El estado lo declara y no hay determinación.

```catala
#[test]
declaration scope Test_Audit_IS07_C5_Evidencia_Incompleta:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Audit_IS07_C5_Evidencia_Incompleta:
  definition result.item_is_expense equals true
  definition result.item_amount equals $1,000.00
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2025-06-30|
  definition result.accounting_record_date equals |2026-03-01|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.affected_period_ends equals [|2025-12-31|; |2026-12-31|]
  definition result.no_lower_taxation_evidence equals [
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2026-12-31|
      -- quota_under_preceding_apartados: $250.00
      -- quota_under_accounting_record: $250.00
    }]
  assertion result.outcome.outcome_status = Lis_taxable_base.LisAccountingImputationStatus.ImputationEvidenceIncomplete
  assertion result.outcome.lower_taxation_proof = Lis_taxable_base.LisLowerTaxationProof.ProofNotAvailable
  assertion result.outcome.determination = Absent
```

### C6 — período afectado repetido: no es una comparación más

```catala
#[test]
declaration scope Test_Audit_IS07_C6_Periodo_Afectado_Repetido:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Audit_IS07_C6_Periodo_Afectado_Repetido:
  definition result.item_is_expense equals true
  definition result.item_amount equals $1,000.00
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2025-06-30|
  definition result.accounting_record_date equals |2026-03-01|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.affected_period_ends equals [|2026-12-31|; |2026-12-31|]
  definition result.no_lower_taxation_evidence equals [
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2025-12-31|
      -- quota_under_preceding_apartados: $200.00
      -- quota_under_accounting_record: $200.00
    };
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2026-12-31|
      -- quota_under_preceding_apartados: $250.00
      -- quota_under_accounting_record: $250.00
    }]
  assertion result.outcome.outcome_status = Lis_taxable_base.LisAccountingImputationStatus.ImputationEvidenceIncomplete
  assertion result.outcome.determination = Absent
```

### C7 — comparaciones repetidas en la evidencia

```catala
#[test]
declaration scope Test_Audit_IS07_C7_Evidencia_Repetida:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Audit_IS07_C7_Evidencia_Repetida:
  definition result.item_is_expense equals true
  definition result.item_amount equals $1,000.00
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2025-06-30|
  definition result.accounting_record_date equals |2026-03-01|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.affected_period_ends equals [|2025-12-31|; |2026-12-31|]
  definition result.no_lower_taxation_evidence equals [
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2026-12-31|
      -- quota_under_preceding_apartados: $250.00
      -- quota_under_accounting_record: $250.00
    };
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2026-12-31|
      -- quota_under_preceding_apartados: $250.00
      -- quota_under_accounting_record: $250.00
    }]
  assertion result.outcome.outcome_status = Lis_taxable_base.LisAccountingImputationStatus.ImputationEvidenceIncomplete
  assertion result.outcome.determination = Absent
```

### C8 — evidencia de un período no afectado: cambia el resultado (hallazgo A-3)

Los dos períodos afectados están cubiertos con cuotas iguales, así que la excepción debería operar y el
gasto deducirse en el período del registro contable. La lista trae además una comparación de |2027-12-31|
—un período que la excepción no alcanza— con cuota inferior: el módulo la usa y rechaza la excepción, lo
que mueve la deducción del gasto al período del devengo. Se aserta el comportamiento observado; el
contrato no prohíbe esas filas sobrantes y el art. 11.3.1.º ¶2 compara las liquidaciones de los períodos
afectados.

```catala
#[test]
declaration scope Test_Audit_IS07_C8_Evidencia_De_Periodo_No_Afectado:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Audit_IS07_C8_Evidencia_De_Periodo_No_Afectado:
  definition result.item_is_expense equals true
  definition result.item_amount equals $1,000.00
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2025-06-30|
  definition result.accounting_record_date equals |2026-03-01|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.affected_period_ends equals [|2025-12-31|; |2026-12-31|]
  definition result.no_lower_taxation_evidence equals [
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2025-12-31|
      -- quota_under_preceding_apartados: $200.00
      -- quota_under_accounting_record: $200.00
    };
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2026-12-31|
      -- quota_under_preceding_apartados: $250.00
      -- quota_under_accounting_record: $250.00
    };
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2027-12-31|
      -- quota_under_preceding_apartados: $300.00
      -- quota_under_accounting_record: $10.00
    }]
  assertion result.outcome.outcome_status = Lis_taxable_base.LisAccountingImputationStatus.ImputationDetermined
  assertion result.outcome.lower_taxation_proof = Lis_taxable_base.LisLowerTaxationProof.ProvenLowerTaxation
  assertion result.outcome.determination = Present content Lis_taxable_base.LisAccountingImputationDetermination {
    -- deductible_expense: $0.00
    -- integrable_income: $0.00
    -- imputation_outcome: ImputedInAnotherPeriod
    -- exception_status: AccountingRecordExceptionRejectedLowerTaxation }
```

### C9 — gasto no registrado contablemente (art. 11.3.1.º ¶1)

```catala
#[test]
declaration scope Test_Audit_IS07_C9_Gasto_No_Registrado:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Audit_IS07_C9_Gasto_No_Registrado:
  definition result.item_is_expense equals true
  definition result.item_amount equals $1,000.00
  definition result.accounting_record equals NotRecordedInAccounts
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.accounting_record_date equals |2026-06-30|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.affected_period_ends equals [|2026-12-31|]
  definition result.no_lower_taxation_evidence equals []
  assertion result.outcome.outcome_status = Lis_taxable_base.LisAccountingImputationStatus.ImputationDetermined
  assertion result.outcome.determination = Present content Lis_taxable_base.LisAccountingImputationDetermination {
    -- deductible_expense: $0.00
    -- integrable_income: $0.00
    -- imputation_outcome: ExpenseNotDeductible
    -- exception_status: AccountingRecordExceptionNotApplicable }
```

### C10 — cuenta de reservas sin norma legal o reglamentaria que la ampare (gasto)

```catala
#[test]
declaration scope Test_Audit_IS07_C10_Reservas_Sin_Norma:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Audit_IS07_C10_Reservas_Sin_Norma:
  definition result.item_is_expense equals true
  definition result.item_amount equals $800.00
  definition result.accounting_record equals ReserveAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.accounting_record_date equals |2026-06-30|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.affected_period_ends equals [|2026-12-31|]
  definition result.no_lower_taxation_evidence equals []
  assertion result.outcome.determination = Present content Lis_taxable_base.LisAccountingImputationDetermination {
    -- deductible_expense: $0.00
    -- integrable_income: $0.00
    -- imputation_outcome: ExpenseNotDeductible
    -- exception_status: AccountingRecordExceptionNotApplicable }
```

### C11 — cuenta de reservas amparada por norma: el registro contable es efectivo

```catala
#[test]
declaration scope Test_Audit_IS07_C11_Reservas_Con_Norma:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Audit_IS07_C11_Reservas_Con_Norma:
  definition result.item_is_expense equals true
  definition result.item_amount equals $800.00
  definition result.accounting_record equals ReserveAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals true
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.accounting_record_date equals |2026-06-30|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.affected_period_ends equals [|2026-12-31|]
  definition result.no_lower_taxation_evidence equals []
  assertion result.outcome.determination = Present content Lis_taxable_base.LisAccountingImputationDetermination {
    -- deductible_expense: $800.00
    -- integrable_income: $0.00
    -- imputation_outcome: ImputedInPeriodByAccrual
    -- exception_status: AccountingRecordExceptionNotApplicable }
```

### C12 — elemento amortizable libremente o de forma acelerada sin registro contable

Art. 11.3.1.º ¶1: la excepción a la exigencia de registro alcanza a los elementos que puedan amortizarse
libremente o de forma acelerada, así que el gasto devengado en el período se deduce.

```catala
#[test]
declaration scope Test_Audit_IS07_C12_Amortizable_Libre:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Audit_IS07_C12_Amortizable_Libre:
  definition result.item_is_expense equals true
  definition result.item_amount equals $1,200.00
  definition result.accounting_record equals NotRecordedInAccounts
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals true
  definition result.accrual_date equals |2026-06-30|
  definition result.accounting_record_date equals |2026-06-30|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.affected_period_ends equals [|2026-12-31|]
  definition result.no_lower_taxation_evidence equals []
  assertion result.outcome.determination = Present content Lis_taxable_base.LisAccountingImputationDetermination {
    -- deductible_expense: $1,200.00
    -- integrable_income: $0.00
    -- imputation_outcome: ImputedInPeriodByAccrual
    -- exception_status: AccountingRecordExceptionNotApplicable }
```

### C13 — cierres incoherentes con excepción material y evidencia incompleta a la vez

Sin período que calificar, la incoherencia se declara antes que la falta de prueba.

```catala
#[test]
declaration scope Test_Audit_IS07_C13_Cierres_Incoherentes:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Audit_IS07_C13_Cierres_Incoherentes:
  definition result.item_is_expense equals true
  definition result.item_amount equals $1,000.00
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2025-06-30|
  definition result.accounting_record_date equals |2026-03-01|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2026-12-31|
  definition result.affected_period_ends equals [|2025-12-31|; |2026-12-31|]
  definition result.no_lower_taxation_evidence equals []
  assertion result.outcome.outcome_status = Lis_taxable_base.LisAccountingImputationStatus.ImputationDatesIncoherent
  assertion result.outcome.determination = Absent
```

### C14 — devengo y registro **los dos fuera** del período calculado, en el mismo período anterior

Gasto de $1,000.00 devengado el |2024-11-15| y registrado en pérdidas y ganancias el |2024-12-20|. Los
dos caen en el período que cierra en |2024-12-31|, que no es este: el art. 11.3.1.º ¶2 no aplica (mismo
período impositivo) y la calificación del derecho es `ImputedInAnotherPeriod` con $0.00 en este período.
El módulo solo conoce los cierres |2025-12-31| y |2026-12-31|, compara las dos fechas y declara material
la excepción: con una sola lista de períodos no puede completarse la prueba —el período repetido rompe
la unicidad— y el estado es `ImputationEvidenceIncomplete` con `determination` `Absent`.

Se aserta el comportamiento contractual actual, no el derecho: la duda queda preservada y el consumidor
no puede leer un $0.00 donde el módulo dice `Absent`.

```catala
#[test]
declaration scope Test_Audit_IS07_C14_Dos_Fechas_Fuera_Mismo_Periodo:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Audit_IS07_C14_Dos_Fechas_Fuera_Mismo_Periodo:
  definition result.item_is_expense equals true
  definition result.item_amount equals $1,000.00
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2024-11-15|
  definition result.accounting_record_date equals |2024-12-20|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.affected_period_ends equals [|2024-12-31|]
  definition result.no_lower_taxation_evidence equals []
  assertion result.outcome.outcome_status = Lis_taxable_base.LisAccountingImputationStatus.ImputationEvidenceIncomplete
  assertion result.outcome.determination = Absent
```

### C15 — el mismo par con el período anterior declarado dos veces: sigue sin determinarse

```catala
#[test]
declaration scope Test_Audit_IS07_C15_Dos_Fechas_Fuera_Periodo_Repetido:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Audit_IS07_C15_Dos_Fechas_Fuera_Periodo_Repetido:
  definition result.item_is_expense equals true
  definition result.item_amount equals $1,000.00
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2024-11-15|
  definition result.accounting_record_date equals |2024-12-20|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.affected_period_ends equals [|2024-12-31|; |2024-12-31|]
  definition result.no_lower_taxation_evidence equals [
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2024-12-31|
      -- quota_under_preceding_apartados: $200.00
      -- quota_under_accounting_record: $200.00
    };
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2024-12-31|
      -- quota_under_preceding_apartados: $200.00
      -- quota_under_accounting_record: $200.00
    }]
  assertion result.outcome.outcome_status = Lis_taxable_base.LisAccountingImputationStatus.ImputationEvidenceIncomplete
  assertion result.outcome.determination = Absent
```

### C16 — el mismo par con dos períodos distintos: determina y etiqueta la excepción como aplicada

Para salir de `Absent` el llamador tiene que declarar dos períodos distintos. El importe no cambia
($0.00 en este período, porque el ítem se imputa en otro), pero la etiqueta sí:
`AccountingRecordExceptionApplied` afirma que operó la excepción del ¶2 cuando en realidad no había dos
períodos. Se aserta lo observado.

```catala
#[test]
declaration scope Test_Audit_IS07_C16_Dos_Fechas_Fuera_Dos_Periodos:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Audit_IS07_C16_Dos_Fechas_Fuera_Dos_Periodos:
  definition result.item_is_expense equals true
  definition result.item_amount equals $1,000.00
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2024-11-15|
  definition result.accounting_record_date equals |2024-12-20|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.affected_period_ends equals [|2024-12-31|; |2023-12-31|]
  definition result.no_lower_taxation_evidence equals [
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2024-12-31|
      -- quota_under_preceding_apartados: $200.00
      -- quota_under_accounting_record: $200.00
    };
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2023-12-31|
      -- quota_under_preceding_apartados: $180.00
      -- quota_under_accounting_record: $180.00
    }]
  assertion result.outcome.outcome_status = Lis_taxable_base.LisAccountingImputationStatus.ImputationDetermined
  assertion result.outcome.determination = Present content Lis_taxable_base.LisAccountingImputationDetermination {
    -- deductible_expense: $0.00
    -- integrable_income: $0.00
    -- imputation_outcome: ImputedInAnotherPeriod
    -- exception_status: AccountingRecordExceptionApplied }
```

### C17 — ingreso con las dos fechas fuera y registro anterior al devengo, en el mismo período anterior

Ingreso de $500.00 devengado el |2024-12-15| y registrado el |2024-11-20|: el mismo período, la misma
indeterminación.

```catala
#[test]
declaration scope Test_Audit_IS07_C17_Ingreso_Dos_Fechas_Fuera:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Audit_IS07_C17_Ingreso_Dos_Fechas_Fuera:
  definition result.item_is_expense equals false
  definition result.item_amount equals $500.00
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2024-12-15|
  definition result.accounting_record_date equals |2024-11-20|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.affected_period_ends equals [|2024-12-31|]
  definition result.no_lower_taxation_evidence equals []
  assertion result.outcome.outcome_status = Lis_taxable_base.LisAccountingImputationStatus.ImputationEvidenceIncomplete
  assertion result.outcome.determination = Absent
```

### C18 — frontera del intervalo: devengo el último día del período anterior

En `(previous_period_end_date, period_end_date]` el |2025-12-31| pertenece al período anterior y el
|2026-01-01| al que se calcula. Gasto devengado el |2025-12-31| y registrado el |2026-01-01|, con la
prueba completa de los dos períodos: la excepción opera y el gasto se imputa en el período del registro.

```catala
#[test]
declaration scope Test_Audit_IS07_C18_Frontera_Del_Intervalo:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Audit_IS07_C18_Frontera_Del_Intervalo:
  definition result.item_is_expense equals true
  definition result.item_amount equals $1,000.00
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2025-12-31|
  definition result.accounting_record_date equals |2026-01-01|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.affected_period_ends equals [|2025-12-31|; |2026-12-31|]
  definition result.no_lower_taxation_evidence equals [
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2025-12-31|
      -- quota_under_preceding_apartados: $200.00
      -- quota_under_accounting_record: $200.00
    };
    Lis_taxable_base.LisLowerTaxationComparison {
      -- evidence_period_end: |2026-12-31|
      -- quota_under_preceding_apartados: $250.00
      -- quota_under_accounting_record: $250.00
    }]
  assertion result.outcome.determination = Present content Lis_taxable_base.LisAccountingImputationDetermination {
    -- deductible_expense: $1,000.00
    -- integrable_income: $0.00
    -- imputation_outcome: ImputedInPeriodByAccountingRecord
    -- exception_status: AccountingRecordExceptionApplied }
```

### C19 — devengo y registro el último día del período que se calcula

```catala
#[test]
declaration scope Test_Audit_IS07_C19_Ultimo_Dia_Del_Periodo:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Audit_IS07_C19_Ultimo_Dia_Del_Periodo:
  definition result.item_is_expense equals true
  definition result.item_amount equals $1,000.00
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2026-12-31|
  definition result.accounting_record_date equals |2026-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.affected_period_ends equals [|2026-12-31|]
  definition result.no_lower_taxation_evidence equals []
  assertion result.outcome.determination = Present content Lis_taxable_base.LisAccountingImputationDetermination {
    -- deductible_expense: $1,000.00
    -- integrable_income: $0.00
    -- imputation_outcome: ImputedInPeriodByAccrual
    -- exception_status: AccountingRecordExceptionNotApplicable }
```

### C20 — importe de un céntimo con la calificación de gasto deducible

```catala
#[test]
declaration scope Test_Audit_IS07_C20_Un_Centimo:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Audit_IS07_C20_Un_Centimo:
  definition result.item_is_expense equals true
  definition result.item_amount equals $0.01
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.accounting_record_date equals |2026-06-30|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.affected_period_ends equals [|2026-12-31|]
  definition result.no_lower_taxation_evidence equals []
  assertion result.outcome.determination = Present content Lis_taxable_base.LisAccountingImputationDetermination {
    -- deductible_expense: $0.01
    -- integrable_income: $0.00
    -- imputation_outcome: ImputedInPeriodByAccrual
    -- exception_status: AccountingRecordExceptionNotApplicable }
```
