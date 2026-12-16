> Using Lis_loss_offset_domain_gate
> Using Lis_loss_offset

# Test (Oracle) — W4-IS-05-GATE Dominio de la compensación del art. 26: saldo por ejercicio y reparto acreditado

Casos del Oracle (rol 4 de `AGENTS.md`) calculados a mano desde el texto fijado del art. 26 de la LIS
(`sources/lis_27_2014/2026/BOE-A-2014-12328.md`, líneas 1478 a 1510: apartados 1 a 3 para el techo, el
apartado 4 para las bases no compensables y el apartado 5 para la prescripción que se cita y no se calcula)
y desde la `catala-metadata` congelada que el contrato fija para `Lis_loss_offset_domain_gate`. Este
fichero no se ha escrito mirando la implementación del Coder ni sus tests: cada esperado se reconstruye
desde el precepto y el contrato, y si un caso discrepa, el hallazgo se escala como duda del Oracle.

Cómo se calcula el importe compensado del art. 26 (valores que la guarda republica):

- `base_positiva = max($0, base previa)`.
- `tramo_quita = min(base_positiva, max($0, rentas de quitas y esperas))`.
- `setenta = (base_positiva − tramo_quita) × 70%`, con una sola conversión a `money`.
- `millon = $1,000,000.00 × min(1, max(0, días / 365))`, con una sola conversión a `money`.
- `limitación procede` = no extinción y no (entidad de nueva creación con ordinal menor o igual que 3).
- `aplicable` = si art. 26.4, `$0`; si extinción, `base_positiva`; si procede la limitación,
  `tramo_quita + max(setenta, millon)`; si no procede por el art. 26.3, `tramo_quita + millon`.
- `compensado = min(saldo pendiente total, base_positiva, aplicable)`, nunca negativo.

Dominio determinista de la guarda: ningún saldo negativo y (un solo saldo, o compensación nula de
`$0.00`, o compensación total igual al saldo pendiente total). Dentro de él, el reparto por ejercicio no
hace falta. Fuera de él solo se publica si `per_year_applied_accredited = Accredited`, la lista de saldos no
tiene ningún importe negativo ni ningún ejercicio de generación repetido (el reparto acredita importes por
ejercicio, no por entrada: con dos entradas de un año el reparto no dice cuánto va a cada una, ADR 060 §9), y
el reparto cubre cada ejercicio de la lista exactamente una vez, suma exactamente el importe compensado, no
es negativo y no excede el saldo de su ejercicio. En cualquier otro caso, `Absent`.

Saldo publicado, sin prorrata ni orden: compensación nula, el saldo de entrada; compensación total,
`$0.00` en cada entrada; un solo saldo, saldo menos compensado; reparto acreditado, saldo del ejercicio
menos importe imputado a ese ejercicio, con suelo en `$0.00`.

Forma de los cuatro puntos del umbral cuando el período dura menos de un año: `0`, `u - $0.01`, `u` y
`u + $0.01`, con `u` el millón prorrateado del art. 26.2.

## 1. Dominio determinista: la guarda publica sin reparto

### `Test_W4IS05ORACLE_Sin_Bases_Pendientes`

Lista de saldos vacía con base previa de `$100,000.00` y período de 365 días. Total pendiente `$0.00`,
luego la compensación es nula y el caso está en dominio: el art. 26 no tiene nada que compensar y el
techo del millón no habilita una compensación sin base negativa. `compensado = min($0.00; $100,000.00;
$1,000,000.00) = $0.00`; el saldo publicado es la lista vacía, no un saldo inventado.

```catala
#[test]
declaration scope Test_W4IS05ORACLE_Sin_Bases_Pendientes:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05ORACLE_Sin_Bases_Pendientes:
  definition result.prior_taxable_base equals $100,000.00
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
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.Unknown
  assertion result.outcome = Present content (Lis_loss_offset_domain_gate.LisLossOffsetDomainGateAmounts {
    -- offset_limit_applies: true
    -- applied_loss_offset: $0.00
    -- remaining_negative_bases: [] })
```

### `Test_W4IS05ORACLE_Un_Saldo_Total`

Un solo saldo de `$100,000.00` del ejercicio 2020 con base previa de `$200,000.00`: la guarda está en
dominio por las dos vías (un solo saldo y compensación total). `setenta = 200,000.00 × 0,7 =
$140,000.00`; `millon = $1,000,000.00`; techo `= max($140,000.00, $1,000,000.00) = $1,000,000.00`;
`aplicable = $0.00 + $1,000,000.00 = $1,000,000.00`; `compensado = min($100,000.00; $200,000.00;
$1,000,000.00) = $100,000.00`, que es el total pendiente: el saldo de 2020 queda en `$0.00`.
`offset_limit_applies` es `true` aunque el saldo quepa bajo el techo.

```catala
#[test]
declaration scope Test_W4IS05ORACLE_Un_Saldo_Total:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05ORACLE_Un_Saldo_Total:
  definition result.prior_taxable_base equals $200,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2020
      -- pending_amount: $100,000.00
    }]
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
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.Unknown
  assertion result.outcome = Present content (Lis_loss_offset_domain_gate.LisLossOffsetDomainGateAmounts {
    -- offset_limit_applies: true
    -- applied_loss_offset: $100,000.00
    -- remaining_negative_bases: [
      Lis_loss_offset.LisNegativeBaseCarryforward {
        -- generation_tax_year: 2020
        -- pending_amount: $0.00
      }] })
```

