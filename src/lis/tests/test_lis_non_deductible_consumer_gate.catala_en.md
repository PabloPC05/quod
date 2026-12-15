> Using Lis_non_deductible_consumer_gate
> Using Lis_non_deductible_expenses

# Tests (Coder) — W4-IS-03 guarda ejecutable del consumidor del art. 15

Casos calculados a mano desde el texto fijado y la `catala-metadata` del módulo
`Lis_non_deductible_consumer_gate` (ADR 058). El fichero prueba la **guarda**, no el módulo del
art. 15: cuando el bloque se publica, las dos cuantías son las del `scope`
`Lis_non_deductible_expenses.LisNonDeductibleExpenses`, y cuando falta un hecho acreditado o la lista
está fuera de dominio, `outcome` es `Absent` y no hay ninguna cifra que leer.

Los cuatro hechos del consumidor y su caso de rechazo:

| Hecho | Entrada | Caso de rechazo |
| :--- | :--- | :--- |
| Gasto devengado positivo | `expenses` | importe negativo y lista sin importe positivo |
| INCN no negativa acreditada | `net_turnover_*` | `Unknown`, `NotAccredited` y cifra negativa |
| Sin reversión de valor razonable | `fair_value_reversal_absent` | `NotAccredited` y `Unknown` |
| Requisitos generales acreditados | `general_deductibility_requirements_accredited` | `Unknown` y `NotAccredited` |

Ningún caso asevera la base imponible del período ni la deducibilidad completa, y ninguno resuelve el
reparto del art. 11.5 ni el techo del 1 por ciento con INCN negativa: esas dudas (D-11 a D-13 y la de
ADR 039 §2) siguen abiertas con su severidad.

