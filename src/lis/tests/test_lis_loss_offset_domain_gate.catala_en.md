> Using Lis_loss_offset_domain_gate
> Using Lis_loss_offset

# Tests (Coder) — Guarda del dominio determinista del art. 26: un saldo, compensación nula o total, o reparto acreditado

Cubre el `scope` `LisLossOffsetDomainGate` con casos calculados a mano desde el texto fijado del art. 26 de la
LIS (`sources/lis_27_2014/2026/BOE-A-2014-12328.md`, líneas 1478-1512), del ADR 025 §2 y del ADR 060 §5.

El límite aplicable del art. 26.1 es `max(70 % de la base previa positiva, millón prorrateado)` y el importe
compensado es `min(saldo total, base previa positiva, límite aplicable)`: la aritmética de cada caso se escribe
al lado de su resultado, no se copia de una ejecución.

Fronteras probadas:

| Frontera | Precepto | Casos |
| :--- | :--- | :--- |
| Sin bases negativas acreditadas | art. 26.1 | `BIN_Vacia` y `Sin_Renta_Positiva`: `$0.00` compensado y saldos de entrada, sin bloquear |
| Compensación total | art. 26.1 | `Dos_Ejercicios_Total`: saldos a cero con cualquier orden |
| Compensación parcial con varios ejercicios | art. 26.1 y D-14 | `Dos_Ejercicios_Parcial_Sin_Reparto` (sin cifra) y `..._Reparto_Acreditado` (con cifra) |
| `$0` y `$0.01` | ADR 003 §4.1 | saldo nulo, `Tres_Centimos` y `Un_Saldo_Parcial` |
| `negative_money` | ADR 003 §4.1 | `Saldo_Negativo` y `Reparto_Excede_Saldo` |
| `empty_and_singleton_list` | ADR 003 §4.1 | `BIN_Vacia` y `Un_Saldo_Total` |
| Contraejemplo de la prorrata (D-14) | ADR 059 §3 | `Contraejemplo_Prorrata_Absent`: rechazo, no evidencia de una lectura |
| Ejercicio de generación repetido | art. 26.1 y 26.5; D-14 | `Ejercicio_Repetido_Reparto_Acreditado_Absent` (rechazo aunque el reparto cubra el año una sola vez) frente a `..._Compensacion_Nula` y `..._Compensacion_Total` (publican) |
| Saldo negativo con reparto acreditado | art. 26.5 | `Saldo_Negativo_Reparto_Acreditado_Absent`: el reparto no amnistía la entrada negativa |

## 1. Casos deterministas

### `Test_W4IS05GATE_BIN_Vacia`

Sin bases negativas pendientes y con `$500,000.00` de base previa: no hay nada que compensar (el mínimo es
`$0.00`), el límite del 70 por ciento procede y el saldo que queda es la lista vacía. El caso ordinario **no
se bloquea**: no se exige acreditar una base negativa que no existe (ADR 060 §6).

```catala
#[test]
declaration scope Test_W4IS05GATE_BIN_Vacia:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05GATE_BIN_Vacia:
  definition result.prior_taxable_base equals $500,000.00
  definition result.pending_negative_bases equals []
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.per_year_applied equals []
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.NotAccredited
  assertion result.outcome = Present content (Lis_loss_offset_domain_gate.LisLossOffsetDomainGateAmounts {
    -- offset_limit_applies: true
    -- applied_loss_offset: $0.00
    -- remaining_negative_bases: [] })
```

### `Test_W4IS05GATE_Sin_Renta_Positiva`

Base previa de `-$100,000.00` y un saldo de `$50,000.00`: el art. 26.1 compensa con «las rentas positivas», no
hay renta positiva y el importe compensado es `$0.00`. El saldo queda intacto y no se bloquea.

```catala
#[test]
declaration scope Test_W4IS05GATE_Sin_Renta_Positiva:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05GATE_Sin_Renta_Positiva:
  definition result.prior_taxable_base equals -$100,000.00
  definition result.pending_negative_bases equals
    [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $50,000.00 }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.per_year_applied equals []
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.NotAccredited
  assertion result.outcome = Present content (Lis_loss_offset_domain_gate.LisLossOffsetDomainGateAmounts {
    -- offset_limit_applies: true
    -- applied_loss_offset: $0.00
    -- remaining_negative_bases:
      [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $50,000.00 }] })
```