### `Test_W4IS05ORACLE_Un_Saldo_Parcial`

Un solo saldo de `$500,000.00` con base previa de `$200,000.00`. `setenta = $140,000.00`;
`millon = $1,000,000.00`; `aplicable = $1,000,000.00`; `compensado = min($500,000.00; $200,000.00;
$1,000,000.00) = $200,000.00`, que es la renta positiva del período: no se compensa más renta de la que
hay. Saldo publicado `$500,000.00 − $200,000.00 = $300,000.00`.

```catala
#[test]
declaration scope Test_W4IS05ORACLE_Un_Saldo_Parcial:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05ORACLE_Un_Saldo_Parcial:
  definition result.prior_taxable_base equals $200,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2020
      -- pending_amount: $500,000.00
    }]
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
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.Unknown
  assertion result.outcome = Present content (Lis_loss_offset_domain_gate.LisLossOffsetDomainGateAmounts {
    -- offset_limit_applies: true
    -- applied_loss_offset: $200,000.00
    -- remaining_negative_bases: [
      Lis_loss_offset.LisNegativeBaseCarryforward {
        -- generation_tax_year: 2020
        -- pending_amount: $300,000.00
      }] })
```

### `Test_W4IS05ORACLE_Compensacion_Nula_Sin_Renta`

Base previa de `$0.00` y saldo de `$150,000.00`. El art. 26.1 compensa con «las rentas positivas»: con
base `$0.00` no hay renta, `compensado = min($150,000.00; $0.00; $1,000,000.00) = $0.00`, aunque el techo
vale el millón entero. Compensación nula, luego el saldo publicado es el de entrada, `$150,000.00`.

```catala
#[test]
declaration scope Test_W4IS05ORACLE_Compensacion_Nula_Sin_Renta:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05ORACLE_Compensacion_Nula_Sin_Renta:
  definition result.prior_taxable_base equals $0.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2020
      -- pending_amount: $150,000.00
    }]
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
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.Unknown
  assertion result.outcome = Present content (Lis_loss_offset_domain_gate.LisLossOffsetDomainGateAmounts {
    -- offset_limit_applies: true
    -- applied_loss_offset: $0.00
    -- remaining_negative_bases: [
      Lis_loss_offset.LisNegativeBaseCarryforward {
        -- generation_tax_year: 2020
        -- pending_amount: $150,000.00
      }] })
```

### `Test_W4IS05ORACLE_Compensacion_Nula_Base_Negativa`

Base previa de `-$50,000.00` (`negative_money` en una magnitud de entrada, no en un saldo de bases) y
saldo de `$10,000.00`. `base_positiva = max($0.00, -$50,000.00) = $0.00` y
`compensado = min($10,000.00; $0.00; $1,000,000.00) = $0.00`. Compensación nula: el saldo se devuelve
intacto, `$10,000.00`.

```catala
#[test]
declaration scope Test_W4IS05ORACLE_Compensacion_Nula_Base_Negativa:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05ORACLE_Compensacion_Nula_Base_Negativa:
  definition result.prior_taxable_base equals -$50,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2020
      -- pending_amount: $10,000.00
    }]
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
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.Unknown
  assertion result.outcome = Present content (Lis_loss_offset_domain_gate.LisLossOffsetDomainGateAmounts {
    -- offset_limit_applies: true
    -- applied_loss_offset: $0.00
    -- remaining_negative_bases: [
      Lis_loss_offset.LisNegativeBaseCarryforward {
        -- generation_tax_year: 2020
        -- pending_amount: $10,000.00
      }] })
```

### `Test_W4IS05ORACLE_Total_Dos_Ejercicios`

Dos ejercicios, 2019 con `$100,000.00` y 2021 con `$200,000.00`, base previa de `$500,000.00`. Total
pendiente `$300,000.00`; `setenta = $350,000.00`; `millon = $1,000,000.00`; `aplicable = $1,000,000.00`;
`compensado = min($300,000.00; $500,000.00; $1,000,000.00) = $300,000.00`, que es el total pendiente.
Compensación total: las dos entradas salen en `$0.00` y no hace falta reparto acreditado, porque el
dominio determinista ya decide.

```catala
#[test]
declaration scope Test_W4IS05ORACLE_Total_Dos_Ejercicios:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05ORACLE_Total_Dos_Ejercicios:
  definition result.prior_taxable_base equals $500,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2019
      -- pending_amount: $100,000.00
    };
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2021
      -- pending_amount: $200,000.00
    }]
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
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.Unknown
  assertion result.outcome = Present content (Lis_loss_offset_domain_gate.LisLossOffsetDomainGateAmounts {
    -- offset_limit_applies: true
    -- applied_loss_offset: $300,000.00
    -- remaining_negative_bases: [
      Lis_loss_offset.LisNegativeBaseCarryforward {
        -- generation_tax_year: 2019
        -- pending_amount: $0.00
      };
      Lis_loss_offset.LisNegativeBaseCarryforward {
        -- generation_tax_year: 2021
        -- pending_amount: $0.00
      }] })
```

