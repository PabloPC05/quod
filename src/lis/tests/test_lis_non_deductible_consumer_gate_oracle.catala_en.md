> Using Lis_non_deductible_consumer_gate
> Using Lis_non_deductible_expenses

# Test (Oracle) — W4-IS-03-GATE Consumidor del art. 15: lista de gastos, no reversión y límite del 1 por ciento

Casos del Oracle (rol 4 de `AGENTS.md`) calculados a mano desde el texto fijado del art. 15 de la LIS
(`sources/lis_27_2014/2026/BOE-A-2014-12328.md`, líneas 676 a 706; el límite del 1 por ciento está en la
línea 688 y el ordinal 1.º de la letra i) en la línea 702), desde el art. 11.3.1.º (línea 408, «No serán
fiscalmente deducibles los gastos que no se hayan imputado contablemente en la cuenta de pérdidas y
ganancias») y desde la `catala-metadata` congelada que el contrato fija para
`Lis_non_deductible_consumer_gate`. Este fichero no se ha escrito mirando la implementación del Coder ni
sus tests: cada esperado se reconstruye desde el precepto y el contrato, y si un caso discrepa, el
hallazgo se escala como duda del Oracle.

Cómo se lee la `catala-metadata` de `Lis_non_deductible_expenses` que el consumidor reutiliza:

- `deducible_por_partida`: la letra a), b), c), d), f), k), m) y n) no admiten importe deducible
  (clases `OwnFundsRemuneration`, `CorporateIncomeTaxAccounting`, `FinesAndPenalties`, `GamblingLosses`,
  `ActsContraryToLegalOrder`, `EquityImpairmentLosses`, `DocumentedLegalActsDuty`,
  `Article38BisDeductedExpenses`); la letra e) deja deducible la atención a clientes o proveedores por su
  importe, sujeta al límite agregado del párrafo tercero; la letra g) deja deducible el gasto en paraíso
  fiscal solo si `effective_transaction_proven`; la letra h) solo si `valid_economic_reasons_proven`; y la
  letra l) solo hasta el incremento previo ya integrado en la base.
- `deducible = Σ deducible_por_partida − (Σ atenciones − min(Σ atenciones, límite))`, con
  `límite = max($0, $1.00 × (1% × cifra de negocios))` compuesto en `decimal` y convertido una sola vez.
- `no_deducible = Σ importes entregados − deducible`, de modo que las dos cuantías suman siempre el total.

Dominio de la guarda: `outcome` es `Present` solo si ningún `expense_amount` ni ningún
`prior_increase_in_taxable_base` es negativo, la cifra de negocios es mayor o igual que `$0.00` y los
cuatro hechos de acreditación son `Accredited`. `Present` con lista vacía acreditada publica `$0.00` y
`$0.00`: no se inventa un gasto.

Forma de los cuatro puntos de cada umbral: `0`, `u - $0.01`, `u` y `u + $0.01`, donde `u` es el límite
legal del precepto.

## 1. `LisNonDeductibleConsumerGate` — lista vacía y dominio de la cifra

### `Test_W4IS03ORACLE_Sin_Gastos_Cifra_Cero`

Lista de gastos vacía con la cifra de negocios en `$0.00` y los cuatro hechos acreditados. La lista vacía
acreditada no es un dato que falte: no hay gasto, la suma es `$0.00`, el límite del 1 por ciento es
`max($0, $1.00 × 1% × 0) = $0.00` y las dos cuantías son `$0.00`.
Cifra: `0 − 0 = 0`.

```catala
#[test]
declaration scope Test_W4IS03ORACLE_Sin_Gastos_Cifra_Cero:
  output result scope Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerGate

scope Test_W4IS03ORACLE_Sin_Gastos_Cifra_Cero:
  definition result.expenses equals []
  definition result.net_turnover_amount equals $0.00
  definition result.net_turnover_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.expenses_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.no_expense_reversal_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.general_deductibility_requirements_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Present content (Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerAmounts {
    -- expenses_not_excluded_by_article_15: $0.00
    -- expenses_excluded_by_article_15: $0.00 })
```

### `Test_W4IS03ORACLE_Lista_Vacia_Desconocida`

La misma lista vacía, pero el llamador no sabe si faltan gastos (`Unknown`). «No hay gastos» y «faltan
datos» son estados distintos: sin acreditación de la lista no se publica cifra. No hay aritmética que
hacer porque no hay `outcome`.

