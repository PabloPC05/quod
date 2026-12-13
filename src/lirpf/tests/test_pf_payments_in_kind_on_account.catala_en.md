> Using Pf_payments_in_kind_on_account

# Tests de frontera — RIRPF 102 y 103 (W4-PF-06)

Cada umbral `u` del texto legal se prueba en `u - 0.01`, `u` y `u + 0.01`; `$0` se prueba en `$0`
y `$0.01`. Los umbrales de este ticket son: 20 % (art. 103.1, el incremento que forma la base),
19 % y 15 % (art. 101.4 LIRPF, los dos tipos a los que remite el art. 103.1) y `$0` (art. 102.2,
la cuantía sin obligación de ingresar a cuenta).

El incremento del 20 por ciento es un coeficiente fijo de la fórmula y no una frontera: se prueba
como parte de la cadena en todos los casos del art. 103.1, y su discriminación de redondeo es la de
la base (un solo redondeo, ADR 028 §6.1): con `$100.08` al 15 % la cadena completa da `$18.01` y
redondear antes la base a `$120.10` daría `$18.02`.

Los dos tipos llegan por las entradas `employment_withholding_rate` y
`movable_capital_withholding_rate`, que fijan W1-18 (`Withholdings.EmploymentWithholdingRate` y
`Withholdings.FixedWithholdings`); el módulo no los reconstruye.

## Art. 102.1: regla general del ingreso a cuenta del trabajo (valor × tipo)

```catala
#[test]
declaration scope Test_Pf_payments_in_kind_on_account_Employment_General_Rule:
  output result scope Pf_payments_in_kind_on_account.PfEmploymentPaymentInKindOnAccount

scope Test_Pf_payments_in_kind_on_account_Employment_General_Rule:
  definition result.payment_in_kind_value equals $1,000.00
  definition result.employment_withholding_rate equals 0.19
  definition result.promoter_contribution_to_pension_plan_reducing_tax_base equals false
  assertion result.payment_on_account_required = true
  assertion result.payment_on_account_amount = $190.00
```

## Art. 102.1: un solo redondeo al céntimo

```catala
#[test]
declaration scope Test_Pf_payments_in_kind_on_account_Employment_Single_Rounding_To_Cent:
  output result scope Pf_payments_in_kind_on_account.PfEmploymentPaymentInKindOnAccount

scope Test_Pf_payments_in_kind_on_account_Employment_Single_Rounding_To_Cent:
  definition result.payment_in_kind_value equals $99.99
  definition result.employment_withholding_rate equals 0.19
  definition result.promoter_contribution_to_pension_plan_reducing_tax_base equals false
  assertion result.payment_on_account_required = true
  assertion result.payment_on_account_amount = $19.00
```

## Art. 80 RIRPF: el tipo del 15 por ciento que llega como entrada

```catala
#[test]
declaration scope Test_Pf_payments_in_kind_on_account_Employment_Fifteen_Percent_Rate:
  output result scope Pf_payments_in_kind_on_account.PfEmploymentPaymentInKindOnAccount

scope Test_Pf_payments_in_kind_on_account_Employment_Fifteen_Percent_Rate:
  definition result.payment_in_kind_value equals $1,000.00
  definition result.employment_withholding_rate equals 0.15
  definition result.promoter_contribution_to_pension_plan_reducing_tax_base equals false
  assertion result.payment_on_account_required = true
  assertion result.payment_on_account_amount = $150.00
```

## Art. 102.2: la única exclusión de la obligación de ingresar a cuenta

```catala
#[test]
declaration scope Test_Pf_payments_in_kind_on_account_Employment_Pension_Plan_Exclusion:
  output result scope Pf_payments_in_kind_on_account.PfEmploymentPaymentInKindOnAccount

scope Test_Pf_payments_in_kind_on_account_Employment_Pension_Plan_Exclusion:
  definition result.payment_in_kind_value equals $1,000.00
  definition result.employment_withholding_rate equals 0.19
  definition result.promoter_contribution_to_pension_plan_reducing_tax_base equals true
  assertion result.payment_on_account_required = false
  assertion result.payment_on_account_amount = $0
```

## Art. 102.2: frontera `$0` del valor, la obligación subsiste (ADR 028 §6.2)