## 2. Fuera del dominio determinista: saldo negativo y reparto del art. 26.5

### `Test_W4IS05ORACLE_Saldo_Negativo_Centimo`

Un saldo de `-$0.01` no es una base imponible negativa pendiente: restaría del resto de los saldos y el
total pendiente dejaría de ser el saldo del contribuyente. Fuera de dominio y sin reparto acreditado:
`Absent`, aunque la compensación calculada fuese `$0.00`.

```catala
#[test]
declaration scope Test_W4IS05ORACLE_Saldo_Negativo_Centimo:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05ORACLE_Saldo_Negativo_Centimo:
  definition result.prior_taxable_base equals $100,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2020
      -- pending_amount: -$0.01
    }]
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
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.Unknown
  assertion result.outcome = Absent
```

### `Test_W4IS05ORACLE_Parcial_Dos_Ejercicios_Sin_Reparto`

2019 con `$500,000.00` y 2021 con `$400,000.00`, base previa de `$300,000.00`. Total pendiente
`$900,000.00`; `setenta = 300,000.00 × 0,7 = $210,000.00`; `millon = $1,000,000.00`;
`aplicable = max($210,000.00, $1,000,000.00) = $1,000,000.00`; `compensado = min($900,000.00; $300,000.00;
$1,000,000.00) = $300,000.00`. No es nula ni total y hay dos saldos: sin reparto acreditado la guarda no
puede decir qué ejercicio se consume, así que `Absent`.

```catala
#[test]
declaration scope Test_W4IS05ORACLE_Parcial_Dos_Ejercicios_Sin_Reparto:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05ORACLE_Parcial_Dos_Ejercicios_Sin_Reparto:
  definition result.prior_taxable_base equals $300,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2019
      -- pending_amount: $500,000.00
    };
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2021
      -- pending_amount: $400,000.00
    }]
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
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.Unknown
  assertion result.outcome = Absent
```

### `Test_W4IS05ORACLE_Parcial_Dos_Ejercicios_Con_Reparto`

Los mismos dos ejercicios y la misma base previa con reparto acreditado: `$200,000.00` a 2019 y
`$100,000.00` a 2021. La suma es `$200,000.00 + $100,000.00 = $300,000.00 = compensado`; cubre 2019 y 2021
una vez cada uno; ningún importe es negativo; `$200,000.00 ≤ $500,000.00` y `$100,000.00 ≤ $400,000.00`.
Saldo publicado: 2019 `$500,000.00 − $200,000.00 = $300,000.00` y 2021
`$400,000.00 − $100,000.00 = $300,000.00`.

```catala
#[test]
declaration scope Test_W4IS05ORACLE_Parcial_Dos_Ejercicios_Con_Reparto:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05ORACLE_Parcial_Dos_Ejercicios_Con_Reparto:
  definition result.prior_taxable_base equals $300,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2019
      -- pending_amount: $500,000.00
    };
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2021
      -- pending_amount: $400,000.00
    }]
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
    Lis_loss_offset_domain_gate.LisLossOffsetYearAllocation {
      -- generation_tax_year: 2019
      -- applied_amount: $200,000.00
    };
    Lis_loss_offset_domain_gate.LisLossOffsetYearAllocation {
      -- generation_tax_year: 2021
      -- applied_amount: $100,000.00
    }]
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.Accredited
  assertion result.outcome = Present content (Lis_loss_offset_domain_gate.LisLossOffsetDomainGateAmounts {
    -- offset_limit_applies: true
    -- applied_loss_offset: $300,000.00
    -- remaining_negative_bases: [
      Lis_loss_offset.LisNegativeBaseCarryforward {
        -- generation_tax_year: 2019
        -- pending_amount: $300,000.00
      };
      Lis_loss_offset.LisNegativeBaseCarryforward {
        -- generation_tax_year: 2021
        -- pending_amount: $300,000.00
      }] })
```

### `Test_W4IS05ORACLE_Reparto_No_Suma`

Mismo caso con reparto acreditado de `$200,000.00` y `$99,999.99`: la suma es `$299,999.99` y el importe
compensado `$300,000.00`, luego falta un céntimo. El reparto no suma exactamente lo compensado: `Absent`.

```catala
#[test]
declaration scope Test_W4IS05ORACLE_Reparto_No_Suma:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05ORACLE_Reparto_No_Suma:
  definition result.prior_taxable_base equals $300,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2019
      -- pending_amount: $500,000.00
    };
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2021
      -- pending_amount: $400,000.00
    }]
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
    Lis_loss_offset_domain_gate.LisLossOffsetYearAllocation {
      -- generation_tax_year: 2019
      -- applied_amount: $200,000.00
    };
    Lis_loss_offset_domain_gate.LisLossOffsetYearAllocation {
      -- generation_tax_year: 2021
      -- applied_amount: $99,999.99
    }]
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.Accredited
  assertion result.outcome = Absent
```

### `Test_W4IS05ORACLE_Reparto_No_Cubre_Ejercicio`

La suma cuadra (`$300,000.00`) pero el reparto solo imputa a 2019: el ejercicio 2021 queda sin cubrir y el
llamador no ha dicho qué pasa con su saldo. `Absent`.

