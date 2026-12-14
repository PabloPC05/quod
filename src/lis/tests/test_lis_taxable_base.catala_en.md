> Using Lis_taxable_base

# Tests (Coder) — W4-IS-07 Concepto y determinación de la base imponible e imputación temporal

Cubre los cuatro `scope` del módulo, `Lis_taxable_base.LisTaxableBase`,
`Lis_taxable_base.LisDeferredPriceOperation`, `Lis_taxable_base.LisDeferredInstalmentCreditImpairment`
y `Lis_taxable_base.LisAccountingImputation`: la suma y la resta del art. 10.1 y 10.3 con el signo de
la base conservado (ADR 003 §4.1), el corte del año del art. 11.4 con `Date.add_round_down` y
comparación estricta (ADR 003 §2.1), la excepción del criterio del devengo como regla de mayor
prioridad (ADR 003 §4.3), la proporción de cobros exigibles con un único redondeo (ADR 003 §3.c.1 y
§3.d), el recorte del deterioro del párrafo cuarto y las dos reversiones de los arts. 11.5 y 11.6.

Umbrales del backlog, con sus tres literales cada uno:

- **$0.** La base imponible de `$0.00` se prueba con una compensación que la deja exactamente en
  cero, y a un céntimo de cada lado sobre una renta de `$10,000.00`: con `$9,999.99` la base es
  `$0.01`; con `$10,000.01` la base es `-$0.01`, que se conserva negativa porque el art. 10.1 no
  autoriza a acotarla. La contraprestación total de `$0.00` es el divisor cero del ticket y su renta
  imputable es `$0.00`.
- **1 año.** El corte del art. 11.4 («sea superior al año») se prueba en el año exacto —devengo
  `|2026-01-31|` y vencimiento `|2027-01-31|`: no es superior al año, no hay diferimiento— y a un
  día de cada lado, `|2027-01-30|` (no) y `|2027-02-01|` (sí). El devengo del 29 de febrero
  (`|2024-02-29|`) se recorta al 28 del año siguiente (ADR 003 §2.2) y se contrasta con el 1 de
  marzo.

Clases de entrada del ticket:

- **`negative_money`:** resultado contable de `-$80,000.00` con una corrección de `-$2,000.00`, que
  dan una base imponible negativa de `-$82,000.00`.
- **`zero_divisor`:** `total_consideration` de `$0.00` con una operación a plazos: la proporción se
  blinda en la definición de `collected_share` y no se divide.
- **`empty_and_singleton_list`:** lista de correcciones vacía y de un solo elemento, lista de
  cobros exigibles vacía y de un solo elemento, y lista de dos cobros con fracción de céntimo.
- **`boundary_dates`:** `|2026-01-31|`, `|2027-01-31|`, `|2025-02-28|`, `|2024-02-29|` y
  `|2027-06-30|`.

## 1. Art. 10.1 y 10.3 — base imponible y compensación

Las correcciones de los dos signos se suman al resultado contable; la compensación se resta una sola
vez y no se recalcula (notas 1 y 3 del módulo). Las sumas de `money` no redondean.

