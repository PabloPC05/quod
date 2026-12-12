> Using Lis_provisions

# Tests (Coder) — W4-IS-02 Provisiones y otros gastos: gastos no deducibles y límite de la provisión por garantías

Cubre los dos `scope` del módulo: la calificación del gasto del período de los apartados 1 a 6
(`LisProvisionDeduction`) y el techo del saldo de la provisión por garantías del art. 14.9
(`LisWarrantyProvisionLimit`).

Umbrales del backlog, con sus literales:

- **$0.** El reparto del art. 14.1 a 14.6 no acota ningún importe en `$0` (ADR 023 §2), así que el
  umbral se prueba en los dos lados del reparto y en el céntimo siguiente: una dotación de `$0.00`
  reparte `$0.00` y `$0.00`, y una de `$0.01` reparte `$0.01` y `$0.00` en la clase deducible y
  `$0.00` y `$0.01` en la no deducible. En el art. 14.9 el techo se acota en `$0.00`: `$10.00` de
  ventas vivas con un cociente de `0,0005` da `$0.01` y `$9.98` da `$0.00`.
- **0 %.** Sin ventas con garantías en el período ni en los dos anteriores el cociente vale `0 %` y
  el techo `$0.00` (ADR 023 §6); con gastos de garantías nulos en los tres períodos el cociente
  también es `0 %`. La proporción es `internal`, así que el 0 % se comprueba por su consecuencia:
  el techo nulo con ventas con garantías vivas positivas.

Los trece casos del art. 14.9 son los de ADR 023 §1.1, recalculados a mano desde el texto fijado:
discriminan el cociente único entre dos agregados de tres períodos de tres cocientes anuales, el
redondeo al céntimo con la mitad al alza (`$10.00 × 0,0005 = $0.005` sube a `$0.01` y
`$9.98 × 0,0005 = $0.004990` baja a `$0.00`) y la proporción superior al 100 por ciento.

## 1. Artículo 14.1 a 14.6 — calificación del gasto del período