```catala
#[test]
declaration scope Test_W4IS03ORACLE_Lista_Vacia_Desconocida:
  output result scope Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerGate

scope Test_W4IS03ORACLE_Lista_Vacia_Desconocida:
  definition result.expenses equals []
  definition result.net_turnover_amount equals $10,000.00
  definition result.net_turnover_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.expenses_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Unknown
  definition result.no_expense_reversal_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.general_deductibility_requirements_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Absent
```

### `Test_W4IS03ORACLE_Lista_Vacia_No_Acreditada`

Igual que el anterior con la lista declarada `NotAccredited`: el llamador afirma que faltan gastos y la
guarda no puede publicar un cero que se leería como «no hay gasto».

```catala
#[test]
declaration scope Test_W4IS03ORACLE_Lista_Vacia_No_Acreditada:
  output result scope Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerGate

scope Test_W4IS03ORACLE_Lista_Vacia_No_Acreditada:
  definition result.expenses equals []
  definition result.net_turnover_amount equals $10,000.00
  definition result.net_turnover_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.expenses_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.NotAccredited
  definition result.no_expense_reversal_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.general_deductibility_requirements_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Absent
```

### `Test_W4IS03ORACLE_Cifra_Negativa_Centimo`

Cifra de negocios de `-$0.01` con todo lo demás acreditado. El umbral inferior de la magnitud auxiliar es
`$0`: un importe neto negativo de la cifra de negocios no existe y el `max($0, …)` del límite dejaría el
1 por ciento en `$0.00` sin que el llamador lo haya dicho. Fuera de dominio: `Absent`.

```catala
#[test]
declaration scope Test_W4IS03ORACLE_Cifra_Negativa_Centimo:
  output result scope Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerGate

scope Test_W4IS03ORACLE_Cifra_Negativa_Centimo:
  definition result.expenses equals []
  definition result.net_turnover_amount equals -$0.01
  definition result.net_turnover_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.expenses_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.no_expense_reversal_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.general_deductibility_requirements_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Absent
```

### `Test_W4IS03ORACLE_Cifra_En_Cero_Con_Gasto`

La cifra vale exactamente `$0.00`, el punto `0` del umbral de la magnitud auxiliar, y sí hay un gasto
deducible: paraíso fiscal con la operación probada, `$100.01`. El límite del 1 por ciento es `$0.00`, pero
no hay atenciones a clientes, así que no recorta nada. Deducible `$100.01`, no deducible
`$100.01 − $100.01 = $0.00`.

```catala
#[test]
declaration scope Test_W4IS03ORACLE_Cifra_En_Cero_Con_Gasto:
  output result scope Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerGate

scope Test_W4IS03ORACLE_Cifra_En_Cero_Con_Gasto:
  definition result.expenses equals [
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $100.01
      -- expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.TaxHavenServices
      -- effective_transaction_proven: true
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00
    }]
  definition result.net_turnover_amount equals $0.00
  definition result.net_turnover_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.expenses_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.no_expense_reversal_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.general_deductibility_requirements_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Present content (Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerAmounts {
    -- expenses_not_excluded_by_article_15: $100.01
    -- expenses_excluded_by_article_15: $0.00 })
```

## 2. `LisNonDeductibleConsumerGate` — límite del 1 por ciento (art. 15.e, párrafo tercero)

Cifra de negocios de `$10,000.00` en todos los casos de esta sección: `1% × 10,000.00 = 100.00`, luego
`u = $100.00`, el límite exacto sin necesidad de redondeo.

### `Test_W4IS03ORACLE_Atencion_Cero`

Punto `0` del umbral: atención a clientes o proveedores de `$0.00` con `u = $100.00`. Deducible
`min($0.00, $100.00) = $0.00`; no deducible `$0.00 − $0.00 = $0.00`.

```catala
#[test]
declaration scope Test_W4IS03ORACLE_Atencion_Cero:
  output result scope Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerGate

scope Test_W4IS03ORACLE_Atencion_Cero:
  definition result.expenses equals [
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $0.00
      -- expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.GiftsAndLiberalities
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: true
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00
    }]
  definition result.net_turnover_amount equals $10,000.00
  definition result.net_turnover_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.expenses_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.no_expense_reversal_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.general_deductibility_requirements_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Present content (Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerAmounts {
    -- expenses_not_excluded_by_article_15: $0.00
    -- expenses_excluded_by_article_15: $0.00 })
```