### `Test_W4IS05GATE_Un_Saldo_Total`

Un único saldo de `$100,000.00` con `$500,000.00` de base previa: el límite aplicable es
`max(70 % × 500.000,00 = 350.000,00; 1.000.000,00) = 1.000.000,00`, y el mínimo con la base y el saldo es
`$100,000.00`. Compensación total: el saldo queda a `$0.00`.

```catala
#[test]
declaration scope Test_W4IS05GATE_Un_Saldo_Total:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05GATE_Un_Saldo_Total:
  definition result.prior_taxable_base equals $500,000.00
  definition result.pending_negative_bases equals
    [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $100,000.00 }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.per_year_applied equals []
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.NotAccredited
  assertion result.outcome = Present content (Lis_loss_offset_domain_gate.LisLossOffsetDomainGateAmounts {
    -- offset_limit_applies: true
    -- applied_loss_offset: $100,000.00
    -- remaining_negative_bases:
      [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $0.00 }] })
```

### `Test_W4IS05GATE_Un_Saldo_Parcial`

Un saldo de `$5,000,000.00` con `$500,000.00` de base previa: el importe compensado no puede pasar de la base
previa, así que es `$500,000.00` y quedan `5.000.000,00 − 500.000,00 = 4.500.000,00`. Con un solo saldo el
orden no tiene alternativa y el resultado es determinista.

```catala
#[test]
declaration scope Test_W4IS05GATE_Un_Saldo_Parcial:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05GATE_Un_Saldo_Parcial:
  definition result.prior_taxable_base equals $500,000.00
  definition result.pending_negative_bases equals
    [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $5,000,000.00 }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.per_year_applied equals []
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.NotAccredited
  assertion result.outcome = Present content (Lis_loss_offset_domain_gate.LisLossOffsetDomainGateAmounts {
    -- offset_limit_applies: true
    -- applied_loss_offset: $500,000.00
    -- remaining_negative_bases:
      [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $4,500,000.00 }] })
```

### `Test_W4IS05GATE_Dos_Ejercicios_Total`

Dos saldos, `$100,000.00` de 2020 y `$200,000.00` de 2021, con `$1,000,000.00` de base previa. El límite
aplicable es `max(700.000,00; 1.000.000,00) = 1.000.000,00`, el mínimo con la base y el saldo total
`$300,000.00` es `$300,000.00`: compensación **total**, así que cada ejercicio queda a `$0.00` con cualquier
orden o prorrata. Es el caso determinista que la r1 de la guarda bloqueaba de más (ADR 060 §5).

```catala
#[test]
declaration scope Test_W4IS05GATE_Dos_Ejercicios_Total:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05GATE_Dos_Ejercicios_Total:
  definition result.prior_taxable_base equals $1,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $100,000.00 };
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2021 -- pending_amount: $200,000.00 }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.per_year_applied equals []
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.NotAccredited
  assertion result.outcome = Present content (Lis_loss_offset_domain_gate.LisLossOffsetDomainGateAmounts {
    -- offset_limit_applies: true
    -- applied_loss_offset: $300,000.00
    -- remaining_negative_bases: [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $0.00 };
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2021 -- pending_amount: $0.00 }] })
```

### `Test_W4IS05GATE_Extincion_Sin_Limite`

Extinción de la entidad: el art. 26.1, párrafo cuarto, levanta los dos techos y el límite aplicable es la base
previa positiva. Con `$500,000.00` de base y un saldo de `$400,000.00` se compensa todo; `offset_limit_applies`
es `false` y la guarda lo publica tal como lo da el módulo.

```catala
#[test]
declaration scope Test_W4IS05GATE_Extincion_Sin_Limite:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05GATE_Extincion_Sin_Limite:
  definition result.prior_taxable_base equals $500,000.00
  definition result.pending_negative_bases equals
    [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $400,000.00 }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals true
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.per_year_applied equals []
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.NotAccredited
  assertion result.outcome = Present content (Lis_loss_offset_domain_gate.LisLossOffsetDomainGateAmounts {
    -- offset_limit_applies: false
    -- applied_loss_offset: $400,000.00
    -- remaining_negative_bases:
      [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $0.00 }] })
```