```catala
#[test]
declaration scope Test_Lis_Provisiones_14_1_Provision_De_Planes_De_Pensiones:
  output result scope Lis_provisions.LisProvisionDeduction

scope Test_Lis_Provisiones_14_1_Provision_De_Planes_De_Pensiones:
  definition result.provision_expense_amount equals $1,000.00
  definition result.provision_class equals PensionPlanContingencyProvision
  definition result.contributions_meet_article_14_2_requirements equals false
  definition result.environmental_plan_approved_by_tax_administration equals false
  definition result.equity_instruments_delivered_to_employees equals false
  definition result.restructuring_refers_to_legal_or_contractual_obligations equals false
  assertion result.deductible_provision_expense = $0.00
  assertion result.non_deductible_provision_expense = $1,000.00

# La excepción del art. 14.2 no alcanza a la provisión del art. 14.1: el párrafo segundo del
# apartado 1 aplaza la deducción al período en que se abonen las prestaciones (ADR 023, nota 1).
#[test]
declaration scope Test_Lis_Provisiones_14_1_Provision_Con_Requisitos_Del_14_2:
  output result scope Lis_provisions.LisProvisionDeduction

scope Test_Lis_Provisiones_14_1_Provision_Con_Requisitos_Del_14_2:
  definition result.provision_expense_amount equals $1,000.00
  definition result.provision_class equals PensionPlanContingencyProvision
  definition result.contributions_meet_article_14_2_requirements equals true
  definition result.environmental_plan_approved_by_tax_administration equals false
  definition result.equity_instruments_delivered_to_employees equals false
  definition result.restructuring_refers_to_legal_or_contractual_obligations equals false
  assertion result.deductible_provision_expense = $0.00
  assertion result.non_deductible_provision_expense = $1,000.00

#[test]
declaration scope Test_Lis_Provisiones_14_2_Retribucion_Sin_Requisitos:
  output result scope Lis_provisions.LisProvisionDeduction

scope Test_Lis_Provisiones_14_2_Retribucion_Sin_Requisitos:
  definition result.provision_expense_amount equals $1,000.00
  definition result.provision_class equals LongTermEmployeeBenefit
  definition result.contributions_meet_article_14_2_requirements equals false
  definition result.environmental_plan_approved_by_tax_administration equals false
  definition result.equity_instruments_delivered_to_employees equals false
  definition result.restructuring_refers_to_legal_or_contractual_obligations equals false
  assertion result.deductible_provision_expense = $0.00
  assertion result.non_deductible_provision_expense = $1,000.00

#[test]
declaration scope Test_Lis_Provisiones_14_2_Retribucion_Con_Requisitos:
  output result scope Lis_provisions.LisProvisionDeduction

scope Test_Lis_Provisiones_14_2_Retribucion_Con_Requisitos:
  definition result.provision_expense_amount equals $1,000.00
  definition result.provision_class equals LongTermEmployeeBenefit
  definition result.contributions_meet_article_14_2_requirements equals true
  definition result.environmental_plan_approved_by_tax_administration equals false
  definition result.equity_instruments_delivered_to_employees equals false
  definition result.restructuring_refers_to_legal_or_contractual_obligations equals false
  assertion result.deductible_provision_expense = $1,000.00
  assertion result.non_deductible_provision_expense = $0.00

#[test]
declaration scope Test_Lis_Provisiones_14_3_A_Obligacion_Implicita:
  output result scope Lis_provisions.LisProvisionDeduction

scope Test_Lis_Provisiones_14_3_A_Obligacion_Implicita:
  definition result.provision_expense_amount equals $1,000.00
  definition result.provision_class equals ImplicitOrTacitObligationProvision
  definition result.contributions_meet_article_14_2_requirements equals true
  definition result.environmental_plan_approved_by_tax_administration equals true
  definition result.equity_instruments_delivered_to_employees equals true
  definition result.restructuring_refers_to_legal_or_contractual_obligations equals true
  assertion result.deductible_provision_expense = $0.00
  assertion result.non_deductible_provision_expense = $1,000.00

#[test]
declaration scope Test_Lis_Provisiones_14_3_B_Contrato_Oneroso:
  output result scope Lis_provisions.LisProvisionDeduction

scope Test_Lis_Provisiones_14_3_B_Contrato_Oneroso:
  definition result.provision_expense_amount equals $1,000.00
  definition result.provision_class equals OnerousContractProvision
  definition result.contributions_meet_article_14_2_requirements equals true
  definition result.environmental_plan_approved_by_tax_administration equals true
  definition result.equity_instruments_delivered_to_employees equals true
  definition result.restructuring_refers_to_legal_or_contractual_obligations equals true
  assertion result.deductible_provision_expense = $0.00
  assertion result.non_deductible_provision_expense = $1,000.00

#[test]
declaration scope Test_Lis_Provisiones_14_3_C_Reestructuracion_Tacita:
  output result scope Lis_provisions.LisProvisionDeduction

scope Test_Lis_Provisiones_14_3_C_Reestructuracion_Tacita:
  definition result.provision_expense_amount equals $1,000.00
  definition result.provision_class equals RestructuringProvision
  definition result.contributions_meet_article_14_2_requirements equals false
  definition result.environmental_plan_approved_by_tax_administration equals false
  definition result.equity_instruments_delivered_to_employees equals false
  definition result.restructuring_refers_to_legal_or_contractual_obligations equals false
  assertion result.deductible_provision_expense = $0.00
  assertion result.non_deductible_provision_expense = $1,000.00

# La excepción de la letra c): con obligación legal o contractual el gasto queda fuera del
# supuesto del apartado 3 y se califica por la regla general (ADR 023 §5).
#[test]
declaration scope Test_Lis_Provisiones_14_3_C_Reestructuracion_Legal_O_Contractual:
  output result scope Lis_provisions.LisProvisionDeduction

scope Test_Lis_Provisiones_14_3_C_Reestructuracion_Legal_O_Contractual:
  definition result.provision_expense_amount equals $1,000.00
  definition result.provision_class equals RestructuringProvision
  definition result.contributions_meet_article_14_2_requirements equals false
  definition result.environmental_plan_approved_by_tax_administration equals false
  definition result.equity_instruments_delivered_to_employees equals false
  definition result.restructuring_refers_to_legal_or_contractual_obligations equals true
  assertion result.deductible_provision_expense = $1,000.00
  assertion result.non_deductible_provision_expense = $0.00

#[test]
declaration scope Test_Lis_Provisiones_14_3_D_Devoluciones_De_Ventas:
  output result scope Lis_provisions.LisProvisionDeduction

scope Test_Lis_Provisiones_14_3_D_Devoluciones_De_Ventas:
  definition result.provision_expense_amount equals $1,000.00
  definition result.provision_class equals SalesReturnRiskProvision
  definition result.contributions_meet_article_14_2_requirements equals true
  definition result.environmental_plan_approved_by_tax_administration equals true
  definition result.equity_instruments_delivered_to_employees equals true
  definition result.restructuring_refers_to_legal_or_contractual_obligations equals true
  assertion result.deductible_provision_expense = $0.00
  assertion result.non_deductible_provision_expense = $1,000.00

# Art. 14.3.e): el pago satisfecho en efectivo es siempre no deducible. La entrega de instrumentos
# no lo convierte en el gasto del art. 14.6, que es otro gasto (ADR 023 §3).
#[test]
declaration scope Test_Lis_Provisiones_14_3_E_Pago_En_Efectivo:
  output result scope Lis_provisions.LisProvisionDeduction

scope Test_Lis_Provisiones_14_3_E_Pago_En_Efectivo:
  definition result.provision_expense_amount equals $1,000.00
  definition result.provision_class equals CashSettledShareBasedPaymentExpense
  definition result.contributions_meet_article_14_2_requirements equals true
  definition result.environmental_plan_approved_by_tax_administration equals true
  definition result.equity_instruments_delivered_to_employees equals true
  definition result.restructuring_refers_to_legal_or_contractual_obligations equals true
  assertion result.deductible_provision_expense = $0.00
  assertion result.non_deductible_provision_expense = $1,000.00

# Art. 14.6: el gasto es deducible «cuando se produzca esta entrega», no en el devengo contable.
#[test]
declaration scope Test_Lis_Provisiones_14_6_Sin_Entrega_De_Instrumentos:
  output result scope Lis_provisions.LisProvisionDeduction

scope Test_Lis_Provisiones_14_6_Sin_Entrega_De_Instrumentos:
  definition result.provision_expense_amount equals $1,000.00
  definition result.provision_class equals EquitySettledShareBasedPaymentExpense
  definition result.contributions_meet_article_14_2_requirements equals true
  definition result.environmental_plan_approved_by_tax_administration equals true
  definition result.equity_instruments_delivered_to_employees equals false
  definition result.restructuring_refers_to_legal_or_contractual_obligations equals true
  assertion result.deductible_provision_expense = $0.00
  assertion result.non_deductible_provision_expense = $1,000.00

#[test]
declaration scope Test_Lis_Provisiones_14_6_Con_Entrega_De_Instrumentos:
  output result scope Lis_provisions.LisProvisionDeduction

scope Test_Lis_Provisiones_14_6_Con_Entrega_De_Instrumentos:
  definition result.provision_expense_amount equals $1,000.00
  definition result.provision_class equals EquitySettledShareBasedPaymentExpense
  definition result.contributions_meet_article_14_2_requirements equals false
  definition result.environmental_plan_approved_by_tax_administration equals false
  definition result.equity_instruments_delivered_to_employees equals true
  definition result.restructuring_refers_to_legal_or_contractual_obligations equals false
  assertion result.deductible_provision_expense = $1,000.00
  assertion result.non_deductible_provision_expense = $0.00

#[test]
declaration scope Test_Lis_Provisiones_14_4_Sin_Plan_Aceptado:
  output result scope Lis_provisions.LisProvisionDeduction

scope Test_Lis_Provisiones_14_4_Sin_Plan_Aceptado:
  definition result.provision_expense_amount equals $1,000.00
  definition result.provision_class equals EnvironmentalActionExpense
  definition result.contributions_meet_article_14_2_requirements equals false
  definition result.environmental_plan_approved_by_tax_administration equals false
  definition result.equity_instruments_delivered_to_employees equals false
  definition result.restructuring_refers_to_legal_or_contractual_obligations equals false
  assertion result.deductible_provision_expense = $0.00
  assertion result.non_deductible_provision_expense = $1,000.00

#[test]
declaration scope Test_Lis_Provisiones_14_4_Con_Plan_Aceptado:
  output result scope Lis_provisions.LisProvisionDeduction

scope Test_Lis_Provisiones_14_4_Con_Plan_Aceptado:
  definition result.provision_expense_amount equals $1,000.00
  definition result.provision_class equals EnvironmentalActionExpense
  definition result.contributions_meet_article_14_2_requirements equals false
  definition result.environmental_plan_approved_by_tax_administration equals true
  definition result.equity_instruments_delivered_to_employees equals false
  definition result.restructuring_refers_to_legal_or_contractual_obligations equals false
  assertion result.deductible_provision_expense = $1,000.00
  assertion result.non_deductible_provision_expense = $0.00
```