### `Test_W4IS03ORACLE_Atencion_Bajo_Limite`

Punto `u - $0.01`: atención de `$99.99` con `u = $100.00`. Deducible `min($99.99, $100.00) = $99.99`; no
deducible `$99.99 − $99.99 = $0.00`.

```catala
#[test]
declaration scope Test_W4IS03ORACLE_Atencion_Bajo_Limite:
  output result scope Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerGate

scope Test_W4IS03ORACLE_Atencion_Bajo_Limite:
  definition result.expenses equals [
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $99.99
      -- expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.GiftsAndLiberalities
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: true
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00
    }]
  definition result.net_turnover_amount equals $10,000.00
  definition result.net_turnover_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.expenses_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.no_expense_reversal_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.general_deductibility_requirements_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Present content (Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerAmounts {
    -- expenses_not_excluded_by_article_15: $99.99
    -- expenses_excluded_by_article_15: $0.00 })
```

### `Test_W4IS03ORACLE_Atencion_En_Limite`

Punto `u`: atención de `$100.00` con `u = $100.00`. «Serán deducibles con el límite del 1 por ciento»
admite el importe igual al límite: deducible `min($100.00, $100.00) = $100.00`; no deducible `$0.00`.

```catala
#[test]
declaration scope Test_W4IS03ORACLE_Atencion_En_Limite:
  output result scope Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerGate

scope Test_W4IS03ORACLE_Atencion_En_Limite:
  definition result.expenses equals [
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $100.00
      -- expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.GiftsAndLiberalities
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: true
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00
    }]
  definition result.net_turnover_amount equals $10,000.00
  definition result.net_turnover_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.expenses_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.no_expense_reversal_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.general_deductibility_requirements_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Present content (Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerAmounts {
    -- expenses_not_excluded_by_article_15: $100.00
    -- expenses_excluded_by_article_15: $0.00 })
```

### `Test_W4IS03ORACLE_Atencion_Mas_Centimo`

Punto `u + $0.01`: atención de `$100.01` con `u = $100.00`. Deducible `$100.00`; no deducible
`$100.01 − $100.00 = $0.01`. Es el único céntimo que la letra e) declara no deducible.

```catala
#[test]
declaration scope Test_W4IS03ORACLE_Atencion_Mas_Centimo:
  output result scope Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerGate

scope Test_W4IS03ORACLE_Atencion_Mas_Centimo:
  definition result.expenses equals [
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $100.01
      -- expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.GiftsAndLiberalities
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: true
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00
    }]
  definition result.net_turnover_amount equals $10,000.00
  definition result.net_turnover_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.expenses_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.no_expense_reversal_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.general_deductibility_requirements_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Present content (Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerAmounts {
    -- expenses_not_excluded_by_article_15: $100.00
    -- expenses_excluded_by_article_15: $0.01 })
```

### `Test_W4IS03ORACLE_Atenciones_Suma_Del_Limite`

Dos atenciones de `$60.00` y `$40.01` con `u = $100.00`. El límite recae sobre la SUMA, no sobre cada
partida: `Σ atenciones = 60.00 + 40.01 = 100.01`, el exceso sobre el límite es `100.01 − 100.00 = 0.01` y
el deducible es `100.01 − 0.01 = 100.00`, no `60.00` y `40.00` por separado. No deducible
`$100.01 − $100.00 = $0.01`.

```catala
#[test]
declaration scope Test_W4IS03ORACLE_Atenciones_Suma_Del_Limite:
  output result scope Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerGate

scope Test_W4IS03ORACLE_Atenciones_Suma_Del_Limite:
  definition result.expenses equals [
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $60.00
      -- expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.GiftsAndLiberalities
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: true
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00
    };
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $40.01
      -- expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.GiftsAndLiberalities
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: true
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00
    }]
  definition result.net_turnover_amount equals $10,000.00
  definition result.net_turnover_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.expenses_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.no_expense_reversal_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.general_deductibility_requirements_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Present content (Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerAmounts {
    -- expenses_not_excluded_by_article_15: $100.00
    -- expenses_excluded_by_article_15: $0.01 })
```

## 3. `LisNonDeductibleConsumerGate` — clases del art. 15 y hechos de prueba

### `Test_W4IS03ORACLE_Letras_No_Deducibles_Integras`