```catala
#[test]
declaration scope Test_W4IS05ORACLE_Reparto_No_Cubre_Ejercicio:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05ORACLE_Reparto_No_Cubre_Ejercicio:
  definition result.prior_taxable_base equals $300,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2019
      -- pending_amount: $500,000.00
    };
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2021
      -- pending_amount: $400,000.00
    }]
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
    Lis_loss_offset_domain_gate.LisLossOffsetYearAllocation {
      -- generation_tax_year: 2019
      -- applied_amount: $300,000.00
    }]
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.Accredited
  assertion result.outcome = Absent
```

### `Test_W4IS05ORACLE_Reparto_Excede_Saldo_Ejercicio`

Dos saldos de `$250,000.00` (2019 y 2021) y base previa de `$300,000.00`: `setenta = 300,000.00 × 0,7 =
$210,000.00`; `aplicable = $1,000,000.00`; `compensado = min($500,000.00; $300,000.00; $1,000,000.00) =
$300,000.00`. El reparto suma `$300,000.00` y cubre los dos ejercicios, pero imputa a 2019
`$300,000.00 > $250,000.00`, más que su saldo: `Absent`.

```catala
#[test]
declaration scope Test_W4IS05ORACLE_Reparto_Excede_Saldo_Ejercicio:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05ORACLE_Reparto_Excede_Saldo_Ejercicio:
  definition result.prior_taxable_base equals $300,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2019
      -- pending_amount: $250,000.00
    };
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2021
      -- pending_amount: $250,000.00
    }]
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
    Lis_loss_offset_domain_gate.LisLossOffsetYearAllocation {
      -- generation_tax_year: 2019
      -- applied_amount: $300,000.00
    };
    Lis_loss_offset_domain_gate.LisLossOffsetYearAllocation {
      -- generation_tax_year: 2021
      -- applied_amount: $0.00
    }]
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.Accredited
  assertion result.outcome = Absent
```

### `Test_W4IS05ORACLE_Reparto_Ejercicio_Ajeno`

Los mismos saldos de `$250,000.00` y un reparto que suma `$300,000.00` y cubre 2019 y 2021, pero imputa
`$300,000.00` a 2018, un ejercicio que no tiene saldo pendiente en la lista. Un ejercicio ajeno no puede
consumir el saldo: `Absent`.

```catala
#[test]
declaration scope Test_W4IS05ORACLE_Reparto_Ejercicio_Ajeno:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05ORACLE_Reparto_Ejercicio_Ajeno:
  definition result.prior_taxable_base equals $300,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2019
      -- pending_amount: $250,000.00
    };
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2021
      -- pending_amount: $250,000.00
    }]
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
    Lis_loss_offset_domain_gate.LisLossOffsetYearAllocation {
      -- generation_tax_year: 2018
      -- applied_amount: $300,000.00
    };
    Lis_loss_offset_domain_gate.LisLossOffsetYearAllocation {
      -- generation_tax_year: 2019
      -- applied_amount: $0.00
    };
    Lis_loss_offset_domain_gate.LisLossOffsetYearAllocation {
      -- generation_tax_year: 2021
      -- applied_amount: $0.00
    }]
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.Accredited
  assertion result.outcome = Absent
```

### `Test_W4IS05ORACLE_Reparto_Ejercicio_Repetido`

Reparto de `$150,000.00` dos veces al mismo ejercicio 2019 y nada a 2021. La suma es `$300,000.00`, pero
2019 aparece dos veces: el reparto no cubre cada ejercicio exactamente una vez. `Absent`.

```catala
#[test]
declaration scope Test_W4IS05ORACLE_Reparto_Ejercicio_Repetido:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05ORACLE_Reparto_Ejercicio_Repetido:
  definition result.prior_taxable_base equals $300,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2019
      -- pending_amount: $250,000.00
    };
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2021
      -- pending_amount: $250,000.00
    }]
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
    Lis_loss_offset_domain_gate.LisLossOffsetYearAllocation {
      -- generation_tax_year: 2019
      -- applied_amount: $150,000.00
    };
    Lis_loss_offset_domain_gate.LisLossOffsetYearAllocation {
      -- generation_tax_year: 2019
      -- applied_amount: $150,000.00
    };
    Lis_loss_offset_domain_gate.LisLossOffsetYearAllocation {
      -- generation_tax_year: 2021
      -- applied_amount: $0.00
    }]
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.Accredited
  assertion result.outcome = Absent
```

### `Test_W4IS05ORACLE_Reparto_Declarado_Desconocido`

El caso de dos ejercicios con compensación parcial de `$300,000.00` y un reparto que en apariencia cuadra
(`$300,000.00` a 2019 y `$0.00` a 2021), pero con el hecho en `Unknown`: sin acreditación el reparto no es
prueba de nada y la guarda no publica cifra. `Absent`.

```catala
#[test]
declaration scope Test_W4IS05ORACLE_Reparto_Declarado_Desconocido:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05ORACLE_Reparto_Declarado_Desconocido:
  definition result.prior_taxable_base equals $300,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2019
      -- pending_amount: $500,000.00
    };
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2021
      -- pending_amount: $400,000.00
    }]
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
    Lis_loss_offset_domain_gate.LisLossOffsetYearAllocation {
      -- generation_tax_year: 2019
      -- applied_amount: $300,000.00
    };
    Lis_loss_offset_domain_gate.LisLossOffsetYearAllocation {
      -- generation_tax_year: 2021
      -- applied_amount: $0.00
    }]
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.Unknown
  assertion result.outcome = Absent
```