```catala

#[test]
declaration scope Test_Lis_Taxable_Base_Correcciones_De_Los_Dos_Signos:
  output result scope Lis_taxable_base.LisTaxableBase

scope Test_Lis_Taxable_Base_Correcciones_De_Los_Dos_Signos:
  definition result.accounting_result equals $100,000.00
  definition result.tax_adjustments equals
    [Lis_taxable_base.LisTaxAdjustment { -- adjustment_amount: $5,000.00 }
     ; Lis_taxable_base.LisTaxAdjustment { -- adjustment_amount: -$12,500.00 }]
  definition result.prior_period_loss_offset equals $0.00
  assertion result.taxable_base = $92,500.00

#[test]
declaration scope Test_Lis_Taxable_Base_Resultado_Contable_Negativo:
  output result scope Lis_taxable_base.LisTaxableBase

scope Test_Lis_Taxable_Base_Resultado_Contable_Negativo:
  # ADR 003 §4.1: la base negativa se conserva; el art. 26.1 la necesita como base negativa del
  # período y el art. 10.1 no la acota en $0.
  definition result.accounting_result equals -$80,000.00
  definition result.tax_adjustments equals
    [Lis_taxable_base.LisTaxAdjustment { -- adjustment_amount: -$2,000.00 }]
  definition result.prior_period_loss_offset equals $0.00
  assertion result.taxable_base = -$82,000.00

#[test]
declaration scope Test_Lis_Taxable_Base_Compensacion_Deja_La_Base_En_Cero:
  output result scope Lis_taxable_base.LisTaxableBase

scope Test_Lis_Taxable_Base_Compensacion_Deja_La_Base_En_Cero:
  # Lista de correcciones vacía: `Money.sum of []` es $0.00 y la renta del período es la contable.
  definition result.accounting_result equals $10,000.00
  definition result.tax_adjustments equals []
  definition result.prior_period_loss_offset equals $10,000.00
  assertion result.taxable_base = $0.00

#[test]
declaration scope Test_Lis_Taxable_Base_Compensacion_Un_Centimo_Menos:
  output result scope Lis_taxable_base.LisTaxableBase

scope Test_Lis_Taxable_Base_Compensacion_Un_Centimo_Menos:
  definition result.accounting_result equals $10,000.00
  definition result.tax_adjustments equals []
  definition result.prior_period_loss_offset equals $9,999.99
  assertion result.taxable_base = $0.01

#[test]
declaration scope Test_Lis_Taxable_Base_Compensacion_Un_Centimo_Mas:
  output result scope Lis_taxable_base.LisTaxableBase

scope Test_Lis_Taxable_Base_Compensacion_Un_Centimo_Mas:
  definition result.accounting_result equals $10,000.00
  definition result.tax_adjustments equals []
  definition result.prior_period_loss_offset equals $10,000.01
  assertion result.taxable_base = -$0.01

#[test]
declaration scope Test_Lis_Taxable_Base_Lista_De_Un_Solo_Elemento:
  output result scope Lis_taxable_base.LisTaxableBase

scope Test_Lis_Taxable_Base_Lista_De_Un_Solo_Elemento:
  definition result.accounting_result equals $1,000.00
  definition result.tax_adjustments equals
    [Lis_taxable_base.LisTaxAdjustment { -- adjustment_amount: $1,000.00 }]
  definition result.prior_period_loss_offset equals $0.00
  assertion result.taxable_base = $2,000.00

```

## 2. Art. 11.4 — operaciones a plazos o con precio aplazado

El corte del año se computa con `Date.add_round_down` sobre la fecha de devengo y la comparación es
estricta (nota 8). Con el criterio de cobro la renta imputable es la proporción exigible; con el
criterio del devengo —o cuando la operación no es a plazos— es la contraprestación íntegra
(notas 10 y 11).