Ocho clases de las letras a), b), c), d), f), k), m) y n), todas íntegramente no deducibles:
`1,000.00 + 333.33 + 200.00 + 50.00 + 10.00 + 0.01 + 7.00 + 12.34 = 1,612.68`. Deducible `$0.00`; no
deducible `$1,612.68 − $0.00 = $1,612.68`, que es el total entregado (conservación del dato).

```catala
#[test]
declaration scope Test_W4IS03ORACLE_Letras_No_Deducibles_Integras:
  output result scope Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerGate

scope Test_W4IS03ORACLE_Letras_No_Deducibles_Integras:
  definition result.expenses equals [
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $1,000.00
      -- expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.OwnFundsRemuneration
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00
    };
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $333.33
      -- expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.CorporateIncomeTaxAccounting
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00
    };
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $200.00
      -- expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.FinesAndPenalties
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00
    };
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $50.00
      -- expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.GamblingLosses
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00
    };
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $10.00
      -- expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.ActsContraryToLegalOrder
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00
    };
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $0.01
      -- expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.EquityImpairmentLosses
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00
    };
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $7.00
      -- expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.DocumentedLegalActsDuty
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00
    };
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $12.34
      -- expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.Article38BisDeductedExpenses
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00
    }]
  definition result.net_turnover_amount equals $10,000.00
  definition result.net_turnover_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.expenses_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.no_expense_reversal_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.general_deductibility_requirements_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Present content (Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerAmounts {
    -- expenses_not_excluded_by_article_15: $0.00
    -- expenses_excluded_by_article_15: $1,612.68 })
```

### `Test_W4IS03ORACLE_Paraiso_Fiscal_Sin_Prueba`

Letra g): gasto de `$500.00` en paraíso fiscal sin que se pruebe la operación efectivamente realizada. La
excepción del precepto no se cumple, luego es no deducible entero: deducible `$0.00`, no deducible
`$500.00 − $0.00 = $500.00`.

```catala
#[test]
declaration scope Test_W4IS03ORACLE_Paraiso_Fiscal_Sin_Prueba:
  output result scope Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerGate

scope Test_W4IS03ORACLE_Paraiso_Fiscal_Sin_Prueba:
  definition result.expenses equals [
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $500.00
      -- expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.TaxHavenServices
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00
    }]
  definition result.net_turnover_amount equals $10,000.00
  definition result.net_turnover_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.expenses_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.no_expense_reversal_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.general_deductibility_requirements_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Present content (Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerAmounts {
    -- expenses_not_excluded_by_article_15: $0.00
    -- expenses_excluded_by_article_15: $500.00 })
```

### `Test_W4IS03ORACLE_Paraiso_Fiscal_Con_Prueba`

El mismo gasto de `$500.00` con `effective_transaction_proven = true`: la excepción de la letra g) se
cumple y el gasto deja de estar excluido. Deducible `$500.00`, no deducible `$0.00`.

```catala
#[test]
declaration scope Test_W4IS03ORACLE_Paraiso_Fiscal_Con_Prueba:
  output result scope Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerGate

scope Test_W4IS03ORACLE_Paraiso_Fiscal_Con_Prueba:
  definition result.expenses equals [
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $500.00
      -- expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.TaxHavenServices
      -- effective_transaction_proven: true
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00
    }]
  definition result.net_turnover_amount equals $10,000.00
  definition result.net_turnover_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.expenses_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.no_expense_reversal_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.general_deductibility_requirements_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Present content (Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerAmounts {
    -- expenses_not_excluded_by_article_15: $500.00
    -- expenses_excluded_by_article_15: $0.00 })
```

### `Test_W4IS03ORACLE_Intragrupo_Sin_Motivos`

Letra h): financiación de adquisición intragrupo de `$250.00` sin motivos económicos válidos acreditados.
Deducible `$0.00`, no deducible `$250.00`.

```catala
#[test]
declaration scope Test_W4IS03ORACLE_Intragrupo_Sin_Motivos:
  output result scope Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerGate

scope Test_W4IS03ORACLE_Intragrupo_Sin_Motivos:
  definition result.expenses equals [
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $250.00
      -- expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.IntragroupAcquisitionFinancingExpenses
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00
    }]
  definition result.net_turnover_amount equals $10,000.00
  definition result.net_turnover_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.expenses_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.no_expense_reversal_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.general_deductibility_requirements_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Present content (Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerAmounts {
    -- expenses_not_excluded_by_article_15: $0.00
    -- expenses_excluded_by_article_15: $250.00 })
```