### `Test_W4IS05ORACLE_D14_Dos_Bases_Iguales_Mismo_Ejercicio`

Contraejemplo de la duda D-14, primera mitad: dos bases de `$400,000.00` del MISMO ejercicio 2020 con
`$400,000.00` compensados y base previa de `$400,000.00`. Total pendiente `$800,000.00`;
`setenta = 400,000.00 × 0,7 = $280,000.00`; `millon = $1,000,000.00`; `aplicable = $1,000,000.00`;
`compensado = min($800,000.00; $400,000.00; $1,000,000.00) = $400,000.00`, que no es ni nulo ni el total y
reparte entre dos entradas del mismo ejercicio. Este caso es un RECHAZO: `Absent` sin reparto acreditado.
No es evidencia de ninguna prorrata dentro del ejercicio ni de ningún orden entre sus entradas, porque el
lenguaje no expone ese orden y el art. 26 no lo fija.

```catala
#[test]
declaration scope Test_W4IS05ORACLE_D14_Dos_Bases_Iguales_Mismo_Ejercicio:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05ORACLE_D14_Dos_Bases_Iguales_Mismo_Ejercicio:
  definition result.prior_taxable_base equals $400,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2020
      -- pending_amount: $400,000.00
    };
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2020
      -- pending_amount: $400,000.00
    }]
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
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.Unknown
  assertion result.outcome = Absent
```

### `Test_W4IS05ORACLE_D14_Reparto_Acreditado_Mismo_Ejercicio`

Segunda mitad de la duda D-14, con el reparto acreditado puesto a prueba: dos bases de `$400,000.00` del MISMO
ejercicio 2020 con `$400,000.00` compensados y un reparto acreditado que imputa esos `$400,000.00` a 2020 —
año que aparece dos veces en la lista de saldos —. Arranque a mano: `base_positiva = $400,000.00`;
`setenta = $280,000.00`; `millon = $1,000,000.00`; `aplicable = $1,000,000.00`;
`total pendiente = $800,000.00`; `compensado = min($800,000.00; $400,000.00; $1,000,000.00) = $400,000.00`.
Ni nulo ni total, así que la guarda solo publicaría por el reparto acreditado. El reparto cubre 2020 una vez y
suma el importe compensado, pero el art. 26.1 no reparte el año entre sus entradas: restar `$400,000.00` a cada
una pierde `$400,000.00` del saldo (conservación exigida `$800,000.00 − $400,000.00 = $400,000.00`), la prorrata
deja `$200,000.00`/`$200,000.00` y el orden `$0.00`/`$400,000.00`, y las dos últimas conservan la suma sin que el
texto fije ninguna. Tres resultados distintos, ninguno acreditado por entrada: `Absent`.

```catala
#[test]
declaration scope Test_W4IS05ORACLE_D14_Reparto_Acreditado_Mismo_Ejercicio:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05ORACLE_D14_Reparto_Acreditado_Mismo_Ejercicio:
  definition result.prior_taxable_base equals $400,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2020
      -- pending_amount: $400,000.00
    };
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2020
      -- pending_amount: $400,000.00
    }]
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
    Lis_loss_offset_domain_gate.LisLossOffsetYearAllocation {
      -- generation_tax_year: 2020
      -- applied_amount: $400,000.00
    }]
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.Accredited
  assertion result.outcome = Absent
```

### `Test_W4IS05ORACLE_D14_Tres_Entradas_Un_Centimo`

Contraejemplo de la duda D-14, segunda mitad: tres entradas de un céntimo en tres ejercicios distintos y
solo dos céntimos compensados. Total pendiente `$0.03`; base previa `$0.02`; `setenta = 0.02 × 0,7 =
$0.01`; `millon = $1,000,000.00`; `aplicable = $1,000,000.00`;
`compensado = min($0.03; $0.02; $1,000,000.00) = $0.02`. Es parcial y hay tres saldos, así que es un
RECHAZO: `Absent` sin reparto acreditado. Tampoco aquí se decide a qué entrada van los dos céntimos: ni
prorrata ni orden.

```catala
#[test]
declaration scope Test_W4IS05ORACLE_D14_Tres_Entradas_Un_Centimo:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05ORACLE_D14_Tres_Entradas_Un_Centimo:
  definition result.prior_taxable_base equals $0.02
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2020
      -- pending_amount: $0.01
    };
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2021
      -- pending_amount: $0.01
    };
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2022
      -- pending_amount: $0.01
    }]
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
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.Unknown
  assertion result.outcome = Absent
```

## 3. Art. 26.2 — el millón prorrateado: 73 días son `$200,000.00`

Período de 73 días: `73 / 365 = 0,2`, luego `u = $1,000,000.00 × 0,2 = $200,000.00`. Base previa de
`$250,000.00` y `setenta = 250,000.00 × 0,7 = $175,000.00`, de modo que el techo aplicable es
`max($175,000.00, $200,000.00) = $200,000.00` y es el millón prorrateado el que muerde.