```catala
#[test]
declaration scope Test_Pf_payments_in_kind_on_account_Employment_Zero_Value:
  output result scope Pf_payments_in_kind_on_account.PfEmploymentPaymentInKindOnAccount

scope Test_Pf_payments_in_kind_on_account_Employment_Zero_Value:
  definition result.payment_in_kind_value equals $0
  definition result.employment_withholding_rate equals 0.19
  definition result.promoter_contribution_to_pension_plan_reducing_tax_base equals false
  assertion result.payment_on_account_required = true
  assertion result.payment_on_account_amount = $0
```

## Art. 102.2: frontera `$0 + 0.01` del valor, un céntimo redondea a cuantía cero con obligación

```catala
#[test]
declaration scope Test_Pf_payments_in_kind_on_account_Employment_One_Cent_Value:
  output result scope Pf_payments_in_kind_on_account.PfEmploymentPaymentInKindOnAccount

scope Test_Pf_payments_in_kind_on_account_Employment_One_Cent_Value:
  definition result.payment_in_kind_value equals $0.01
  definition result.employment_withholding_rate equals 0.19
  definition result.promoter_contribution_to_pension_plan_reducing_tax_base equals false
  assertion result.payment_on_account_required = true
  assertion result.payment_on_account_amount = $0
```

## Art. 102: valor negativo fuera de dominio, que conserva su signo (ADR 028 §0.2)

```catala
#[test]
declaration scope Test_Pf_payments_in_kind_on_account_Employment_Negative_Value:
  output result scope Pf_payments_in_kind_on_account.PfEmploymentPaymentInKindOnAccount

scope Test_Pf_payments_in_kind_on_account_Employment_Negative_Value:
  definition result.payment_in_kind_value equals -$1,234.56
  definition result.employment_withholding_rate equals 0.19
  definition result.promoter_contribution_to_pension_plan_reducing_tax_base equals false
  assertion result.payment_on_account_required = true
  assertion result.payment_on_account_amount = -$234.57
```

## Art. 103.1: incremento del 20 por ciento al tipo del 19 por ciento

```catala
#[test]
declaration scope Test_Pf_payments_in_kind_on_account_Movable_Capital_Nineteen_Percent:
  output result scope Pf_payments_in_kind_on_account.PfMovableCapitalPaymentInKindOnAccount

scope Test_Pf_payments_in_kind_on_account_Movable_Capital_Nineteen_Percent:
  definition result.acquisition_value_or_cost_for_payer equals $1,000.00
  definition result.movable_capital_withholding_rate equals 0.19
  definition result.secondary_adjustment_under_article_18_11_lis equals false
  definition result.agreed_value equals $0
  definition result.market_value equals $0
  assertion result.payment_on_account_amount = $228.00
```

## Art. 103.1: `$100.11` al 19 % da `$22.83` con un solo redondeo (ADR 028 §6.1)

```catala
#[test]
declaration scope Test_Pf_payments_in_kind_on_account_Movable_Capital_Single_Rounding_Nineteen:
  output result scope Pf_payments_in_kind_on_account.PfMovableCapitalPaymentInKindOnAccount

scope Test_Pf_payments_in_kind_on_account_Movable_Capital_Single_Rounding_Nineteen:
  # Valor × 1,2 × 0,19 = 22,82508 → $22.83; redondear la base a $120.13 daría $22.82.
  definition result.acquisition_value_or_cost_for_payer equals $100.11
  definition result.movable_capital_withholding_rate equals 0.19
  definition result.secondary_adjustment_under_article_18_11_lis equals false
  definition result.agreed_value equals $0
  definition result.market_value equals $0
  assertion result.payment_on_account_amount = $22.83
```

## Art. 103.1: el tipo del 15 por ciento de la propiedad intelectual no redondea la base antes

```catala
#[test]
declaration scope Test_Pf_payments_in_kind_on_account_Movable_Capital_Fifteen_Percent:
  output result scope Pf_payments_in_kind_on_account.PfMovableCapitalPaymentInKindOnAccount

scope Test_Pf_payments_in_kind_on_account_Movable_Capital_Fifteen_Percent:
  # Valor × 1,2 × 0,15 = 18,0144 → $18.01; redondear la base a $120.10 daría $18.02.
  definition result.acquisition_value_or_cost_for_payer equals $100.08
  definition result.movable_capital_withholding_rate equals 0.15
  definition result.secondary_adjustment_under_article_18_11_lis equals false
  definition result.agreed_value equals $0
  definition result.market_value equals $0
  assertion result.payment_on_account_amount = $18.01
```