### `Test_W4IS03ORACLE_Valor_Razonable_Hasta_Incremento`

Letra l): disminución de valor razonable de `$500.00` con incremento previo ya integrado en la base de
`$200.00`. La disminución se deduce hasta el incremento integrado: deducible `min($500.00, $200.00) =
$200.00`; no deducible `$500.00 − $200.00 = $300.00`. El incremento previo entra como magnitud auxiliar,
no como cuantía del bloque.

```catala
#[test]
declaration scope Test_W4IS03ORACLE_Valor_Razonable_Hasta_Incremento:
  output result scope Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerGate

scope Test_W4IS03ORACLE_Valor_Razonable_Hasta_Incremento:
  definition result.expenses equals [
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $500.00
      -- expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.FairValueDecreases
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $200.00
    }]
  definition result.net_turnover_amount equals $10,000.00
  definition result.net_turnover_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.expenses_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.no_expense_reversal_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.general_deductibility_requirements_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Present content (Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerAmounts {
    -- expenses_not_excluded_by_article_15: $200.00
    -- expenses_excluded_by_article_15: $300.00 })
```

### `Test_W4IS03ORACLE_Incremento_Previo_Negativo`

Incremento previo de `-$0.01`: la magnitud auxiliar de la letra l) no puede ser negativa (un incremento
negativo sería una disminución previa y la exención se leería al revés). Fuera de dominio: `Absent`,
aunque el gasto de `$500.00` sea positivo.

```catala
#[test]
declaration scope Test_W4IS03ORACLE_Incremento_Previo_Negativo:
  output result scope Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerGate

scope Test_W4IS03ORACLE_Incremento_Previo_Negativo:
  definition result.expenses equals [
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $500.00
      -- expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.FairValueDecreases
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: -$0.01
    }]
  definition result.net_turnover_amount equals $10,000.00
  definition result.net_turnover_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.expenses_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.no_expense_reversal_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.general_deductibility_requirements_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Absent
```

### `Test_W4IS03ORACLE_Gasto_Negativo`

Un gasto de `-$1.00` junto a una atención de `$100.00`. El importe negativo está fuera de dominio
(`negative_money`): la guarda no publica una cifra que restaría de las demás partidas y rompería la
conservación del dato.

```catala
#[test]
declaration scope Test_W4IS03ORACLE_Gasto_Negativo:
  output result scope Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerGate

scope Test_W4IS03ORACLE_Gasto_Negativo:
  definition result.expenses equals [
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $100.00
      -- expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.GiftsAndLiberalities
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: true
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00
    };
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: -$1.00
      -- expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.TaxHavenServices
      -- effective_transaction_proven: true
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00
    }]
  definition result.net_turnover_amount equals $10,000.00
  definition result.net_turnover_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.expenses_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.no_expense_reversal_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.general_deductibility_requirements_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Absent
```

### `Test_W4IS03ORACLE_Sin_Reversion_No_Acreditada`

El hecho `no_expense_reversal_accredited` es único y cubre TODOS los gastos de la lista: la letra e) solo
excluye el donativo, y el art. 11.5 no integra la reversión de un gasto que no fue deducible. Aquí el
llamador declara que no puede acreditar que ningún gasto de la lista sea una reversión, así que la
pregunta afecta a las tres partidas a la vez y no hay cifra: `Absent`.

```catala
#[test]
declaration scope Test_W4IS03ORACLE_Sin_Reversion_No_Acreditada:
  output result scope Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerGate

scope Test_W4IS03ORACLE_Sin_Reversion_No_Acreditada:
  definition result.expenses equals [
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $300.00
      -- expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.TaxHavenServices
      -- effective_transaction_proven: true
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00
    };
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $50.00
      -- expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.GiftsAndLiberalities
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: true
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00
    };
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $120.00
      -- expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.FinesAndPenalties
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00
    }]
  definition result.net_turnover_amount equals $20,000.00
  definition result.net_turnover_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.expenses_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.no_expense_reversal_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.NotAccredited
  definition result.general_deductibility_requirements_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Absent
```

### `Test_W4IS03ORACLE_Sin_Reversion_Acreditada_En_Todos`

