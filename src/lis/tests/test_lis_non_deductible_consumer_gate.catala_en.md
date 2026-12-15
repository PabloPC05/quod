> Using Lis_non_deductible_consumer_gate
> Using Lis_non_deductible_expenses

# Tests (Coder) — Guardas del consumidor del art. 15: completitud de la lista, auxiliares por clase y ausencia de reversión

Cubre los dos `scope` de `Lis_non_deductible_consumer_gate` con casos calculados a mano desde el texto
fijado del art. 15 de la LIS (`sources/lis_27_2014/2026/BOE-A-2014-12328.md`, líneas 688, 700-706 y 406) y
desde el ADR 060. La cuantía esperada se escribe al lado de su aritmética, no se copia de una ejecución.

Fronteras probadas:

| Frontera | Precepto | Casos |
| :--- | :--- | :--- |
| Lista vacía acreditada frente a desconocida | art. 15, encabezamiento | `Vacia_Acreditada` (publica `$0.00`), `Vacia_Desconocida` y `Vacia_No_Acreditada` (sin cifra) |
| `$0` | art. 15.a) a n) | una fila de importe cero se conserva y no inventa gasto |
| 1 por ciento de la cifra de negocios | art. 15.e), párrafo tercero | `$10,000.50` de INCN y atención de `$100.01` (frontera `u`) y `$100.02` (`u+0.01`) |
| 1 millón de euros y cuantía del Estatuto | art. 15.i), ordinales 1.º y 2.º | `$1,000,000.00` (frontera), `$1,000,000.01` y `$250,000.00` con Estatuto de `$33,000.00` |
| `negative_money` | ADR 003 §4.1 y ADR 060 §4 | gasto negativo, incremento previo negativo, INCN negativa, indemnización negativa |
| `empty_and_singleton_list` | ADR 003 §4.1 | lista vacía y de un elemento en los dos `scope` |

## 1. `LisNonDeductibleConsumerGate`: lista, auxiliares y hechos

### `Test_W4IS03GATE_Lista_Vacia_Acreditada`

El período no tiene gastos del art. 15 y el llamador lo **acredita**: lista vacía con
`expenses_list_accredited = Accredited`. Las dos cuantías suman el total entregado, que es `$0.00`, y la
guarda no rellena la lista con un gasto positivo ficticio para esquivar su propio hueco (ADR 060 §2).

```catala
#[test]
declaration scope Test_W4IS03GATE_Lista_Vacia_Acreditada:
  output result scope Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerGate

scope Test_W4IS03GATE_Lista_Vacia_Acreditada:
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

### `Test_W4IS03GATE_Lista_Vacia_Desconocida`

La misma lista vacía, pero el llamador **no sabe** si faltan gastos (`Unknown`). «No hay gastos» y «faltan
datos» son estados distintos: sin acreditación no hay cifra (ADR 060 §2).

```catala
#[test]
declaration scope Test_W4IS03GATE_Lista_Vacia_Desconocida:
  output result scope Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerGate

scope Test_W4IS03GATE_Lista_Vacia_Desconocida:
  definition result.expenses equals []
  definition result.net_turnover_amount equals $0.00
  definition result.net_turnover_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.expenses_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Unknown
  definition result.no_expense_reversal_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.general_deductibility_requirements_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Absent
```

### `Test_W4IS03GATE_Lista_Vacia_No_Acreditada`

Lista vacía con «sé que faltan gastos» (`NotAccredited`). Tampoco publica cifra: una lista parcial no es una
lista vacía.

```catala
#[test]
declaration scope Test_W4IS03GATE_Lista_Vacia_No_Acreditada:
  output result scope Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerGate

scope Test_W4IS03GATE_Lista_Vacia_No_Acreditada:
  definition result.expenses equals []
  definition result.net_turnover_amount equals $0.00
  definition result.net_turnover_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.expenses_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.NotAccredited
  definition result.no_expense_reversal_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.general_deductibility_requirements_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Absent
```

### `Test_W4IS03GATE_Fila_Cero`

Una fila de importe `$0.00` de la letra e) sin ninguna excepción: la partida no suma ni resta y el módulo la
conserva en la cuantía excluida con su signo, así que las dos cuantías siguen sumando `$0.00`. El cero de una
fila **no** es un defecto; el cero de la lista acreditada tampoco.

```catala
#[test]
declaration scope Test_W4IS03GATE_Fila_Cero:
  output result scope Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerGate

scope Test_W4IS03GATE_Fila_Cero:
  definition result.expenses equals [
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $0.00
      -- expense_class: GiftsAndLiberalities
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $0.00
  definition result.net_turnover_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.expenses_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.no_expense_reversal_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.general_deductibility_requirements_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Present content (Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerAmounts {
    -- expenses_not_excluded_by_article_15: $0.00
    -- expenses_excluded_by_article_15: $0.00 })
```

### `Test_W4IS03GATE_Multa_Excluida`

Una multa de `$500.00` (art. 15.c). La letra no tiene límite ni excepción: la partida entera queda excluida y
la cuantía no excluida es `$0.00`. Conservación: `0,00 + 500,00 = 500,00`.

```catala
#[test]
declaration scope Test_W4IS03GATE_Multa_Excluida:
  output result scope Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerGate

scope Test_W4IS03GATE_Multa_Excluida:
  definition result.expenses equals [
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $500.00
      -- expense_class: FinesAndPenalties
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $0.00
  definition result.net_turnover_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.expenses_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.no_expense_reversal_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.general_deductibility_requirements_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Present content (Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerAmounts {
    -- expenses_not_excluded_by_article_15: $0.00
    -- expenses_excluded_by_article_15: $500.00 })
```

### `Test_W4IS03GATE_Atenciones_Frontera_1pc`

Cifra de negocios de `$10,000.50`: el 1 por ciento exacto es `100,005`, que convertido a `money` con
`$1.00 *` da `$100.01` (ADR 003 §3.d.1 y nota 7 del módulo del art. 15). Una atención de `$100.01` cae
justo en la frontera `u` y es deducible entera: no excluida `$100.01`, excluida `$0.00`.

```catala
#[test]
declaration scope Test_W4IS03GATE_Atenciones_Frontera_1pc:
  output result scope Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerGate

scope Test_W4IS03GATE_Atenciones_Frontera_1pc:
  definition result.expenses equals [
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $100.01
      -- expense_class: GiftsAndLiberalities
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: true
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $10,000.50
  definition result.net_turnover_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.expenses_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.no_expense_reversal_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.general_deductibility_requirements_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Present content (Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerAmounts {
    -- expenses_not_excluded_by_article_15: $100.01
    -- expenses_excluded_by_article_15: $0.00 })
```

### `Test_W4IS03GATE_Atenciones_Frontera_1pc_Mas_Centimo`

La misma cifra de negocios con una atención de `$100.02` (frontera `u+0.01`): topa en `$100.01` y el céntimo
restante queda excluido. `100,02 − 100,01 = 0,01`.

```catala
#[test]
declaration scope Test_W4IS03GATE_Atenciones_Frontera_1pc_Mas_Centimo:
  output result scope Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerGate

scope Test_W4IS03GATE_Atenciones_Frontera_1pc_Mas_Centimo:
  definition result.expenses equals [
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $100.02
      -- expense_class: GiftsAndLiberalities
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: true
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $10,000.50
  definition result.net_turnover_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.expenses_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.no_expense_reversal_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.general_deductibility_requirements_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Present content (Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerAmounts {
    -- expenses_not_excluded_by_article_15: $100.01
    -- expenses_excluded_by_article_15: $0.01 })
```

### `Test_W4IS03GATE_Dos_Partidas_Conservacion`

Multa de `$300.00` y atención de `$50.00` con cifra de negocios de `$1,000.00`. El límite del 1 por ciento
es `$10.00`: la atención aporta `$10.00` no excluidos y `$40.00` excluidos. No excluida `10,00`; excluida
`300,00 + 40,00 = 340,00`; suma `350,00`, que es lo entregado.

```catala
#[test]
declaration scope Test_W4IS03GATE_Dos_Partidas_Conservacion:
  output result scope Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerGate

scope Test_W4IS03GATE_Dos_Partidas_Conservacion:
  definition result.expenses equals [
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
      -- prior_increase_in_taxable_base: $0.00 };
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $50.00
      -- expense_class: GiftsAndLiberalities
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: true
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $1,000.00
  definition result.net_turnover_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.expenses_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.no_expense_reversal_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.general_deductibility_requirements_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Present content (Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerAmounts {
    -- expenses_not_excluded_by_article_15: $10.00
    -- expenses_excluded_by_article_15: $340.00 })
```

### `Test_W4IS03GATE_Disminucion_Con_Incremento_Previo`

Disminución de valor razonable de `$500.00` (art. 15.l) con un incremento previo de `$200.00` integrado en la
base: el ADR 028 §7.2 admite la deducción hasta el importe ya integrado, así que quedan `$200.00` no
excluidos y `$300.00` excluidos. La guarda **no reconstruye** ese reparto: lo lee del módulo y solo vigila que
el incremento previo —la magnitud auxiliar de la letra— no sea negativo (ADR 060 §4).

```catala
#[test]
declaration scope Test_W4IS03GATE_Disminucion_Con_Incremento_Previo:
  output result scope Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerGate

scope Test_W4IS03GATE_Disminucion_Con_Incremento_Previo:
  definition result.expenses equals [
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
  definition result.net_turnover_amount equals $0.00
  definition result.net_turnover_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.expenses_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.no_expense_reversal_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.general_deductibility_requirements_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Present content (Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerAmounts {
    -- expenses_not_excluded_by_article_15: $200.00
    -- expenses_excluded_by_article_15: $300.00 })
```

### `Test_W4IS03GATE_Gasto_Negativo_Rechazado`

Un importe de `-$1.00` en la lista no es un gasto devengado: es una reversión encubierta y la reversión es de
`W4-IS-11` (ADR 039 §1). La guarda lo rechaza en vez de acotarlo en `$0`, porque acotarlo publicaría una cifra
que el contrato no puede defender.

```catala
#[test]
declaration scope Test_W4IS03GATE_Gasto_Negativo_Rechazado:
  output result scope Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerGate

scope Test_W4IS03GATE_Gasto_Negativo_Rechazado:
  definition result.expenses equals [
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: -$1.00
      -- expense_class: FinesAndPenalties
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $0.00
  definition result.net_turnover_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.expenses_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.no_expense_reversal_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.general_deductibility_requirements_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Absent
```

### `Test_W4IS03GATE_Incremento_Previo_Negativo_Rechazado`

Un incremento previo de valor de `-$1.00` en la letra l) no es un incremento: la magnitud auxiliar de la clase
queda fuera de dominio y la lista entera no se cifra (ADR 060 §4).

```catala
#[test]
declaration scope Test_W4IS03GATE_Incremento_Previo_Negativo_Rechazado:
  output result scope Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerGate

scope Test_W4IS03GATE_Incremento_Previo_Negativo_Rechazado:
  definition result.expenses equals [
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
      -- prior_increase_in_taxable_base: -$1.00 }]
  definition result.net_turnover_amount equals $0.00
  definition result.net_turnover_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.expenses_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.no_expense_reversal_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.general_deductibility_requirements_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Absent
```

### `Test_W4IS03GATE_Reversion_Desconocida`

La lista está en dominio y todos los hechos constan menos uno: el llamador no sabe si hay reversión. `Unknown`
no es `NotAccredited` y ninguna de las dos publica cifra (ADR 060 §5).

```catala
#[test]
declaration scope Test_W4IS03GATE_Reversion_Desconocida:
  output result scope Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerGate

scope Test_W4IS03GATE_Reversion_Desconocida:
  definition result.expenses equals [
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $500.00
      -- expense_class: FinesAndPenalties
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $0.00
  definition result.net_turnover_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.expenses_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.no_expense_reversal_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Unknown
  definition result.general_deductibility_requirements_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Absent
```

### `Test_W4IS03GATE_INCN_Negativa_Rechazada`

Cifra de negocios de `-$1.00`: el techo del 1 por ciento no tiene lectura única (ADR 039 §2) y la guarda no
elige. La duda sigue con su severidad.

```catala
#[test]
declaration scope Test_W4IS03GATE_INCN_Negativa_Rechazada:
  output result scope Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerGate

scope Test_W4IS03GATE_INCN_Negativa_Rechazada:
  definition result.expenses equals []
  definition result.net_turnover_amount equals -$1.00
  definition result.net_turnover_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.expenses_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.no_expense_reversal_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.general_deductibility_requirements_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Absent
```

### `Test_W4IS03GATE_Requisitos_Generales_No_Acreditados`

El art. 11.3.1.º no consta (`NotAccredited`): la guarda no publica cifra aunque la lista esté en dominio,
porque la exclusión del art. 15 no es la deducibilidad de la base (ADR 060 §3).

```catala
#[test]
declaration scope Test_W4IS03GATE_Requisitos_Generales_No_Acreditados:
  output result scope Lis_non_deductible_consumer_gate.LisNonDeductibleConsumerGate

scope Test_W4IS03GATE_Requisitos_Generales_No_Acreditados:
  definition result.expenses equals [
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $500.00
      -- expense_class: FinesAndPenalties
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $0.00
  definition result.net_turnover_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.expenses_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.no_expense_reversal_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.general_deductibility_requirements_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.NotAccredited
  assertion result.outcome = Absent
```

## 2. `LisSeverancePaymentConsumerGate`: la letra i) y sus auxiliares

### `Test_W4IS03GATE_Indemnizacion_Vacia_Acreditada`

No hay indemnización por extinción en el período y el llamador lo acredita. Publica `$0.00` y `$0.00`; no
fuerza una indemnización ficticia para que la lista deje de estar vacía.

```catala
#[test]
declaration scope Test_W4IS03GATE_Indemnizacion_Vacia_Acreditada:
  output result scope Lis_non_deductible_consumer_gate.LisSeverancePaymentConsumerGate

scope Test_W4IS03GATE_Indemnizacion_Vacia_Acreditada:
  definition result.severance_payment_for_each_recipient equals []
  definition result.mandatory_employment_statute_amount equals $33,000.00
  definition result.mandatory_statute_amount_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.severance_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.group_payments_included_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Present content (Lis_non_deductible_consumer_gate.LisSeverancePaymentConsumerAmounts {
    -- deductible_severance_payments: $0.00
    -- non_deductible_severance_payments: $0.00 })
```

### `Test_W4IS03GATE_Indemnizacion_Vacia_Desconocida`

Lista vacía sin acreditación de completitud: «faltan datos», no «no hay indemnización». Sin cifra.

```catala
#[test]
declaration scope Test_W4IS03GATE_Indemnizacion_Vacia_Desconocida:
  output result scope Lis_non_deductible_consumer_gate.LisSeverancePaymentConsumerGate

scope Test_W4IS03GATE_Indemnizacion_Vacia_Desconocida:
  definition result.severance_payment_for_each_recipient equals []
  definition result.mandatory_employment_statute_amount equals $33,000.00
  definition result.mandatory_statute_amount_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.severance_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Unknown
  definition result.group_payments_included_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Absent
```

### `Test_W4IS03GATE_Indemnizacion_Bajo_El_Millon`

Un perceptor con `$250,000.00` y una cuantía obligatoria del Estatuto de `$33,000.00`: el mayor de los dos
importes del art. 15.i) es `$1,000,000.00`, así que la indemnización es deducible entera y no queda exceso.

```catala
#[test]
declaration scope Test_W4IS03GATE_Indemnizacion_Bajo_El_Millon:
  output result scope Lis_non_deductible_consumer_gate.LisSeverancePaymentConsumerGate

scope Test_W4IS03GATE_Indemnizacion_Bajo_El_Millon:
  definition result.severance_payment_for_each_recipient equals [$250,000.00]
  definition result.mandatory_employment_statute_amount equals $33,000.00
  definition result.mandatory_statute_amount_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.severance_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.group_payments_included_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Present content (Lis_non_deductible_consumer_gate.LisSeverancePaymentConsumerAmounts {
    -- deductible_severance_payments: $250,000.00
    -- non_deductible_severance_payments: $0.00 })
```

### `Test_W4IS03GATE_Indemnizacion_Frontera_Millon`

`$1,000,000.00` justos: la frontera `u` del ordinal 1.º es deducible entera y no hay exceso.

```catala
#[test]
declaration scope Test_W4IS03GATE_Indemnizacion_Frontera_Millon:
  output result scope Lis_non_deductible_consumer_gate.LisSeverancePaymentConsumerGate

scope Test_W4IS03GATE_Indemnizacion_Frontera_Millon:
  definition result.severance_payment_for_each_recipient equals [$1,000,000.00]
  definition result.mandatory_employment_statute_amount equals $33,000.00
  definition result.mandatory_statute_amount_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.severance_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.group_payments_included_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Present content (Lis_non_deductible_consumer_gate.LisSeverancePaymentConsumerAmounts {
    -- deductible_severance_payments: $1,000,000.00
    -- non_deductible_severance_payments: $0.00 })
```

### `Test_W4IS03GATE_Indemnizacion_Frontera_Millon_Mas_Centimo`

`$1,000,000.01` (frontera `u+0.01`): el céntimo que excede el millón es el único no deducible.

```catala
#[test]
declaration scope Test_W4IS03GATE_Indemnizacion_Frontera_Millon_Mas_Centimo:
  output result scope Lis_non_deductible_consumer_gate.LisSeverancePaymentConsumerGate

scope Test_W4IS03GATE_Indemnizacion_Frontera_Millon_Mas_Centimo:
  definition result.severance_payment_for_each_recipient equals [$1,000,000.01]
  definition result.mandatory_employment_statute_amount equals $33,000.00
  definition result.mandatory_statute_amount_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.severance_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.group_payments_included_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Present content (Lis_non_deductible_consumer_gate.LisSeverancePaymentConsumerAmounts {
    -- deductible_severance_payments: $1,000,000.00
    -- non_deductible_severance_payments: $0.01 })
```

### `Test_W4IS03GATE_Indemnizacion_Dos_Perceptores`

Dos perceptores, `$1,500,000.00` y `$250,000.00`, con el Estatuto en `$33,000.00`. El límite es **por
perceptor**: el primero aporta `$1,000,000.00` deducibles y `$500,000.00` no deducibles; el segundo,
`$250,000.00` deducibles. Totales: `1.250.000,00` y `500.000,00`, que suman `1.750.000,00`.

```catala
#[test]
declaration scope Test_W4IS03GATE_Indemnizacion_Dos_Perceptores:
  output result scope Lis_non_deductible_consumer_gate.LisSeverancePaymentConsumerGate

scope Test_W4IS03GATE_Indemnizacion_Dos_Perceptores:
  definition result.severance_payment_for_each_recipient equals [$1,500,000.00; $250,000.00]
  definition result.mandatory_employment_statute_amount equals $33,000.00
  definition result.mandatory_statute_amount_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.severance_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.group_payments_included_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Present content (Lis_non_deductible_consumer_gate.LisSeverancePaymentConsumerAmounts {
    -- deductible_severance_payments: $1,250,000.00
    -- non_deductible_severance_payments: $500,000.00 })
```

### `Test_W4IS03GATE_Indemnizacion_Estatuto_No_Acreditado`

La cuantía obligatoria del Estatuto no consta (`Unknown`): sin ella no se puede aplicar «el mayor de» y no hay
cifra. La guarda no supone el millón como sustituto del ordinal 2.º.

```catala
#[test]
declaration scope Test_W4IS03GATE_Indemnizacion_Estatuto_No_Acreditado:
  output result scope Lis_non_deductible_consumer_gate.LisSeverancePaymentConsumerGate

scope Test_W4IS03GATE_Indemnizacion_Estatuto_No_Acreditado:
  definition result.severance_payment_for_each_recipient equals [$1,500,000.00]
  definition result.mandatory_employment_statute_amount equals $33,000.00
  definition result.mandatory_statute_amount_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Unknown
  definition result.severance_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.group_payments_included_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Absent
```

### `Test_W4IS03GATE_Indemnizacion_Grupo_No_Acreditado`

Las cantidades satisfechas por otras entidades del grupo del art. 42 del Código de Comercio no constan: el
párrafo final de la letra i) obliga a computarlas y la guarda no las suma por su cuenta. Sin cifra.

```catala
#[test]
declaration scope Test_W4IS03GATE_Indemnizacion_Grupo_No_Acreditado:
  output result scope Lis_non_deductible_consumer_gate.LisSeverancePaymentConsumerGate

scope Test_W4IS03GATE_Indemnizacion_Grupo_No_Acreditado:
  definition result.severance_payment_for_each_recipient equals [$1,500,000.00]
  definition result.mandatory_employment_statute_amount equals $33,000.00
  definition result.mandatory_statute_amount_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.severance_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.group_payments_included_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.NotAccredited
  assertion result.outcome = Absent
```

### `Test_W4IS03GATE_Indemnizacion_Negativa_Rechazada`

Una cantidad satisfecha de `-$1.00` no es una cantidad satisfecha: la guarda la rechaza en vez de acotarla en
`$0.00`.

```catala
#[test]
declaration scope Test_W4IS03GATE_Indemnizacion_Negativa_Rechazada:
  output result scope Lis_non_deductible_consumer_gate.LisSeverancePaymentConsumerGate

scope Test_W4IS03GATE_Indemnizacion_Negativa_Rechazada:
  definition result.severance_payment_for_each_recipient equals [-$1.00]
  definition result.mandatory_employment_statute_amount equals $33,000.00
  definition result.mandatory_statute_amount_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.severance_list_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  definition result.group_payments_included_accredited equals Lis_non_deductible_consumer_gate.LisConsumerAccreditation.Accredited
  assertion result.outcome = Absent
```