## 2. Casos que el dominio determinista no cubre

### `Test_W4IS05GATE_Dos_Ejercicios_Parcial_Sin_Reparto`

Dos ejercicios distintos, `$300,000.00` y `$300,000.00`, con `$400,000.00` de base previa: el límite aplicable
es `max(280.000,00; 1.000.000,00) = 1.000.000,00` y se compensan `$400,000.00` de `$600,000.00`. Imputar
primero la base más antigua deja `$0.00`/`$200,000.00`; imputar en otro orden deja el reparto al revés. La
unicidad de ejercicio no basta: **sin reparto acreditado no hay cifra** (ADR 060 §5).

```catala
#[test]
declaration scope Test_W4IS05GATE_Dos_Ejercicios_Parcial_Sin_Reparto:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05GATE_Dos_Ejercicios_Parcial_Sin_Reparto:
  definition result.prior_taxable_base equals $400,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $300,000.00 };
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2021 -- pending_amount: $300,000.00 }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.per_year_applied equals []
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.NotAccredited
  assertion result.outcome = Absent
```

### `Test_W4IS05GATE_Dos_Ejercicios_Parcial_Reparto_Acreditado`

El mismo caso con el reparto que el llamador acredita: `$300,000.00` a 2020 (su saldo entero) y `$100,000.00`
a 2021. El reparto cubre cada ejercicio una vez y suma `$400,000.00`, el importe compensado. Quedan
`0,00` en 2020 y `300.000,00 − 100.000,00 = 200.000,00` en 2021.

```catala
#[test]
declaration scope Test_W4IS05GATE_Dos_Ejercicios_Parcial_Reparto_Acreditado:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05GATE_Dos_Ejercicios_Parcial_Reparto_Acreditado:
  definition result.prior_taxable_base equals $400,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $300,000.00 };
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2021 -- pending_amount: $300,000.00 }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.per_year_applied equals [
    Lis_loss_offset_domain_gate.LisLossOffsetYearAllocation { -- generation_tax_year: 2020 -- applied_amount: $300,000.00 };
    Lis_loss_offset_domain_gate.LisLossOffsetYearAllocation { -- generation_tax_year: 2021 -- applied_amount: $100,000.00 }]
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.Accredited
  assertion result.outcome = Present content (Lis_loss_offset_domain_gate.LisLossOffsetDomainGateAmounts {
    -- offset_limit_applies: true
    -- applied_loss_offset: $400,000.00
    -- remaining_negative_bases: [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $0.00 };
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2021 -- pending_amount: $200,000.00 }] })
```

### `Test_W4IS05GATE_Reparto_No_Suma`

El reparto acreditado suma `200.000,00` y el importe compensado es `400.000,00`: no es el reparto de esa
compensación y no se publica cifra.

```catala
#[test]
declaration scope Test_W4IS05GATE_Reparto_No_Suma:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05GATE_Reparto_No_Suma:
  definition result.prior_taxable_base equals $400,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $300,000.00 };
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2021 -- pending_amount: $300,000.00 }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.per_year_applied equals [
    Lis_loss_offset_domain_gate.LisLossOffsetYearAllocation { -- generation_tax_year: 2020 -- applied_amount: $100,000.00 };
    Lis_loss_offset_domain_gate.LisLossOffsetYearAllocation { -- generation_tax_year: 2021 -- applied_amount: $100,000.00 }]
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.Accredited
  assertion result.outcome = Absent
```

### `Test_W4IS05GATE_Reparto_Incompleto`

El reparto acreditado solo cubre 2020 (`$400,000.00`, que suma el importe compensado) y deja 2021 sin
imputación: no se puede saber qué queda en 2021 y no se publica cifra.

```catala
#[test]
declaration scope Test_W4IS05GATE_Reparto_Incompleto:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05GATE_Reparto_Incompleto:
  definition result.prior_taxable_base equals $400,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $300,000.00 };
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2021 -- pending_amount: $300,000.00 }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.per_year_applied equals
    [Lis_loss_offset_domain_gate.LisLossOffsetYearAllocation { -- generation_tax_year: 2020 -- applied_amount: $400,000.00 }]
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.Accredited
  assertion result.outcome = Absent
```

### `Test_W4IS05GATE_Reparto_Excede_Saldo`