```catala

#[test]
declaration scope Test_Lis_Precio_Aplazado_Exactamente_Un_Ano:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Lis_Precio_Aplazado_Exactamente_Un_Ano:
  # «el período transcurrido entre el devengo y el vencimiento del último o único plazo sea superior
  # al año»: el año exacto no es superior al año (ADR 003 §2.1).
  definition result.total_consideration equals $12,000.00
  definition result.collected_instalments equals []
  definition result.accrual_date equals |2026-01-31|
  definition result.last_or_only_instalment_due_date equals |2027-01-31|
  definition result.entity_applies_accrual_criterion equals false
  assertion result.deferral_applies = false
  assertion result.imputable_income = $12,000.00

#[test]
declaration scope Test_Lis_Precio_Aplazado_Un_Dia_Menos_De_Un_Ano:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Lis_Precio_Aplazado_Un_Dia_Menos_De_Un_Ano:
  definition result.total_consideration equals $12,000.00
  definition result.collected_instalments equals [$3,000.00]
  definition result.accrual_date equals |2026-01-31|
  definition result.last_or_only_instalment_due_date equals |2027-01-30|
  definition result.entity_applies_accrual_criterion equals false
  assertion result.deferral_applies = false
  assertion result.imputable_income = $12,000.00

#[test]
declaration scope Test_Lis_Precio_Aplazado_Un_Dia_Mas_De_Un_Ano:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Lis_Precio_Aplazado_Un_Dia_Mas_De_Un_Ano:
  # La proporción de un único cobro exigible de $3,000.00 sobre $12,000.00 es 0.25 y la renta
  # imputable, $3,000.00 (nota 10 y ADR 003 §3.d).
  definition result.total_consideration equals $12,000.00
  definition result.collected_instalments equals [$3,000.00]
  definition result.accrual_date equals |2026-01-31|
  definition result.last_or_only_instalment_due_date equals |2027-02-01|
  definition result.entity_applies_accrual_criterion equals false
  assertion result.deferral_applies = true
  assertion result.imputable_income = $3,000.00

#[test]
declaration scope Test_Lis_Precio_Aplazado_Devengo_29_De_Febrero:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Lis_Precio_Aplazado_Devengo_29_De_Febrero:
  # ADR 003 §2.2: un año después del 29-02-2024 es el 28-02-2025, no un 29 inexistente.
  definition result.total_consideration equals $12,000.00
  definition result.collected_instalments equals []
  definition result.accrual_date equals |2024-02-29|
  definition result.last_or_only_instalment_due_date equals |2025-02-28|
  definition result.entity_applies_accrual_criterion equals false
  assertion result.deferral_applies = false
  assertion result.imputable_income = $12,000.00

#[test]
declaration scope Test_Lis_Precio_Aplazado_Devengo_29_De_Febrero_Un_Dia_Mas:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Lis_Precio_Aplazado_Devengo_29_De_Febrero_Un_Dia_Mas:
  definition result.total_consideration equals $12,000.00
  definition result.collected_instalments equals [$1,000.00]
  definition result.accrual_date equals |2024-02-29|
  definition result.last_or_only_instalment_due_date equals |2025-03-01|
  definition result.entity_applies_accrual_criterion equals false
  assertion result.deferral_applies = true
  assertion result.imputable_income = $1,000.00

#[test]
declaration scope Test_Lis_Precio_Aplazado_Criterio_Del_Devengo:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Lis_Precio_Aplazado_Criterio_Del_Devengo:
  # «excepto que la entidad decida aplicar el criterio del devengo»: la operación es a plazos, pero
  # la renta se imputa íntegra en el devengo (notas 9 y 11).
  definition result.total_consideration equals $12,000.00
  definition result.collected_instalments equals [$3,000.00]
  definition result.accrual_date equals |2026-01-31|
  definition result.last_or_only_instalment_due_date equals |2027-02-01|
  definition result.entity_applies_accrual_criterion equals true
  assertion result.deferral_applies = false
  assertion result.imputable_income = $12,000.00

#[test]
declaration scope Test_Lis_Precio_Aplazado_Contraprestacion_Cero:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Lis_Precio_Aplazado_Contraprestacion_Cero:
  # Divisor cero del ticket: sin contraprestación la proporción es 0.0 y no se divide (nota 12).
  definition result.total_consideration equals $0.00
  definition result.collected_instalments equals [$0.00]
  definition result.accrual_date equals |2026-01-31|
  definition result.last_or_only_instalment_due_date equals |2027-06-30|
  definition result.entity_applies_accrual_criterion equals false
  assertion result.deferral_applies = true
  assertion result.imputable_income = $0.00

#[test]
declaration scope Test_Lis_Precio_Aplazado_Sin_Cobros_Exigibles:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Lis_Precio_Aplazado_Sin_Cobros_Exigibles:
  definition result.total_consideration equals $5,000.00
  definition result.collected_instalments equals []
  definition result.accrual_date equals |2026-01-31|
  definition result.last_or_only_instalment_due_date equals |2027-12-31|
  definition result.entity_applies_accrual_criterion equals false
  assertion result.deferral_applies = true
  assertion result.imputable_income = $0.00

#[test]
declaration scope Test_Lis_Precio_Aplazado_Dos_Cobros_Con_Fraccion_De_Centimo:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Lis_Precio_Aplazado_Dos_Cobros_Con_Fraccion_De_Centimo:
  # Suma de la lista 2.222,21 sobre una contraprestación de 7.000,00: la proporción se compone en
  # `decimal` y se aplica una sola vez a la renta, de modo que el redondeo al céntimo no pierde ni
  # gana un céntimo (nota 10 y ADR 003 §3.c.1).
  definition result.total_consideration equals $7,000.00
  definition result.collected_instalments equals [$1,234.56; $987.65]
  definition result.accrual_date equals |2026-01-31|
  definition result.last_or_only_instalment_due_date equals |2027-02-01|
  definition result.entity_applies_accrual_criterion equals false
  assertion result.deferral_applies = true
  assertion result.imputable_income = $2,222.21

#[test]
declaration scope Test_Lis_Precio_Aplazado_Proporcion_De_Un_Tercio:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Lis_Precio_Aplazado_Proporcion_De_Un_Tercio:
  # Discriminador del redondeo único: la proporción 1/3 se compone en `decimal` y se aplica una sola
  # vez a la renta. Redondear la proporción a céntimos antes de multiplicar daría $990.00, que es el
  # error que prohíbe ADR 003 §3.c.3 (nota 10).
  definition result.total_consideration equals $3,000.00
  definition result.collected_instalments equals [$1,000.00]
  definition result.accrual_date equals |2026-01-31|
  definition result.last_or_only_instalment_due_date equals |2027-02-01|
  definition result.entity_applies_accrual_criterion equals false
  assertion result.deferral_applies = true
  assertion result.imputable_income = $1,000.00

#[test]
declaration scope Test_Lis_Precio_Aplazado_Proporcion_De_Dos_Tercios:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_Lis_Precio_Aplazado_Proporcion_De_Dos_Tercios:
  # El mismo discriminador con 2/3: la lectura que redondea la proporción antes de multiplicar daría
  # $2,010.00 en lugar de $2,000.00 (nota 10 y ADR 003 §3.c.1).
  definition result.total_consideration equals $3,000.00
  definition result.collected_instalments equals [$1,000.00; $1,000.00]
  definition result.accrual_date equals |2026-01-31|
  definition result.last_or_only_instalment_due_date equals |2027-02-01|
  definition result.entity_applies_accrual_criterion equals false
  assertion result.deferral_applies = true
  assertion result.imputable_income = $2,000.00

```