### `Test_W4IS05ORACLE_Prorrata_Millon_Cero`

Punto `0` del saldo pendiente con `u = $200,000.00`: saldo de `$0.00`, `compensado = min($0.00;
$250,000.00; $200,000.00) = $0.00`. Compensación nula: el saldo publicado es el de entrada, `$0.00`.

```catala
#[test]
declaration scope Test_W4IS05ORACLE_Prorrata_Millon_Cero:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05ORACLE_Prorrata_Millon_Cero:
  definition result.prior_taxable_base equals $250,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2020
      -- pending_amount: $0.00
    }]
  definition result.tax_period_days equals 73
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.per_year_applied equals []
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.Unknown
  assertion result.outcome = Present content (Lis_loss_offset_domain_gate.LisLossOffsetDomainGateAmounts {
    -- offset_limit_applies: true
    -- applied_loss_offset: $0.00
    -- remaining_negative_bases: [
      Lis_loss_offset.LisNegativeBaseCarryforward {
        -- generation_tax_year: 2020
        -- pending_amount: $0.00
      }] })
```

### `Test_W4IS05ORACLE_Prorrata_Millon_Menos_Centimo`

Punto `u - $0.01`: saldo de `$199,999.99` con `u = $200,000.00`. `compensado = min($199,999.99;
$250,000.00; $200,000.00) = $199,999.99`, que es el total pendiente: saldo publicado `$0.00`.

```catala
#[test]
declaration scope Test_W4IS05ORACLE_Prorrata_Millon_Menos_Centimo:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05ORACLE_Prorrata_Millon_Menos_Centimo:
  definition result.prior_taxable_base equals $250,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2020
      -- pending_amount: $199,999.99
    }]
  definition result.tax_period_days equals 73
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.per_year_applied equals []
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.Unknown
  assertion result.outcome = Present content (Lis_loss_offset_domain_gate.LisLossOffsetDomainGateAmounts {
    -- offset_limit_applies: true
    -- applied_loss_offset: $199,999.99
    -- remaining_negative_bases: [
      Lis_loss_offset.LisNegativeBaseCarryforward {
        -- generation_tax_year: 2020
        -- pending_amount: $0.00
      }] })
```

### `Test_W4IS05ORACLE_Prorrata_Millon_Justo`

Punto `u`: saldo de `$200,000.00` con `u = $200,000.00`. El art. 26.1 dice «hasta el importe de 1 millón
de euros» multiplicado por la proporción, así que el importe igual al techo entra entero:
`compensado = min($200,000.00; $250,000.00; $200,000.00) = $200,000.00`, total pendiente, saldo `$0.00`.

```catala
#[test]
declaration scope Test_W4IS05ORACLE_Prorrata_Millon_Justo:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05ORACLE_Prorrata_Millon_Justo:
  definition result.prior_taxable_base equals $250,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2020
      -- pending_amount: $200,000.00
    }]
  definition result.tax_period_days equals 73
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.per_year_applied equals []
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.Unknown
  assertion result.outcome = Present content (Lis_loss_offset_domain_gate.LisLossOffsetDomainGateAmounts {
    -- offset_limit_applies: true
    -- applied_loss_offset: $200,000.00
    -- remaining_negative_bases: [
      Lis_loss_offset.LisNegativeBaseCarryforward {
        -- generation_tax_year: 2020
        -- pending_amount: $0.00
      }] })
```

### `Test_W4IS05ORACLE_Prorrata_Millon_Mas_Centimo`

Punto `u + $0.01`: saldo de `$200,000.01` con `u = $200,000.00`. `compensado = min($200,000.01;
$250,000.00; $200,000.00) = $200,000.00`; saldo publicado `$200,000.01 − $200,000.00 = $0.01`: el céntimo
que el prorrateo del art. 26.2 deja pendiente.

```catala
#[test]
declaration scope Test_W4IS05ORACLE_Prorrata_Millon_Mas_Centimo:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05ORACLE_Prorrata_Millon_Mas_Centimo:
  definition result.prior_taxable_base equals $250,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2020
      -- pending_amount: $200,000.01
    }]
  definition result.tax_period_days equals 73
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.per_year_applied equals []
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.Unknown
  assertion result.outcome = Present content (Lis_loss_offset_domain_gate.LisLossOffsetDomainGateAmounts {
    -- offset_limit_applies: true
    -- applied_loss_offset: $200,000.00
    -- remaining_negative_bases: [
      Lis_loss_offset.LisNegativeBaseCarryforward {
        -- generation_tax_year: 2020
        -- pending_amount: $0.01
      }] })
```

### `Test_W4IS05ORACLE_Cero_Dias`

Período de `0` días (`zero_divisor`): la proporción del art. 26.2 es `0 / 365 = 0`, luego
`millon = $0.00`, y el techo se queda en el 70 por ciento: `setenta = 100,000.00 × 0,7 = $70,000.00`;
`aplicable = max($70,000.00, $0.00) = $70,000.00`; `compensado = min($50,000.00; $100,000.00;
$70,000.00) = $50,000.00`, total pendiente, saldo `$0.00`. La guarda no puede dividir por cero ni publicar
una cifra indefinida.