La misma lista de tres gastos con `no_expense_reversal_accredited = Accredited`: la ausencia de reversión
queda acreditada para todos y se publican las cifras. Cifra de negocios `$20,000.00`, luego
`u = $200.00`. Partidas: paraíso probado `$300.00` (deducible), atención `$50.00` (deducible hasta el
límite), multa `$120.00` (no deducible). Deducible `300.00 + min(50.00, 200.00) = 350.00`; no deducible
`470.00 − 350.00 = 120.00`; suma `350.00 + 120.00 = 470.00`, el total entregado.

```catala
#[test]
declaration scope Test_W4IS03ORACLE_Sin_Reversion_Acreditada_En_Todos:
  output result scope Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerGate

scope Test_W4IS03ORACLE_Sin_Reversion_Acreditada_En_Todos:
  definition result.expenses equals [
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $300.00
      -- expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.TaxHavenServices
      -- effective_transaction_proven: true
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00
    };
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $50.00
      -- expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.GiftsAndLiberalities
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: true
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00
    };
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $120.00
      -- expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.FinesAndPenalties
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00
    }]
  definition result.net_turnover_amount equals $20,000.00
  definition result.net_turnover_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.expenses_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.no_expense_reversal_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.general_deductibility_requirements_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Present content (Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerAmounts {
    -- expenses_not_excluded_by_article_15: $350.00
    -- expenses_excluded_by_article_15: $120.00 })
```

### `Test_W4IS03ORACLE_Requisitos_Generales_Desconocidos`

El hecho de los requisitos generales de deducibilidad —la inscripción contable del art. 11.3.1.º y la
correlación con los ingresos— está en `Unknown`. Sin esa acreditación no se puede decir qué parte del
gasto queda fuera del art. 15, aunque el importe esté: `Absent`.

```catala
#[test]
declaration scope Test_W4IS03ORACLE_Requisitos_Generales_Desconocidos:
  output result scope Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerGate

scope Test_W4IS03ORACLE_Requisitos_Generales_Desconocidos:
  definition result.expenses equals [
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $1,200.00
      -- expense_class: Lis_non_deductible_expenses.LisNonDeductibleExpenseClass.CorporateIncomeTaxAccounting
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00
    }]
  definition result.net_turnover_amount equals $10,000.00
  definition result.net_turnover_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.expenses_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.no_expense_reversal_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.general_deductibility_requirements_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Unknown
  assertion result.outcome = Absent
```

## 4. `LisSeverancePaymentConsumerGate` — art. 15.i): mayor del millón y del Estatuto

El umbral por perceptor es `max($1,000,000.00, cuantía obligatoria del Estatuto)`; «que excedan» deja
fuera el valor exacto, así que la indemnización igual al umbral es deducible entera. La lista de importes
computa «las cantidades satisfechas por otras entidades que formen parte de un mismo grupo de sociedades»,
que es lo que acredita `group_payments_included_accredited`. Con la cuantía del Estatuto en `$33,000.00`,
`u = $1,000,000.00`.

### `Test_W4IS03ORACLE_Indemnizacion_Vacio_Acreditado`

Lista de perceptores vacía y acreditada: no hay indemnización, las dos cuantías son `$0.00` y no se
inventa un perceptor.

```catala
#[test]
declaration scope Test_W4IS03ORACLE_Indemnizacion_Vacio_Acreditado:
  output result scope Lis_non_deductible_consumer_gate.LisSeverancePaymentConsumerGate

scope Test_W4IS03ORACLE_Indemnizacion_Vacio_Acreditado:
  definition result.severance_payment_for_each_recipient equals []
  definition result.mandatory_employment_statute_amount equals $33,000.00
  definition result.mandatory_statute_amount_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.severance_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.group_payments_included_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Present content (Lis_non_deductible_consumer_gate.LisSeverancePaymentConsumerAmounts {
    -- deductible_severance_payments: $0.00
    -- non_deductible_severance_payments: $0.00 })
```

### `Test_W4IS03ORACLE_Indemnizacion_Vacio_Desconocido`

La misma lista vacía con `severance_list_accredited = Unknown`: el llamador no sabe si faltan perceptores
y la guarda no publica un cero que se leería como «no hay indemnización». `Absent`.

```catala
#[test]
declaration scope Test_W4IS03ORACLE_Indemnizacion_Vacio_Desconocido:
  output result scope Lis_non_deductible_consumer_gate.LisSeverancePaymentConsumerGate

scope Test_W4IS03ORACLE_Indemnizacion_Vacio_Desconocido:
  definition result.severance_payment_for_each_recipient equals []
  definition result.mandatory_employment_statute_amount equals $33,000.00
  definition result.mandatory_statute_amount_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.severance_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Unknown
  definition result.group_payments_included_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Absent
```