El reparto imputa `$400,000.00` a 2020, cuyo saldo es `$300,000.00`: el exceso no cabe en el ejercicio y el
reparto no es un reparto de ese saldo.

```catala
#[test]
declaration scope Test_W4IS05GATE_Reparto_Excede_Saldo:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05GATE_Reparto_Excede_Saldo:
  definition result.prior_taxable_base equals $400,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $300,000.00 };
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2021 -- pending_amount: $300,000.00 }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.per_year_applied equals [
    Lis_loss_offset_domain_gate.LisLossOffsetYearAllocation { -- generation_tax_year: 2020 -- applied_amount: $400,000.00 };
    Lis_loss_offset_domain_gate.LisLossOffsetYearAllocation { -- generation_tax_year: 2021 -- applied_amount: $0.00 }]
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.Accredited
  assertion result.outcome = Absent
```

### `Test_W4IS05GATE_Reparto_Anio_Ajeno`

El reparto suma el importe compensado y cubre los dos ejercicios de la lista, pero cuela `$1.00` a 2019, que no
tiene saldo en la lista: el importe no cabe en un saldo de `$0.00` y el reparto no se publica.

```catala
#[test]
declaration scope Test_W4IS05GATE_Reparto_Anio_Ajeno:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05GATE_Reparto_Anio_Ajeno:
  definition result.prior_taxable_base equals $400,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $300,000.00 };
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2021 -- pending_amount: $300,000.00 }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.per_year_applied equals [
    Lis_loss_offset_domain_gate.LisLossOffsetYearAllocation { -- generation_tax_year: 2019 -- applied_amount: $1.00 };
    Lis_loss_offset_domain_gate.LisLossOffsetYearAllocation { -- generation_tax_year: 2020 -- applied_amount: $299,000.00 };
    Lis_loss_offset_domain_gate.LisLossOffsetYearAllocation { -- generation_tax_year: 2021 -- applied_amount: $100,000.00 }]
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.Accredited
  assertion result.outcome = Absent
```

### `Test_W4IS05GATE_Reparto_Desconocido`

El reparto es el correcto pero el llamador lo declara `Unknown`: el estado no es `Accredited` y no hay cifra.
La guarda no adivina el estado que el llamador no declara.

```catala
#[test]
declaration scope Test_W4IS05GATE_Reparto_Desconocido:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05GATE_Reparto_Desconocido:
  definition result.prior_taxable_base equals $400,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $300,000.00 };
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2021 -- pending_amount: $300,000.00 }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.per_year_applied equals [
    Lis_loss_offset_domain_gate.LisLossOffsetYearAllocation { -- generation_tax_year: 2020 -- applied_amount: $300,000.00 };
    Lis_loss_offset_domain_gate.LisLossOffsetYearAllocation { -- generation_tax_year: 2021 -- applied_amount: $100,000.00 }]
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.Unknown
  assertion result.outcome = Absent
```

## 3. Rechazos de entrada y contraejemplo de la prorrata

### `Test_W4IS05GATE_Saldo_Negativo_Absent`

Un saldo de `-$100.00` no es un «saldo pendiente de compensación»: la lista queda fuera de dominio y no se
publica ni siquiera el `$0.00` compensado que el módulo calcularía acotando el saldo.

```catala
#[test]
declaration scope Test_W4IS05GATE_Saldo_Negativo_Absent:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05GATE_Saldo_Negativo_Absent:
  definition result.prior_taxable_base equals $500,000.00
  definition result.pending_negative_bases equals
    [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: -$100.00 }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.per_year_applied equals []
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.NotAccredited
  assertion result.outcome = Absent
```

### `Test_W4IS05GATE_Ejercicio_Repetido_Parcial_Absent`

Dos entradas del mismo ejercicio (`$100.00` y `$50.00`) con `$100.00` de base previa: se compensan `$100.00`
de `$150.00` y el reparto dentro del ejercicio no está arbitrado. Sin reparto acreditado no hay cifra.

```catala
#[test]
declaration scope Test_W4IS05GATE_Ejercicio_Repetido_Parcial_Absent:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05GATE_Ejercicio_Repetido_Parcial_Absent:
  definition result.prior_taxable_base equals $100.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $100.00 };
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $50.00 }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.per_year_applied equals []
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.NotAccredited
  assertion result.outcome = Absent
```