```catala
#[test]
declaration scope Test_W4IS05ORACLE_Cero_Dias:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05ORACLE_Cero_Dias:
  definition result.prior_taxable_base equals $100,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2020
      -- pending_amount: $50,000.00
    }]
  definition result.tax_period_days equals 0
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.per_year_applied equals []
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.Unknown
  assertion result.outcome = Present content (Lis_loss_offset_domain_gate.LisLossOffsetDomainGateAmounts {
    -- offset_limit_applies: true
    -- applied_loss_offset: $50,000.00
    -- remaining_negative_bases: [
      Lis_loss_offset.LisNegativeBaseCarryforward {
        -- generation_tax_year: 2020
        -- pending_amount: $0.00
      }] })
```

## 4. Art. 26.1, 26.3 y 26.4: techo del millón, exenciones y quitas

### `Test_W4IS05ORACLE_Millon_Justo`

Período de 365 días y base previa de `$1,200,000.00`: `setenta = 1,200,000.00 × 0,7 = $840,000.00`, por
debajo del `millon = $1,000,000.00`, luego el techo es el millón del párrafo segundo:
`aplicable = $1,000,000.00`. Saldo de `$1,000,000.00`: `compensado = min($1,000,000.00; $1,200,000.00;
$1,000,000.00) = $1,000,000.00`, total pendiente, saldo publicado `$0.00`.

```catala
#[test]
declaration scope Test_W4IS05ORACLE_Millon_Justo:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05ORACLE_Millon_Justo:
  definition result.prior_taxable_base equals $1,200,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2020
      -- pending_amount: $1,000,000.00
    }]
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
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.Unknown
  assertion result.outcome = Present content (Lis_loss_offset_domain_gate.LisLossOffsetDomainGateAmounts {
    -- offset_limit_applies: true
    -- applied_loss_offset: $1,000,000.00
    -- remaining_negative_bases: [
      Lis_loss_offset.LisNegativeBaseCarryforward {
        -- generation_tax_year: 2020
        -- pending_amount: $0.00
      }] })
```

### `Test_W4IS05ORACLE_Millon_Mas_Centimo`

Misma base y mismo período con un saldo de `$1,000,000.01`: el techo sigue en el millón,
`compensado = $1,000,000.00` y el céntimo de más queda pendiente. Saldo publicado
`$1,000,000.01 − $1,000,000.00 = $0.01`.

```catala
#[test]
declaration scope Test_W4IS05ORACLE_Millon_Mas_Centimo:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05ORACLE_Millon_Mas_Centimo:
  definition result.prior_taxable_base equals $1,200,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2020
      -- pending_amount: $1,000,000.01
    }]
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
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.Unknown
  assertion result.outcome = Present content (Lis_loss_offset_domain_gate.LisLossOffsetDomainGateAmounts {
    -- offset_limit_applies: true
    -- applied_loss_offset: $1,000,000.00
    -- remaining_negative_bases: [
      Lis_loss_offset.LisNegativeBaseCarryforward {
        -- generation_tax_year: 2020
        -- pending_amount: $0.01
      }] })
```

### `Test_W4IS05ORACLE_Extincion_Sin_Techo`

Período de extinción no exceptuada (art. 26.1, párrafo cuarto): el límite del apartado no se aplica, luego
`offset_limit_applies = false` y el techo es la base previa positiva, `$800,000.00`.
`compensado = min($900,000.00; $800,000.00; $800,000.00) = $800,000.00`; saldo publicado
`$900,000.00 − $800,000.00 = $100,000.00`.

```catala
#[test]
declaration scope Test_W4IS05ORACLE_Extincion_Sin_Techo:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05ORACLE_Extincion_Sin_Techo:
  definition result.prior_taxable_base equals $800,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2020
      -- pending_amount: $900,000.00
    }]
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
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.Unknown
  assertion result.outcome = Present content (Lis_loss_offset_domain_gate.LisLossOffsetDomainGateAmounts {
    -- offset_limit_applies: false
    -- applied_loss_offset: $800,000.00
    -- remaining_negative_bases: [
      Lis_loss_offset.LisNegativeBaseCarryforward {
        -- generation_tax_year: 2020
        -- pending_amount: $100,000.00
      }] })
```

### `Test_W4IS05ORACLE_Nueva_Creacion_Ordinal_Dos`

Entidad de nueva creación en su segundo período con base positiva (art. 26.3): el 70 por ciento no se
aplica, pero el millón sí. `offset_limit_applies = false`;
`aplicable = $0.00 + $1,000,000.00 = $1,000,000.00`; `compensado = min($1,500,000.00; $1,200,000.00;
$1,000,000.00) = $1,000,000.00`; saldo publicado `$1,500,000.00 − $1,000,000.00 = $500,000.00`. Con el 70
por ciento hubiera sido `$840,000.00`.