## Art. 103.2: el ajuste secundario con la diferencia positiva

```catala
#[test]
declaration scope Test_Pf_payments_in_kind_on_account_Movable_Capital_Secondary_Adjustment:
  output result scope Pf_payments_in_kind_on_account.PfMovableCapitalPaymentInKindOnAccount

scope Test_Pf_payments_in_kind_on_account_Movable_Capital_Secondary_Adjustment:
  definition result.acquisition_value_or_cost_for_payer equals $0
  definition result.movable_capital_withholding_rate equals 0.19
  definition result.secondary_adjustment_under_article_18_11_lis equals true
  definition result.agreed_value equals $1,250.00
  definition result.market_value equals $1,000.00
  assertion result.payment_on_account_amount = $47.50
```

## Art. 103.2: la diferencia negativa conserva el signo (ADR 028 §6.3)

```catala
#[test]
declaration scope Test_Pf_payments_in_kind_on_account_Movable_Capital_Secondary_Adjustment_Negative:
  output result scope Pf_payments_in_kind_on_account.PfMovableCapitalPaymentInKindOnAccount

scope Test_Pf_payments_in_kind_on_account_Movable_Capital_Secondary_Adjustment_Negative:
  # Valor convenido $1,162.00 y valor de mercado $1,200.00: base -$38.00, cuantía -$7.22.
  definition result.acquisition_value_or_cost_for_payer equals $0
  definition result.movable_capital_withholding_rate equals 0.19
  definition result.secondary_adjustment_under_article_18_11_lis equals true
  definition result.agreed_value equals $1,162.00
  definition result.market_value equals $1,200.00
  assertion result.payment_on_account_amount = -$7.22
```

## Art. 103.1: frontera `$0` del valor de adquisición

```catala
#[test]
declaration scope Test_Pf_payments_in_kind_on_account_Movable_Capital_Zero_Value:
  output result scope Pf_payments_in_kind_on_account.PfMovableCapitalPaymentInKindOnAccount

scope Test_Pf_payments_in_kind_on_account_Movable_Capital_Zero_Value:
  definition result.acquisition_value_or_cost_for_payer equals $0
  definition result.movable_capital_withholding_rate equals 0.19
  definition result.secondary_adjustment_under_article_18_11_lis equals false
  definition result.agreed_value equals $0
  definition result.market_value equals $0
  assertion result.payment_on_account_amount = $0
```

## Art. 103.1: frontera `$0 + 0.01` del valor de adquisición

```catala
#[test]
declaration scope Test_Pf_payments_in_kind_on_account_Movable_Capital_One_Cent_Value:
  output result scope Pf_payments_in_kind_on_account.PfMovableCapitalPaymentInKindOnAccount

scope Test_Pf_payments_in_kind_on_account_Movable_Capital_One_Cent_Value:
  # $0.01 × 1,2 × 0,19 = 0,00228 → $0.00.
  definition result.acquisition_value_or_cost_for_payer equals $0.01
  definition result.movable_capital_withholding_rate equals 0.19
  definition result.secondary_adjustment_under_article_18_11_lis equals false
  definition result.agreed_value equals $0
  definition result.market_value equals $0
  assertion result.payment_on_account_amount = $0
```

## Art. 103.2: frontera `$0` de la diferencia del ajuste secundario

```catala
#[test]
declaration scope Test_Pf_payments_in_kind_on_account_Movable_Capital_Secondary_Adjustment_Zero:
  output result scope Pf_payments_in_kind_on_account.PfMovableCapitalPaymentInKindOnAccount

scope Test_Pf_payments_in_kind_on_account_Movable_Capital_Secondary_Adjustment_Zero:
  definition result.acquisition_value_or_cost_for_payer equals $0
  definition result.movable_capital_withholding_rate equals 0.15
  definition result.secondary_adjustment_under_article_18_11_lis equals true
  definition result.agreed_value equals $0
  definition result.market_value equals $0
  assertion result.payment_on_account_amount = $0
```