### `Test_W4IS05GATE_Contraejemplo_Prorrata_Absent`

El contraejemplo de la duda D-14 (ADR 059 §3): dos bases de `$400,000.00` del mismo ejercicio y `$400,000.00`
compensados con una base previa de `$400,000.00`. La prorrata por importe deja `$200,000.00`/`$200,000.00` y
el reparto por orden deja `$0.00`/`$400,000.00`: las dos conservan la suma y solo una puede ser la lectura del
texto. La guarda **no elige**: el caso es un rechazo, no la evidencia de ninguna de las dos lecturas, y la duda
sigue con severidad `alta` (ADR 060 §5).

```catala
#[test]
declaration scope Test_W4IS05GATE_Contraejemplo_Prorrata_Absent:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05GATE_Contraejemplo_Prorrata_Absent:
  definition result.prior_taxable_base equals $400,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $400,000.00 };
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $400,000.00 }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.per_year_applied equals []
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.NotAccredited
  assertion result.outcome = Absent
```

### `Test_W4IS05GATE_Tres_Centimos_Absent`

El segundo contraejemplo de la D-14: tres bases de un céntimo del mismo ejercicio y dos céntimos compensados
(la base previa de `$0.02` acota el importe). La prorrata redondea cada entrada a `$0.00` y el reparto por
orden concentra el céntimo en la última: sin reparto acreditado no hay cifra.

```catala
#[test]
declaration scope Test_W4IS05GATE_Tres_Centimos_Absent:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05GATE_Tres_Centimos_Absent:
  definition result.prior_taxable_base equals $0.02
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $0.01 };
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $0.01 };
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $0.01 }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.per_year_applied equals []
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.NotAccredited
  assertion result.outcome = Absent
```

## 4. Ejercicio de generación repetido con saldo parcial (corrección de la revisión de la PR #83)

El caso que la revisión de la PR #83 señala: dos entradas del **mismo** ejercicio de generación con una
compensación parcial y un reparto acreditado que cubre ese año **una sola vez**. Las validaciones del reparto
—cubre cada ejercicio una vez, suma el importe compensado, no excede el saldo del ejercicio— se cumplen, pero
el reparto del año entre sus dos entradas no está en el art. 26.1 («podrán ser compensadas»): la prorrata deja
`$200,000.00`/`$200,000.00` y el orden deja `$0.00`/`$400,000.00`, y las dos conservan la suma. El reparto
acreditado es por ejercicio, no por entrada, así que **no** fija el saldo de cada entrada: el caso es un
rechazo. Los otros dos casos de la sección repiten el año pero no reparten nada entre sus entradas (compensación
nula) o lo reparten entero (compensación total), y esos sí son deterministas: la guarda no bloquea de más.

### `Test_W4IS05GATE_Ejercicio_Repetido_Reparto_Acreditado_Absent`

Dos bases de `$400,000.00` de 2020 (`$800,000.00` pendientes) con base previa de `$400,000.00`:
`setenta = 400.000,00 × 0,7 = $280,000.00`, `millón = $1,000,000.00`, `aplicable = $1,000,000.00`,
`compensado = min($800,000.00; $400,000.00; $1,000,000.00) = $400,000.00`, que es parcial respecto de
`$800,000.00`. El reparto acreditado imputa `$400,000.00` a 2020 — año que aparece dos veces en la lista de
saldos — y suma el importe compensado. Publicar `$0.00`/`$0.00` restaría `$400,000.00` dos veces y perdería
`$400,000.00` del saldo; publicar la prorrata elegiría una lectura que el art. 26 no fija. `Absent`.

```catala
#[test]
declaration scope Test_W4IS05GATE_Ejercicio_Repetido_Reparto_Acreditado_Absent:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05GATE_Ejercicio_Repetido_Reparto_Acreditado_Absent:
  definition result.prior_taxable_base equals $400,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $400,000.00 };
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $400,000.00 }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.per_year_applied equals [
    Lis_loss_offset_domain_gate.LisLossOffsetYearAllocation { -- generation_tax_year: 2020 -- applied_amount: $400,000.00 }]
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.Accredited
  assertion result.outcome = Absent
```

### `Test_W4IS05GATE_Ejercicio_Repetido_Compensacion_Nula`