## 2. Artículo 14 — frontera del umbral `$0` en el reparto

El artículo no acota el reparto en `$0` (ADR 023 §2), así que la frontera se prueba con la dotación
nula, con el céntimo siguiente y con los dos signos de la dotación en la clase deducible y en la no
deducible. Las dos salidas suman siempre la dotación del período.

```catala
#[test]
declaration scope Test_Lis_Provisiones_Frontera_Dotacion_Nula_Clase_Deducible:
  output result scope Lis_provisions.LisProvisionDeduction

scope Test_Lis_Provisiones_Frontera_Dotacion_Nula_Clase_Deducible:
  definition result.provision_expense_amount equals $0.00
  definition result.provision_class equals EnvironmentalActionExpense
  definition result.contributions_meet_article_14_2_requirements equals false
  definition result.environmental_plan_approved_by_tax_administration equals true
  definition result.equity_instruments_delivered_to_employees equals false
  definition result.restructuring_refers_to_legal_or_contractual_obligations equals false
  assertion result.deductible_provision_expense = $0.00
  assertion result.non_deductible_provision_expense = $0.00

#[test]
declaration scope Test_Lis_Provisiones_Frontera_Centimo_Clase_Deducible:
  output result scope Lis_provisions.LisProvisionDeduction

scope Test_Lis_Provisiones_Frontera_Centimo_Clase_Deducible:
  definition result.provision_expense_amount equals $0.01
  definition result.provision_class equals EnvironmentalActionExpense
  definition result.contributions_meet_article_14_2_requirements equals false
  definition result.environmental_plan_approved_by_tax_administration equals true
  definition result.equity_instruments_delivered_to_employees equals false
  definition result.restructuring_refers_to_legal_or_contractual_obligations equals false
  assertion result.deductible_provision_expense = $0.01
  assertion result.non_deductible_provision_expense = $0.00

#[test]
declaration scope Test_Lis_Provisiones_Frontera_Dotacion_Nula_Clase_No_Deducible:
  output result scope Lis_provisions.LisProvisionDeduction

scope Test_Lis_Provisiones_Frontera_Dotacion_Nula_Clase_No_Deducible:
  definition result.provision_expense_amount equals $0.00
  definition result.provision_class equals ImplicitOrTacitObligationProvision
  definition result.contributions_meet_article_14_2_requirements equals false
  definition result.environmental_plan_approved_by_tax_administration equals false
  definition result.equity_instruments_delivered_to_employees equals false
  definition result.restructuring_refers_to_legal_or_contractual_obligations equals false
  assertion result.deductible_provision_expense = $0.00
  assertion result.non_deductible_provision_expense = $0.00

#[test]
declaration scope Test_Lis_Provisiones_Frontera_Centimo_Clase_No_Deducible:
  output result scope Lis_provisions.LisProvisionDeduction

scope Test_Lis_Provisiones_Frontera_Centimo_Clase_No_Deducible:
  definition result.provision_expense_amount equals $0.01
  definition result.provision_class equals ImplicitOrTacitObligationProvision
  definition result.contributions_meet_article_14_2_requirements equals false
  definition result.environmental_plan_approved_by_tax_administration equals false
  definition result.equity_instruments_delivered_to_employees equals false
  definition result.restructuring_refers_to_legal_or_contractual_obligations equals false
  assertion result.deductible_provision_expense = $0.00
  assertion result.non_deductible_provision_expense = $0.01

# Reversión de una provisión (dotación negativa) en una clase deducible: llega con su signo, que es
# lo que el art. 11.5 necesita para no integrarla en la base (ADR 023 §2.3).
#[test]
declaration scope Test_Lis_Provisiones_Reversion_Clase_Deducible:
  output result scope Lis_provisions.LisProvisionDeduction

scope Test_Lis_Provisiones_Reversion_Clase_Deducible:
  definition result.provision_expense_amount equals -$1,234.56
  definition result.provision_class equals EnvironmentalActionExpense
  definition result.contributions_meet_article_14_2_requirements equals false
  definition result.environmental_plan_approved_by_tax_administration equals true
  definition result.equity_instruments_delivered_to_employees equals false
  definition result.restructuring_refers_to_legal_or_contractual_obligations equals false
  assertion result.deductible_provision_expense = -$1,234.56
  assertion result.non_deductible_provision_expense = $0.00

#[test]
declaration scope Test_Lis_Provisiones_Reversion_Clase_No_Deducible:
  output result scope Lis_provisions.LisProvisionDeduction

scope Test_Lis_Provisiones_Reversion_Clase_No_Deducible:
  definition result.provision_expense_amount equals -$1,234.56
  definition result.provision_class equals SalesReturnRiskProvision
  definition result.contributions_meet_article_14_2_requirements equals false
  definition result.environmental_plan_approved_by_tax_administration equals false
  definition result.equity_instruments_delivered_to_employees equals false
  definition result.restructuring_refers_to_legal_or_contractual_obligations equals false
  assertion result.deductible_provision_expense = $0.00
  assertion result.non_deductible_provision_expense = -$1,234.56

#[test]
declaration scope Test_Lis_Provisiones_Reversion_De_Un_Centimo_Clase_Deducible:
  output result scope Lis_provisions.LisProvisionDeduction

scope Test_Lis_Provisiones_Reversion_De_Un_Centimo_Clase_Deducible:
  definition result.provision_expense_amount equals -$0.01
  definition result.provision_class equals EnvironmentalActionExpense
  definition result.contributions_meet_article_14_2_requirements equals false
  definition result.environmental_plan_approved_by_tax_administration equals true
  definition result.equity_instruments_delivered_to_employees equals false
  definition result.restructuring_refers_to_legal_or_contractual_obligations equals false
  assertion result.deductible_provision_expense = -$0.01
  assertion result.non_deductible_provision_expense = $0.00

#[test]
declaration scope Test_Lis_Provisiones_Reversion_De_Un_Centimo_Clase_No_Deducible:
  output result scope Lis_provisions.LisProvisionDeduction

scope Test_Lis_Provisiones_Reversion_De_Un_Centimo_Clase_No_Deducible:
  definition result.provision_expense_amount equals -$0.01
  definition result.provision_class equals SalesReturnRiskProvision
  definition result.contributions_meet_article_14_2_requirements equals false
  definition result.environmental_plan_approved_by_tax_administration equals false
  definition result.equity_instruments_delivered_to_employees equals false
  definition result.restructuring_refers_to_legal_or_contractual_obligations equals false
  assertion result.deductible_provision_expense = $0.00
  assertion result.non_deductible_provision_expense = -$0.01
```