## 3. Art. 11.4, párrafo cuarto — deterioro de los créditos aplazados

La parte del deterioro que corresponde a la renta no integrada no es deducible hasta que la renta se
integre; el suelo de `$0` evita una deducción negativa (nota 13 y ADR 003 §4.1).

```catala

#[test]
declaration scope Test_Lis_Deterioro_Aplazado_Deducible:
  output result scope Lis_taxable_base.LisDeferredInstalmentCreditImpairment

scope Test_Lis_Deterioro_Aplazado_Deducible:
  definition result.impairment_loss_amount equals $5,000.00
  definition result.income_not_yet_integrated equals $2,000.00
  assertion result.deductible_impairment_loss = $3,000.00

#[test]
declaration scope Test_Lis_Deterioro_Aplazado_Igual_Al_No_Integrado:
  output result scope Lis_taxable_base.LisDeferredInstalmentCreditImpairment

scope Test_Lis_Deterioro_Aplazado_Igual_Al_No_Integrado:
  definition result.impairment_loss_amount equals $5,000.00
  definition result.income_not_yet_integrated equals $5,000.00
  assertion result.deductible_impairment_loss = $0.00

#[test]
declaration scope Test_Lis_Deterioro_Aplazado_Menor_Que_El_No_Integrado:
  output result scope Lis_taxable_base.LisDeferredInstalmentCreditImpairment

scope Test_Lis_Deterioro_Aplazado_Menor_Que_El_No_Integrado:
  definition result.impairment_loss_amount equals $2,000.00
  definition result.income_not_yet_integrated equals $5,000.00
  assertion result.deductible_impairment_loss = $0.00

#[test]
declaration scope Test_Lis_Deterioro_Aplazado_Importes_En_Cero:
  output result scope Lis_taxable_base.LisDeferredInstalmentCreditImpairment

scope Test_Lis_Deterioro_Aplazado_Importes_En_Cero:
  definition result.impairment_loss_amount equals $0.00
  definition result.income_not_yet_integrated equals $0.00
  assertion result.deductible_impairment_loss = $0.00

```