```catala
#[test]
declaration scope Test_W4IS05ORACLE_Nueva_Creacion_Ordinal_Dos:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05ORACLE_Nueva_Creacion_Ordinal_Dos:
  definition result.prior_taxable_base equals $1,200,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2020
      -- pending_amount: $1,500,000.00
    }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals true
  definition result.positive_base_periods_as_new_entity equals 2
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.per_year_applied equals []
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.Unknown
  assertion result.outcome = Present content (Lis_loss_offset_domain_gate.LisLossOffsetDomainGateAmounts {
    -- offset_limit_applies: false
    -- applied_loss_offset: $1,000,000.00
    -- remaining_negative_bases: [
      Lis_loss_offset.LisNegativeBaseCarryforward {
        -- generation_tax_year: 2020
        -- pending_amount: $500,000.00
      }] })
```

### `Test_W4IS05ORACLE_Nueva_Creacion_Ordinal_Cuatro`

La misma entidad en su cuarto período con base positiva: «en los 3 primeros períodos impositivos» ya se
agotó, la limitación procede y `offset_limit_applies = true`. Techo
`max($840,000.00, $1,000,000.00) = $1,000,000.00`; `compensado = $1,000,000.00`; saldo publicado
`$500,000.00`. La cifra coincide con la del ordinal 2, pero lo que cambia es el hecho publicado.

```catala
#[test]
declaration scope Test_W4IS05ORACLE_Nueva_Creacion_Ordinal_Cuatro:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05ORACLE_Nueva_Creacion_Ordinal_Cuatro:
  definition result.prior_taxable_base equals $1,200,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2020
      -- pending_amount: $1,500,000.00
    }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals true
  definition result.positive_base_periods_as_new_entity equals 4
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.per_year_applied equals []
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.Unknown
  assertion result.outcome = Present content (Lis_loss_offset_domain_gate.LisLossOffsetDomainGateAmounts {
    -- offset_limit_applies: true
    -- applied_loss_offset: $1,000,000.00
    -- remaining_negative_bases: [
      Lis_loss_offset.LisNegativeBaseCarryforward {
        -- generation_tax_year: 2020
        -- pending_amount: $500,000.00
      }] })
```

### `Test_W4IS05ORACLE_Art_26_4_No_Compensable`

Concurren las tres circunstancias del art. 26.4: mayoría adquirida después del cierre del período de la
base negativa (a), participación previa inferior al 25 por ciento (b) e inactividad en los tres meses
anteriores a la adquisición (c) 1.º). Las bases «no podrán ser objeto de compensación»:
`aplicable = $0.00` y `compensado = min($100,000.00; $1,200,000.00; $0.00) = $0.00`. Compensación nula: el
saldo publicado es el de entrada, `$100,000.00`. `offset_limit_applies` sigue siendo `true`: el apartado
cuatro no es una exención del techo, es la no compensabilidad.

```catala
#[test]
declaration scope Test_W4IS05ORACLE_Art_26_4_No_Compensable:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05ORACLE_Art_26_4_No_Compensable:
  definition result.prior_taxable_base equals $1,200,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2020
      -- pending_amount: $100,000.00
    }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals true
  definition result.acquirer_prior_participation_below_25_percent equals true
  definition result.entity_inactive_three_months_before_acquisition equals true
  definition result.entity_is_asset_holding equals false
  definition result.per_year_applied equals []
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.Unknown
  assertion result.outcome = Present content (Lis_loss_offset_domain_gate.LisLossOffsetDomainGateAmounts {
    -- offset_limit_applies: true
    -- applied_loss_offset: $0.00
    -- remaining_negative_bases: [
      Lis_loss_offset.LisNegativeBaseCarryforward {
        -- generation_tax_year: 2020
        -- pending_amount: $100,000.00
      }] })
```

### `Test_W4IS05ORACLE_Quitas_Y_Esperas`

Base previa de `$500,000.00` con `$300,000.00` de rentas de quitas y esperas. `tramo_quita =
min($500,000.00, $300,000.00) = $300,000.00` se compensa sin el 70 por ciento y sin el millón;
`setenta = (500,000.00 − 300,000.00) × 0,7 = 200,000.00 × 0,7 = $140,000.00`; `millon = $1,000,000.00`
(entero, porque las bases compensadas con la quita no se descuentan del millón);
`aplicable = $300,000.00 + max($140,000.00, $1,000,000.00) = $1,300,000.00`. Con un saldo de `$600,000.00`,
`compensado = min($600,000.00; $500,000.00; $1,300,000.00) = $500,000.00` (la renta positiva muerde) y el
saldo publicado es `$600,000.00 − $500,000.00 = $100,000.00`.

```catala
#[test]
declaration scope Test_W4IS05ORACLE_Quitas_Y_Esperas:
  output result scope Lis_loss_offset_domain_gate.LisLossOffsetDomainGate

scope Test_W4IS05ORACLE_Quitas_Y_Esperas:
  definition result.prior_taxable_base equals $500,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2019
      -- pending_amount: $600,000.00
    }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $300,000.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.per_year_applied equals []
  definition result.per_year_applied_accredited equals Lis_loss_offset_domain_gate.LisLossOffsetAllocationAccreditation.Unknown
  assertion result.outcome = Present content (Lis_loss_offset_domain_gate.LisLossOffsetDomainGateAmounts {
    -- offset_limit_applies: true
    -- applied_loss_offset: $500,000.00
    -- remaining_negative_bases: [
      Lis_loss_offset.LisNegativeBaseCarryforward {
        -- generation_tax_year: 2019
        -- pending_amount: $100,000.00
      }] })
```