## 3. Artículo 14.9 — techo del saldo de la provisión por garantías

```catala
#[test]
declaration scope Test_Lis_Provisiones_14_9_Proporcion_3_Por_Ciento:
  output result scope Lis_provisions.LisWarrantyProvisionLimit

scope Test_Lis_Provisiones_14_9_Proporcion_3_Por_Ciento:
  definition result.live_sales_with_warranty equals $1,000,000.00
  definition result.warranty_expenses_in_period_and_previous_two equals $12,000.00
  definition result.sales_with_warranty_in_period_and_previous_two equals $400,000.00
  assertion result.maximum_warranty_provision_balance = $30,000.00

# Discrimina el cociente único entre dos agregados de tres períodos (1/30 = 3,333 %) de una
# proporción redondeada antes de aplicarla: 30.000,00 frente a 33.333,33 (ADR 023 §1.1).
#[test]
declaration scope Test_Lis_Provisiones_14_9_Proporcion_Un_Trigésimo:
  output result scope Lis_provisions.LisWarrantyProvisionLimit

scope Test_Lis_Provisiones_14_9_Proporcion_Un_Trigésimo:
  definition result.live_sales_with_warranty equals $1,000,000.00
  definition result.warranty_expenses_in_period_and_previous_two equals $10,000.00
  definition result.sales_with_warranty_in_period_and_previous_two equals $300,000.00
  assertion result.maximum_warranty_provision_balance = $33,333.33

#[test]
declaration scope Test_Lis_Provisiones_14_9_Ventas_Vivas_Con_Centimos:
  output result scope Lis_provisions.LisWarrantyProvisionLimit

scope Test_Lis_Provisiones_14_9_Ventas_Vivas_Con_Centimos:
  definition result.live_sales_with_warranty equals $1,234.56
  definition result.warranty_expenses_in_period_and_previous_two equals $12,000.00
  definition result.sales_with_warranty_in_period_and_previous_two equals $400,000.00
  assertion result.maximum_warranty_provision_balance = $37.04

# 10,00 × 0,0005 = 0,005: la mitad sube al céntimo superior (ADR 003 §3.d.1 y ADR 023 §1.1).
#[test]
declaration scope Test_Lis_Provisiones_14_9_Frontera_Centimo_Al_Alza:
  output result scope Lis_provisions.LisWarrantyProvisionLimit

scope Test_Lis_Provisiones_14_9_Frontera_Centimo_Al_Alza:
  definition result.live_sales_with_warranty equals $10.00
  definition result.warranty_expenses_in_period_and_previous_two equals $200.00
  definition result.sales_with_warranty_in_period_and_previous_two equals $400,000.00
  assertion result.maximum_warranty_provision_balance = $0.01

# 9,98 × 0,0005 = 0,004990: por debajo de la mitad se queda en cero. Es la frontera de `$0.00` por
# el lado de abajo, con ventas con garantías vivas positivas.
#[test]
declaration scope Test_Lis_Provisiones_14_9_Frontera_Centimo_Al_Baja:
  output result scope Lis_provisions.LisWarrantyProvisionLimit

scope Test_Lis_Provisiones_14_9_Frontera_Centimo_Al_Baja:
  definition result.live_sales_with_warranty equals $9.98
  definition result.warranty_expenses_in_period_and_previous_two equals $200.00
  definition result.sales_with_warranty_in_period_and_previous_two equals $400,000.00
  assertion result.maximum_warranty_provision_balance = $0.00

#[test]
declaration scope Test_Lis_Provisiones_14_9_Frontera_Centimo_Al_Alza_Con_Diez_Centimos:
  output result scope Lis_provisions.LisWarrantyProvisionLimit

scope Test_Lis_Provisiones_14_9_Frontera_Centimo_Al_Alza_Con_Diez_Centimos:
  definition result.live_sales_with_warranty equals $10.02
  definition result.warranty_expenses_in_period_and_previous_two equals $200.00
  definition result.sales_with_warranty_in_period_and_previous_two equals $400,000.00
  assertion result.maximum_warranty_provision_balance = $0.01

# Frontera `$0` del techo por el lado de las ventas con garantías vivas: sin ventas vivas el saldo
# máximo es `$0.00` aunque la proporción sea del 3 por ciento.
#[test]
declaration scope Test_Lis_Provisiones_14_9_Sin_Ventas_Vivas:
  output result scope Lis_provisions.LisWarrantyProvisionLimit

scope Test_Lis_Provisiones_14_9_Sin_Ventas_Vivas:
  definition result.live_sales_with_warranty equals $0.00
  definition result.warranty_expenses_in_period_and_previous_two equals $12,000.00
  definition result.sales_with_warranty_in_period_and_previous_two equals $400,000.00
  assertion result.maximum_warranty_provision_balance = $0.00

#[test]
declaration scope Test_Lis_Provisiones_14_9_Frontera_Centimo_De_Ventas_Vivas:
  output result scope Lis_provisions.LisWarrantyProvisionLimit

scope Test_Lis_Provisiones_14_9_Frontera_Centimo_De_Ventas_Vivas:
  definition result.live_sales_with_warranty equals $0.01
  definition result.warranty_expenses_in_period_and_previous_two equals $200,000.00
  definition result.sales_with_warranty_in_period_and_previous_two equals $400,000.00
  assertion result.maximum_warranty_provision_balance = $0.01

#[test]
declaration scope Test_Lis_Provisiones_14_9_Un_Centimo_De_Ventas_Vivas_Con_Proporcion_Baja:
  output result scope Lis_provisions.LisWarrantyProvisionLimit

scope Test_Lis_Provisiones_14_9_Un_Centimo_De_Ventas_Vivas_Con_Proporcion_Baja:
  definition result.live_sales_with_warranty equals $0.01
  definition result.warranty_expenses_in_period_and_previous_two equals $12,000.00
  definition result.sales_with_warranty_in_period_and_previous_two equals $400,000.00
  assertion result.maximum_warranty_provision_balance = $0.00

# Umbral `0 %`: con gastos de garantías nulos en los tres períodos el cociente es `0 %` y el techo
# `$0.00` aunque haya ventas con garantías vivas positivas (ADR 023 §6).
#[test]
declaration scope Test_Lis_Provisiones_14_9_Proporcion_Nula_Por_Gastos:
  output result scope Lis_provisions.LisWarrantyProvisionLimit

scope Test_Lis_Provisiones_14_9_Proporcion_Nula_Por_Gastos:
  definition result.live_sales_with_warranty equals $1,000,000.00
  definition result.warranty_expenses_in_period_and_previous_two equals $0.00
  definition result.sales_with_warranty_in_period_and_previous_two equals $400,000.00
  assertion result.maximum_warranty_provision_balance = $0.00

# Umbral `0 %` por el divisor del ticket: sin ventas con garantías en el período ni en los dos
# anteriores (divisor cero) la proporción vale `0 %` y el techo `$0.00` (ADR 023 §6).
#[test]
declaration scope Test_Lis_Provisiones_14_9_Divisor_Cero:
  output result scope Lis_provisions.LisWarrantyProvisionLimit

scope Test_Lis_Provisiones_14_9_Divisor_Cero:
  definition result.live_sales_with_warranty equals $1,000,000.00
  definition result.warranty_expenses_in_period_and_previous_two equals $12,000.00
  definition result.sales_with_warranty_in_period_and_previous_two equals $0
  assertion result.maximum_warranty_provision_balance = $0.00

# El céntimo siguiente al divisor cero: con un céntimo de ventas en los tres períodos la proporción
# deja de ser nula y el techo se dispara, porque el precepto no acota la proporción en `[0, 1]`.
#[test]
declaration scope Test_Lis_Provisiones_14_9_Divisor_De_Un_Centimo:
  output result scope Lis_provisions.LisWarrantyProvisionLimit

scope Test_Lis_Provisiones_14_9_Divisor_De_Un_Centimo:
  definition result.live_sales_with_warranty equals $1.00
  definition result.warranty_expenses_in_period_and_previous_two equals $12,000.00
  definition result.sales_with_warranty_in_period_and_previous_two equals $0.01
  assertion result.maximum_warranty_provision_balance = $1,200,000.00

# Una proporción superior al 100 por ciento no se acota en `[0, 1]`: 500.000 ÷ 400.000 = 1,25 sobre
# 1.000.000 de ventas vivas da 1.250.000,00 (ADR 023 §1.3).
#[test]
declaration scope Test_Lis_Provisiones_14_9_Proporcion_Superior_A_La_Unidad:
  output result scope Lis_provisions.LisWarrantyProvisionLimit

scope Test_Lis_Provisiones_14_9_Proporcion_Superior_A_La_Unidad:
  definition result.live_sales_with_warranty equals $1,000,000.00
  definition result.warranty_expenses_in_period_and_previous_two equals $500,000.00
  definition result.sales_with_warranty_in_period_and_previous_two equals $400,000.00
  assertion result.maximum_warranty_provision_balance = $1,250,000.00

# Gastos de garantías negativos (una reversión del llamador): el cociente sale negativo y el techo
# se acota en `$0.00` después de convertir a `money` (ADR 023 §1.3).
#[test]
declaration scope Test_Lis_Provisiones_14_9_Gastos_Negativos:
  output result scope Lis_provisions.LisWarrantyProvisionLimit

scope Test_Lis_Provisiones_14_9_Gastos_Negativos:
  definition result.live_sales_with_warranty equals $1,000,000.00
  definition result.warranty_expenses_in_period_and_previous_two equals -$12,000.00
  definition result.sales_with_warranty_in_period_and_previous_two equals $400,000.00
  assertion result.maximum_warranty_provision_balance = $0.00

#[test]
declaration scope Test_Lis_Provisiones_14_9_Gastos_Iguales_A_Ventas_De_Un_Centimo:
  output result scope Lis_provisions.LisWarrantyProvisionLimit

scope Test_Lis_Provisiones_14_9_Gastos_Iguales_A_Ventas_De_Un_Centimo:
  definition result.live_sales_with_warranty equals $1,000,000.00
  definition result.warranty_expenses_in_period_and_previous_two equals $0.01
  definition result.sales_with_warranty_in_period_and_previous_two equals $0.01
  assertion result.maximum_warranty_provision_balance = $1,000,000.00

# Proporción del 0,01 por ciento: 40,00 ÷ 400.000 sobre 1.000.000 de ventas vivas da 100,00.
#[test]
declaration scope Test_Lis_Provisiones_14_9_Proporcion_De_Cien_Milesima:
  output result scope Lis_provisions.LisWarrantyProvisionLimit

scope Test_Lis_Provisiones_14_9_Proporcion_De_Cien_Milesima:
  definition result.live_sales_with_warranty equals $1,000,000.00
  definition result.warranty_expenses_in_period_and_previous_two equals $40.00
  definition result.sales_with_warranty_in_period_and_previous_two equals $400,000.00
  assertion result.maximum_warranty_provision_balance = $100.00

# Todo nulo: sin ventas vivas y con los dos agregados de tres períodos a cero, el techo es `$0.00`.
#[test]
declaration scope Test_Lis_Provisiones_14_9_Todo_Nulo:
  output result scope Lis_provisions.LisWarrantyProvisionLimit

scope Test_Lis_Provisiones_14_9_Todo_Nulo:
  definition result.live_sales_with_warranty equals $0.00
  definition result.warranty_expenses_in_period_and_previous_two equals $0.00
  definition result.sales_with_warranty_in_period_and_previous_two equals $0.00
  assertion result.maximum_warranty_provision_balance = $0.00
```