## 4. Art. 11.3.1.º, 11.5 y 11.6 — inscripción contable y reversión

El gasto no imputado contablemente no es deducible, salvo los elementos de amortización libre o
acelerada; el gasto imputado sí lo es. La reversión de un gasto no deducible no se integra y la de un
deterioro deducible se imputa al período (notas 6, 7 y 14).

```catala

#[test]
declaration scope Test_Lis_Imputacion_Gasto_Imputado_Contablemente:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Lis_Imputacion_Gasto_Imputado_Contablemente:
  definition result.expense_amount equals $1,000.00
  definition result.expense_recorded_in_profit_and_loss_account equals true
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.reversal_amount equals $500.00
  definition result.reversal_of_non_deductible_expense equals false
  assertion result.deductible_expense = $1,000.00
  assertion result.imputable_reversal_income = $500.00

#[test]
declaration scope Test_Lis_Imputacion_Gasto_No_Imputado:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Lis_Imputacion_Gasto_No_Imputado:
  # «No serán fiscalmente deducibles los gastos que no se hayan imputado contablemente».
  definition result.expense_amount equals $1,000.00
  definition result.expense_recorded_in_profit_and_loss_account equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.reversal_amount equals $0.00
  definition result.reversal_of_non_deductible_expense equals false
  assertion result.deductible_expense = $0.00
  assertion result.imputable_reversal_income = $0.00

#[test]
declaration scope Test_Lis_Imputacion_Amortizacion_Libre_No_Imputada:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Lis_Imputacion_Amortizacion_Libre_No_Imputada:
  # «a excepción de lo previsto en esta Ley respecto de los elementos patrimoniales que puedan
  # amortizarse libremente o de forma acelerada».
  definition result.expense_amount equals $1,000.00
  definition result.expense_recorded_in_profit_and_loss_account equals false
  definition result.freely_or_accelerated_depreciable_asset equals true
  definition result.reversal_amount equals $0.00
  definition result.reversal_of_non_deductible_expense equals false
  assertion result.deductible_expense = $1,000.00

#[test]
declaration scope Test_Lis_Imputacion_Reversion_De_Gasto_No_Deducible:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Lis_Imputacion_Reversion_De_Gasto_No_Deducible:
  # Art. 11.5: «No se integrará en la base imponible la reversión de gastos que no hayan sido
  # fiscalmente deducibles».
  definition result.expense_amount equals $1,000.00
  definition result.expense_recorded_in_profit_and_loss_account equals true
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.reversal_amount equals $500.00
  definition result.reversal_of_non_deductible_expense equals true
  assertion result.deductible_expense = $1,000.00
  assertion result.imputable_reversal_income = $0.00

#[test]
declaration scope Test_Lis_Imputacion_Importes_En_Cero:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_Lis_Imputacion_Importes_En_Cero:
  definition result.expense_amount equals $0.00
  definition result.expense_recorded_in_profit_and_loss_account equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.reversal_amount equals $0.00
  definition result.reversal_of_non_deductible_expense equals true
  assertion result.deductible_expense = $0.00
  assertion result.imputable_reversal_income = $0.00
```