### `Test_W4IS03ORACLE_Indemnizacion_Cero`

Punto `0` del umbral de la letra i): un perceptor con `$0.00` satisfechos y Estatuto `$33,000.00`;
`u = max($1,000,000.00, $33,000.00) = $1,000,000.00`. Deducible `min($0.00, u) = $0.00`; no deducible
`$0.00 − $0.00 = $0.00`.

```catala
#[test]
declaration scope Test_W4IS03ORACLE_Indemnizacion_Cero:
  output result scope Lis_non_deductible_consumer_gate.LisSeverancePaymentConsumerGate

scope Test_W4IS03ORACLE_Indemnizacion_Cero:
  definition result.severance_payment_for_each_recipient equals [$0.00]
  definition result.mandatory_employment_statute_amount equals $33,000.00
  definition result.mandatory_statute_amount_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.severance_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.group_payments_included_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Present content (Lis_non_deductible_consumer_gate.LisSeverancePaymentConsumerAmounts {
    -- deductible_severance_payments: $0.00
    -- non_deductible_severance_payments: $0.00 })
```

### `Test_W4IS03ORACLE_Indemnizacion_Millon_Menos_Centimo`

Punto `u - $0.01`: `$999,999.99` con `u = $1,000,000.00`. Deducible `$999,999.99`; no deducible
`$0.00`.

```catala
#[test]
declaration scope Test_W4IS03ORACLE_Indemnizacion_Millon_Menos_Centimo:
  output result scope Lis_non_deductible_consumer_gate.LisSeverancePaymentConsumerGate

scope Test_W4IS03ORACLE_Indemnizacion_Millon_Menos_Centimo:
  definition result.severance_payment_for_each_recipient equals [$999,999.99]
  definition result.mandatory_employment_statute_amount equals $33,000.00
  definition result.mandatory_statute_amount_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.severance_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.group_payments_included_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Present content (Lis_non_deductible_consumer_gate.LisSeverancePaymentConsumerAmounts {
    -- deductible_severance_payments: $999,999.99
    -- non_deductible_severance_payments: $0.00 })
```

### `Test_W4IS03ORACLE_Indemnizacion_Millon_Justo`

Punto `u`: `$1,000,000.00` con Estatuto `$33,000.00`. El umbral es `max($1,000,000.00, $33,000.00) =
$1,000,000.00` y «que excedan» deja fuera el valor exacto: deducible `$1,000,000.00`, no deducible
`$1,000,000.00 − $1,000,000.00 = $0.00`.

```catala
#[test]
declaration scope Test_W4IS03ORACLE_Indemnizacion_Millon_Justo:
  output result scope Lis_non_deductible_consumer_gate.LisSeverancePaymentConsumerGate

scope Test_W4IS03ORACLE_Indemnizacion_Millon_Justo:
  definition result.severance_payment_for_each_recipient equals [$1,000,000.00]
  definition result.mandatory_employment_statute_amount equals $33,000.00
  definition result.mandatory_statute_amount_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.severance_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.group_payments_included_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Present content (Lis_non_deductible_consumer_gate.LisSeverancePaymentConsumerAmounts {
    -- deductible_severance_payments: $1,000,000.00
    -- non_deductible_severance_payments: $0.00 })
```

### `Test_W4IS03ORACLE_Indemnizacion_Millon_Mas_Centimo`

Punto `u + $0.01`: `$1,000,000.01` con `u = $1,000,000.00`. Deducible `$1,000,000.00`; no deducible
`$1,000,000.01 − $1,000,000.00 = $0.01`.

```catala
#[test]
declaration scope Test_W4IS03ORACLE_Indemnizacion_Millon_Mas_Centimo:
  output result scope Lis_non_deductible_consumer_gate.LisSeverancePaymentConsumerGate

scope Test_W4IS03ORACLE_Indemnizacion_Millon_Mas_Centimo:
  definition result.severance_payment_for_each_recipient equals [$1,000,000.01]
  definition result.mandatory_employment_statute_amount equals $33,000.00
  definition result.mandatory_statute_amount_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.severance_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.group_payments_included_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Present content (Lis_non_deductible_consumer_gate.LisSeverancePaymentConsumerAmounts {
    -- deductible_severance_payments: $1,000,000.00
    -- non_deductible_severance_payments: $0.01 })
```