Las mismas dos entradas de 2020 (`$100.00` y `$50.00`) sin renta positiva: `compensado = min($150,00; $0,00;
$1,000,000.00) = $0.00`. No hay reparto que hacer y los saldos vuelven tal como entraron, uno por entrada y sin
repartir nada entre ellas: el año repetido no estorba y el caso ordinario no se bloquea.

```catala
#[test]
declaration scope Test_W4IS05GATE_Ejercicio_Repetido_Compensacion_Nula:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05GATE_Ejercicio_Repetido_Compensacion_Nula:
  definition result.prior_taxable_base equals $0.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $100.00 };
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $50.00 }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.per_year_applied equals []
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.NotAccredited
  assertion result.outcome = Present content (Lis_loss_offset_domain_gate.LisLossOffsetDomainGateAmounts {
    -- offset_limit_applies: true
    -- applied_loss_offset: $0.00
    -- remaining_negative_bases: [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $100.00 };
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $50.00 }] })
```

### `Test_W4IS05GATE_Ejercicio_Repetido_Compensacion_Total`

Las dos entradas de 2020 (`$100.00` y `$50.00`) con base previa de `$10,000.00`: `setenta = $7,000.00`,
`millón = $1,000,000.00`, `compensado = min($150,00; $10.000,00; $1,000,000.00) = $150,00`, el saldo entero del
ejercicio. Queda `$0.00` en cada entrada sin repartir nada: compensación total, determinista, sin necesidad de
reparto acreditado.

```catala
#[test]
declaration scope Test_W4IS05GATE_Ejercicio_Repetido_Compensacion_Total:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05GATE_Ejercicio_Repetido_Compensacion_Total:
  definition result.prior_taxable_base equals $10,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $100.00 };
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $50.00 }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.per_year_applied equals []
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.NotAccredited
  assertion result.outcome = Present content (Lis_loss_offset_domain_gate.LisLossOffsetDomainGateAmounts {
    -- offset_limit_applies: true
    -- applied_loss_offset: $150.00
    -- remaining_negative_bases: [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $0.00 };
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $0.00 }] })
```

## 5. Saldo negativo de entrada con reparto acreditado

Un saldo de entrada negativo no es un «saldo pendiente de compensación» (art. 26.5) y la guarda no lo publica
(ADR 060 §5, caso `Saldo_Negativo_Absent`). La revisión de la PR #83 no lo señala, pero la caza adversarial de
esta misma rama encontró que el **reparto acreditado** se saltaba esa condición: validaba la cobertura por
ejercicio, la suma y el tope del ejercicio, y publicaba el negativo acotado a `$0.00`. Las validaciones se
exigen también aquí: el suelo de `$0.00` no convierte en cero un saldo que no existe.

### `Test_W4IS05GATE_Saldo_Negativo_Reparto_Acreditado_Absent`

Saldo de 2020 de `$400,000.00` y de 2021 de `-$50,000.00` con base previa de `$300,000.00`:
`setenta = $210,000.00`, `millón = $1,000,000.00`, `aplicable = $1,000,000.00`,
`compensado = min($400.000,00; $300.000,00; $1.000.000,00) = $300,000.00`. El reparto acreditado imputa
`$300,000.00` a 2020 y nada a 2021 — cubre cada ejercicio una vez, suma el importe compensado y no excede
ningún saldo —, y aun así el caso no se publica: la entrada de 2021 no es un saldo, y restarle su importe o
devolverlo como `$0.00` inventa una cifra. `Absent`.

```catala
#[test]
declaration scope Test_W4IS05GATE_Saldo_Negativo_Reparto_Acreditado_Absent:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05GATE_Saldo_Negativo_Reparto_Acreditado_Absent:
  definition result.prior_taxable_base equals $300,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $400,000.00 };
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2021 -- pending_amount: -$50,000.00 }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.per_year_applied equals [
    Lis_loss_offset_domain_gate.LisLossOffsetYearAllocation { -- generation_tax_year: 2020 -- applied_amount: $300,000.00 };
    Lis_loss_offset_domain_gate.LisLossOffsetYearAllocation { -- generation_tax_year: 2021 -- applied_amount: $0.00 }]
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.Accredited
  assertion result.outcome = Absent
```