```catala

#[test]
declaration scope Test_W4IS03_Gate_Caso_Ordinario_Atenciones:
  output result scope Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerGate

scope Test_W4IS03_Gate_Caso_Ordinario_Atenciones:
  # Caso ordinario: atención a clientes por $1,000.00 con cifra de negocios de $50,000.00.
  # El techo del 1 por ciento (art. 15.e, párrafo tercero) es $500.00: no excluido $500.00 y
  # excluido $500.00, y las dos suman el importe entregado.
  definition result.expenses equals
    [
        Lis_non_deductible_expenses.LisExpenseItem {
          -- expense_amount: $1,000.00
          -- expense_class: GiftsAndLiberalities
          -- effective_transaction_proven: false
          -- valid_economic_reasons_proven: false
          -- is_customer_or_supplier_entertainment: true
          -- is_customary_personnel_expense: false
          -- is_sales_promotion_expense: false
          -- is_correlated_with_income: false
          -- is_high_management_director_remuneration: false
          -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $50,000.00
  definition result.net_turnover_accredited equals Accredited
  definition result.fair_value_reversal_absent equals Accredited
  definition result.general_deductibility_requirements_accredited equals Accredited
  assertion result.outcome =
    Present content (Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerAmounts {
      -- expenses_not_excluded_by_article_15: $500.00
      -- expenses_excluded_by_article_15: $500.00 })

#[test]
declaration scope Test_W4IS03_Gate_Multa_No_Excluida_Por_Clase:
  output result scope Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerGate

scope Test_W4IS03_Gate_Multa_No_Excluida_Por_Clase:
  # Art. 15.c): una multa de $300.00 está excluida por el art. 15 y la guarda no la convierte en
  # deducible: no excluida $0.00 y excluida $300.00.
  definition result.expenses equals
    [
        Lis_non_deductible_expenses.LisExpenseItem {
          -- expense_amount: $300.00
          -- expense_class: FinesAndPenalties
          -- effective_transaction_proven: false
          -- valid_economic_reasons_proven: false
          -- is_customer_or_supplier_entertainment: false
          -- is_customary_personnel_expense: false
          -- is_sales_promotion_expense: false
          -- is_correlated_with_income: false
          -- is_high_management_director_remuneration: false
          -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $10,000.00
  definition result.net_turnover_accredited equals Accredited
  definition result.fair_value_reversal_absent equals Accredited
  definition result.general_deductibility_requirements_accredited equals Accredited
  assertion result.outcome =
    Present content (Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerAmounts {
      -- expenses_not_excluded_by_article_15: $0.00
      -- expenses_excluded_by_article_15: $300.00 })

#[test]
declaration scope Test_W4IS03_Gate_Disminucion_Valor_Hasta_El_Incremento:
  output result scope Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerGate

scope Test_W4IS03_Gate_Disminucion_Valor_Hasta_El_Incremento:
  # Art. 15.l) con ADR 028 §7.2: disminución de $500.00 con incremento previo integrado de
  # $200.00. No excluida $200.00 y excluida $300.00; la guarda no altera el reparto del módulo.
  definition result.expenses equals
    [
        Lis_non_deductible_expenses.LisExpenseItem {
          -- expense_amount: $500.00
          -- expense_class: FairValueDecreases
          -- effective_transaction_proven: false
          -- valid_economic_reasons_proven: false
          -- is_customer_or_supplier_entertainment: false
          -- is_customary_personnel_expense: false
          -- is_sales_promotion_expense: false
          -- is_correlated_with_income: false
          -- is_high_management_director_remuneration: false
          -- prior_increase_in_taxable_base: $200.00 }]
  definition result.net_turnover_amount equals $100,000.00
  definition result.net_turnover_accredited equals Accredited
  definition result.fair_value_reversal_absent equals Accredited
  definition result.general_deductibility_requirements_accredited equals Accredited
  assertion result.outcome =
    Present content (Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerAmounts {
      -- expenses_not_excluded_by_article_15: $200.00
      -- expenses_excluded_by_article_15: $300.00 })

#[test]
declaration scope Test_W4IS03_Gate_Fila_Cero_No_Bloquea:
  output result scope Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerGate

scope Test_W4IS03_Gate_Fila_Cero_No_Bloquea:
  # Frontera del $0: una fila de importe cero no es un defecto y no bloquea el cálculo
  # ordinario. Con la atención de $1,000.00 y la fila a cero el resultado es el mismo que sin ella.
  definition result.expenses equals
    [
        Lis_non_deductible_expenses.LisExpenseItem {
          -- expense_amount: $1,000.00
          -- expense_class: GiftsAndLiberalities
          -- effective_transaction_proven: false
          -- valid_economic_reasons_proven: false
          -- is_customer_or_supplier_entertainment: true
          -- is_customary_personnel_expense: false
          -- is_sales_promotion_expense: false
          -- is_correlated_with_income: false
          -- is_high_management_director_remuneration: false
          -- prior_increase_in_taxable_base: $0.00 };
        Lis_non_deductible_expenses.LisExpenseItem {
          -- expense_amount: $0.00
          -- expense_class: OwnFundsRemuneration
          -- effective_transaction_proven: false
          -- valid_economic_reasons_proven: false
          -- is_customer_or_supplier_entertainment: false
          -- is_customary_personnel_expense: false
          -- is_sales_promotion_expense: false
          -- is_correlated_with_income: false
          -- is_high_management_director_remuneration: false
          -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $50,000.00
  definition result.net_turnover_accredited equals Accredited
  definition result.fair_value_reversal_absent equals Accredited
  definition result.general_deductibility_requirements_accredited equals Accredited
  assertion result.outcome =
    Present content (Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerAmounts {
      -- expenses_not_excluded_by_article_15: $500.00
      -- expenses_excluded_by_article_15: $500.00 })

#[test]
declaration scope Test_W4IS03_Gate_Importe_Negativo_Rechazo:
  output result scope Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerGate

scope Test_W4IS03_Gate_Importe_Negativo_Rechazo:
  # Un importe negativo no es un gasto devengado: es una reversión, y su reparto es de W4-IS-11
  # (art. 11.5). La guarda no lo acota en $0 como el módulo: no publica cifra.
  definition result.expenses equals
    [
        Lis_non_deductible_expenses.LisExpenseItem {
          -- expense_amount: -$100.00
          -- expense_class: FinesAndPenalties
          -- effective_transaction_proven: false
          -- valid_economic_reasons_proven: false
          -- is_customer_or_supplier_entertainment: false
          -- is_customary_personnel_expense: false
          -- is_sales_promotion_expense: false
          -- is_correlated_with_income: false
          -- is_high_management_director_remuneration: false
          -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $10,000.00
  definition result.net_turnover_accredited equals Accredited
  definition result.fair_value_reversal_absent equals Accredited
  definition result.general_deductibility_requirements_accredited equals Accredited
  assertion result.outcome = Absent

#[test]
declaration scope Test_W4IS03_Gate_INCN_Desconocida_Rechazo:
  output result scope Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerGate

scope Test_W4IS03_Gate_INCN_Desconocida_Rechazo:
  # Cifra de negocios desconocida: sin el hecho acreditado no hay techo del 1 por ciento que
  # leer. `Unknown` no cifra (art. 15.e, párrafo tercero).
  definition result.expenses equals
    [
        Lis_non_deductible_expenses.LisExpenseItem {
          -- expense_amount: $1,000.00
          -- expense_class: GiftsAndLiberalities
          -- effective_transaction_proven: false
          -- valid_economic_reasons_proven: false
          -- is_customer_or_supplier_entertainment: true
          -- is_customary_personnel_expense: false
          -- is_sales_promotion_expense: false
          -- is_correlated_with_income: false
          -- is_high_management_director_remuneration: false
          -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $50,000.00
  definition result.net_turnover_accredited equals Unknown
  definition result.fair_value_reversal_absent equals Accredited
  definition result.general_deductibility_requirements_accredited equals Accredited
  assertion result.outcome = Absent

#[test]
declaration scope Test_W4IS03_Gate_INCN_No_Acreditada_Rechazo:
  output result scope Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerGate

scope Test_W4IS03_Gate_INCN_No_Acreditada_Rechazo:
  # Cifra de negocios no acreditada: el llamador sabe que no la tiene determinada y la guarda
  # no la sustituye por cero ni por el importe de las atenciones.
  definition result.expenses equals
    [
        Lis_non_deductible_expenses.LisExpenseItem {
          -- expense_amount: $1,000.00
          -- expense_class: GiftsAndLiberalities
          -- effective_transaction_proven: false
          -- valid_economic_reasons_proven: false
          -- is_customer_or_supplier_entertainment: true
          -- is_customary_personnel_expense: false
          -- is_sales_promotion_expense: false
          -- is_correlated_with_income: false
          -- is_high_management_director_remuneration: false
          -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $50,000.00
  definition result.net_turnover_accredited equals NotAccredited
  definition result.fair_value_reversal_absent equals Accredited
  definition result.general_deductibility_requirements_accredited equals Accredited
  assertion result.outcome = Absent

#[test]
declaration scope Test_W4IS03_Gate_INCN_Negativa_Rechazo:
  output result scope Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerGate

scope Test_W4IS03_Gate_INCN_Negativa_Rechazo:
  # Cifra de negocios negativa acreditada: el techo del 1 por ciento no tiene lectura única
  # (ADR 039 §2, duda alta). La guarda rechaza el caso en vez de decidirlo.
  definition result.expenses equals
    [
        Lis_non_deductible_expenses.LisExpenseItem {
          -- expense_amount: $1,000.00
          -- expense_class: GiftsAndLiberalities
          -- effective_transaction_proven: false
          -- valid_economic_reasons_proven: false
          -- is_customer_or_supplier_entertainment: true
          -- is_customary_personnel_expense: false
          -- is_sales_promotion_expense: false
          -- is_correlated_with_income: false
          -- is_high_management_director_remuneration: false
          -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals -$1.00
  definition result.net_turnover_accredited equals Accredited
  definition result.fair_value_reversal_absent equals Accredited
  definition result.general_deductibility_requirements_accredited equals Accredited
  assertion result.outcome = Absent

#[test]
declaration scope Test_W4IS03_Gate_Reversion_No_Acreditada_Rechazo:
  output result scope Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerGate

scope Test_W4IS03_Gate_Reversion_No_Acreditada_Rechazo:
  # Reversión presente: el reparto del art. 11.5 está bloqueado en W4-IS-11 (ADR 039 §1 y §3).
  # Sin la ausencia acreditada no se publica exclusión del art. 15.
  definition result.expenses equals
    [
        Lis_non_deductible_expenses.LisExpenseItem {
          -- expense_amount: $1,000.00
          -- expense_class: GiftsAndLiberalities
          -- effective_transaction_proven: false
          -- valid_economic_reasons_proven: false
          -- is_customer_or_supplier_entertainment: true
          -- is_customary_personnel_expense: false
          -- is_sales_promotion_expense: false
          -- is_correlated_with_income: false
          -- is_high_management_director_remuneration: false
          -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $50,000.00
  definition result.net_turnover_accredited equals Accredited
  definition result.fair_value_reversal_absent equals NotAccredited
  definition result.general_deductibility_requirements_accredited equals Accredited
  assertion result.outcome = Absent

#[test]
declaration scope Test_W4IS03_Gate_Reversion_Desconocida_Rechazo:
  output result scope Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerGate

scope Test_W4IS03_Gate_Reversion_Desconocida_Rechazo:
  # Reversión desconocida: el llamador no sabe si hubo reversión. `Unknown` deja la salida en
  # `Absent`, igual que `NotAccredited`.
  definition result.expenses equals
    [
        Lis_non_deductible_expenses.LisExpenseItem {
          -- expense_amount: $500.00
          -- expense_class: FairValueDecreases
          -- effective_transaction_proven: false
          -- valid_economic_reasons_proven: false
          -- is_customer_or_supplier_entertainment: false
          -- is_customary_personnel_expense: false
          -- is_sales_promotion_expense: false
          -- is_correlated_with_income: false
          -- is_high_management_director_remuneration: false
          -- prior_increase_in_taxable_base: $200.00 }]
  definition result.net_turnover_amount equals $100,000.00
  definition result.net_turnover_accredited equals Accredited
  definition result.fair_value_reversal_absent equals Unknown
  definition result.general_deductibility_requirements_accredited equals Accredited
  assertion result.outcome = Absent

#[test]
declaration scope Test_W4IS03_Gate_Requisitos_Generales_Desconocidos_Rechazo:
  output result scope Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerGate

scope Test_W4IS03_Gate_Requisitos_Generales_Desconocidos_Rechazo:
  # Requisitos generales desconocidos: la inscripción contable del art. 11.3.1.º y la
  # calificación de la LSC no se calculan aquí. Sin el hecho acreditado no hay cifra.
  definition result.expenses equals
    [
        Lis_non_deductible_expenses.LisExpenseItem {
          -- expense_amount: $1,000.00
          -- expense_class: GiftsAndLiberalities
          -- effective_transaction_proven: false
          -- valid_economic_reasons_proven: false
          -- is_customer_or_supplier_entertainment: true
          -- is_customary_personnel_expense: false
          -- is_sales_promotion_expense: false
          -- is_correlated_with_income: false
          -- is_high_management_director_remuneration: false
          -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $50,000.00
  definition result.net_turnover_accredited equals Accredited
  definition result.fair_value_reversal_absent equals Accredited
  definition result.general_deductibility_requirements_accredited equals Unknown
  assertion result.outcome = Absent

#[test]
declaration scope Test_W4IS03_Gate_Requisitos_Generales_No_Acreditados_Rechazo:
  output result scope Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerGate

scope Test_W4IS03_Gate_Requisitos_Generales_No_Acreditados_Rechazo:
  # Requisitos generales no acreditados: el llamador sabe que falta el art. 11.3.1.º. «No
  # excluido por el art. 15» no es «deducible», así que no se publica ni la parte no excluida.
  definition result.expenses equals
    [
        Lis_non_deductible_expenses.LisExpenseItem {
          -- expense_amount: $1,000.00
          -- expense_class: OwnFundsRemuneration
          -- effective_transaction_proven: false
          -- valid_economic_reasons_proven: false
          -- is_customer_or_supplier_entertainment: false
          -- is_customary_personnel_expense: false
          -- is_sales_promotion_expense: false
          -- is_correlated_with_income: false
          -- is_high_management_director_remuneration: false
          -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $50,000.00
  definition result.net_turnover_accredited equals Accredited
  definition result.fair_value_reversal_absent equals Accredited
  definition result.general_deductibility_requirements_accredited equals NotAccredited
  assertion result.outcome = Absent

#[test]
declaration scope Test_W4IS03_Gate_Sin_Gasto_Positivo_Rechazo:
  output result scope Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerGate

scope Test_W4IS03_Gate_Sin_Gasto_Positivo_Rechazo:
  # Sin gasto del período: dos filas a cero no acreditan gasto devengado positivo y la lista
  # vacía tampoco. La guarda no publica cifra.
  definition result.expenses equals
    [
        Lis_non_deductible_expenses.LisExpenseItem {
          -- expense_amount: $0.00
          -- expense_class: OwnFundsRemuneration
          -- effective_transaction_proven: false
          -- valid_economic_reasons_proven: false
          -- is_customer_or_supplier_entertainment: false
          -- is_customary_personnel_expense: false
          -- is_sales_promotion_expense: false
          -- is_correlated_with_income: false
          -- is_high_management_director_remuneration: false
          -- prior_increase_in_taxable_base: $0.00 };
        Lis_non_deductible_expenses.LisExpenseItem {
          -- expense_amount: $0.00
          -- expense_class: FinesAndPenalties
          -- effective_transaction_proven: false
          -- valid_economic_reasons_proven: false
          -- is_customer_or_supplier_entertainment: false
          -- is_customary_personnel_expense: false
          -- is_sales_promotion_expense: false
          -- is_correlated_with_income: false
          -- is_high_management_director_remuneration: false
          -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $50,000.00
  definition result.net_turnover_accredited equals Accredited
  definition result.fair_value_reversal_absent equals Accredited
  definition result.general_deductibility_requirements_accredited equals Accredited
  assertion result.outcome = Absent

#[test]
declaration scope Test_W4IS03_Gate_Lista_Vacia_Rechazo:
  output result scope Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerGate

scope Test_W4IS03_Gate_Lista_Vacia_Rechazo:
  # Lista vacía: no hay gasto del período que acreditar, aunque los tres hechos estén
  # acreditados. `Absent` no es una cifra cero.
  definition result.expenses equals []
  definition result.net_turnover_amount equals $50,000.00
  definition result.net_turnover_accredited equals Accredited
  definition result.fair_value_reversal_absent equals Accredited
  definition result.general_deductibility_requirements_accredited equals Accredited
  assertion result.outcome = Absent
```