### `Test_W4IS03ORACLE_Indemnizacion_Estatuto_Mayor_Que_Millon`

Cuantía obligatoria del Estatuto de `$1,500,000.00`, por encima del millón: el umbral es el mayor de los
dos, `u = $1,500,000.00`. Indemnización de `$1,400,000.00`, por debajo del umbral: deducible
`min($1,400,000.00, $1,500,000.00) = $1,400,000.00`; no deducible `$0.00`.

```catala
#[test]
declaration scope Test_W4IS03ORACLE_Indemnizacion_Estatuto_Mayor_Que_Millon:
  output result scope Lis_non_deductible_consumer_gate.LisSeverancePaymentConsumerGate

scope Test_W4IS03ORACLE_Indemnizacion_Estatuto_Mayor_Que_Millon:
  definition result.severance_payment_for_each_recipient equals [$1,400,000.00]
  definition result.mandatory_employment_statute_amount equals $1,500,000.00
  definition result.mandatory_statute_amount_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.severance_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.group_payments_included_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Present content (Lis_non_deductible_consumer_gate.LisSeverancePaymentConsumerAmounts {
    -- deductible_severance_payments: $1,400,000.00
    -- non_deductible_severance_payments: $0.00 })
```

### `Test_W4IS03ORACLE_Indemnizacion_Grupo_Dos_Perceptores`

Dos perceptores con `$600,000.00` y `$500,000.00`, cantidades que incluyen lo satisfecho por otras
entidades del grupo (`group_payments_included_accredited = Accredited`). El límite es POR PERCEPTOR, no
sobre la suma: `min($600,000.00, $1,000,000.00) = $600,000.00` y
`min($500,000.00, $1,000,000.00) = $500,000.00`, deducible `$1,100,000.00`; no deducible
`$1,100,000.00 − $1,100,000.00 = $0.00`. Computar el grupo no reduce el límite de cada uno.

```catala
#[test]
declaration scope Test_W4IS03ORACLE_Indemnizacion_Grupo_Dos_Perceptores:
  output result scope Lis_non_deductible_consumer_gate.LisSeverancePaymentConsumerGate

scope Test_W4IS03ORACLE_Indemnizacion_Grupo_Dos_Perceptores:
  definition result.severance_payment_for_each_recipient equals [$600,000.00; $500,000.00]
  definition result.mandatory_employment_statute_amount equals $33,000.00
  definition result.mandatory_statute_amount_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.severance_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.group_payments_included_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Present content (Lis_non_deductible_consumer_gate.LisSeverancePaymentConsumerAmounts {
    -- deductible_severance_payments: $1,100,000.00
    -- non_deductible_severance_payments: $0.00 })
```

### `Test_W4IS03ORACLE_Indemnizacion_Negativa`

Una indemnización de `-$1.00` (`negative_money`): un importe satisfecho negativo no existe y la guarda no
lo resta de los demás perceptores. `Absent`.

```catala
#[test]
declaration scope Test_W4IS03ORACLE_Indemnizacion_Negativa:
  output result scope Lis_non_deductible_consumer_gate.LisSeverancePaymentConsumerGate

scope Test_W4IS03ORACLE_Indemnizacion_Negativa:
  definition result.severance_payment_for_each_recipient equals [$500,000.00; -$1.00]
  definition result.mandatory_employment_statute_amount equals $33,000.00
  definition result.mandatory_statute_amount_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.severance_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.group_payments_included_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Absent
```

### `Test_W4IS03ORACLE_Estatuto_No_Acreditado`

La cuantía obligatoria del Estatuto está en `NotAccredited`: el umbral `max($1,000,000.00, …)` no se puede
cerrar sin ese importe, porque el ordinal 1.º solo decide cuando es el mayor de los dos. `Absent`.

```catala
#[test]
declaration scope Test_W4IS03ORACLE_Estatuto_No_Acreditado:
  output result scope Lis_non_deductible_consumer_gate.LisSeverancePaymentConsumerGate

scope Test_W4IS03ORACLE_Estatuto_No_Acreditado:
  definition result.severance_payment_for_each_recipient equals [$500,000.00]
  definition result.mandatory_employment_statute_amount equals $33,000.00
  definition result.mandatory_statute_amount_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.NotAccredited
  definition result.severance_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.group_payments_included_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Absent
```
