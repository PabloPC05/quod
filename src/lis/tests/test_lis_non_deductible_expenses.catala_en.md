> Using Lis_non_deductible_expenses

# Tests (Coder) — W4-IS-03 Gastos no deducibles: relación del art. 15 y límite de las indemnizaciones por extinción

Los importes esperados están calculados a mano desde el texto del art. 15, sin ejecutar el módulo.

**Fronteras del ticket.** `$0` se prueba en `$0.00` y en `$0.01` en los dos scopes: un gasto sin importe y
un perceptor sin indemnización, y la primera atención y el primer céntimo de indemnización. `$1,000,000.00`
—el ordinal 1.º de la letra i)— se prueba en `$999,999.99`, `$1,000,000.00` y `$1,000,000.01`: «que excedan
… del mayor de los siguientes importes» deja fuera el valor exacto del umbral, así que la indemnización de un
millón es deducible entera y la de un millón y un céntimo deja un céntimo no deducible. El 1 por 100 de la
letra e), párrafo tercero, se prueba con la cifra de negocios de 100.000,00 euros, cuyo 1 por 100 son
1.000,00 euros: las atenciones de 999,99, 1.000,00 y 1.000,01 euros dan el límite por abajo, en el límite y
por arriba.

**Clases de entrada del ticket.** `empty_and_singleton_list`: la lista de gastos y la de perceptores se
prueban vacías y con un solo elemento. `negative_money`: el ticket la declara como clase de entrada
obligatoria, así que un importe negativo no es un dato fuera de dominio: se prueban un gasto negativo, una
atención negativa, una reversión de una disminución de valor y una indemnización negativa, y en todos los
casos el importe llega con su signo —resta de las demás partidas en lugar de acotarse en `$0`— porque la
parte deducible es un componente de la base del art. 10.3 y no una deducción en cuota (ADR 003 §4.1,
ADR 023 §2.1 y ADR 028 §0.2).

## 1. `LisNonDeductibleExpenses` — lista vacía y letras no deducibles

```catala
#[test]
declaration scope Test_W4IS03_Coder_Sin_Gastos:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_W4IS03_Coder_Sin_Gastos:
  # Sin gastos no hay gasto deducible ni no deducible: la suma de una lista vacía es cero y el
  # límite del 1 por 100 no habilita ninguna deducción por sí solo.
  definition result.expenses equals []
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $0.00
  assertion result.non_deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_W4IS03_Coder_Letras_No_Deducibles:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_W4IS03_Coder_Letras_No_Deducibles:
  # Art. 15, letras a), b), c), d), f), k), m) y n): los gastos de todas ellas son no deducibles.
  # La letra i) no está en el enumerado ni en este caso: no declara no deducible el gasto entero sino
  # el exceso sobre el mayor del millón de euros y del importe obligatorio del Estatuto, y se modela
  # en `LisSeverancePaymentDeduction` (ADR 028 §7.1).
  # 1.000,00 + 200,00 + 50,00 + 25,00 + 400,00 + 300,00 + 100,00 + 75,00 = 2.150,00.
  definition result.expenses equals [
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
      -- prior_increase_in_taxable_base: $0.00 };
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $200.00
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
      -- expense_class: GamblingLosses
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00 };
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $25.00
      -- expense_class: ActsContraryToLegalOrder
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00 };
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $400.00
      -- expense_class: CorporateIncomeTaxAccounting
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00 };
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $300.00
      -- expense_class: EquityImpairmentLosses
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00 };
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $100.00
      -- expense_class: DocumentedLegalActsDuty
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00 };
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $75.00
      -- expense_class: Article38BisDeductedExpenses
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $0.00
  assertion result.non_deductible_expenses = $2,150.00
  assertion (result.deductible_expenses + result.non_deductible_expenses) = $2,150.00
```

```catala
#[test]
declaration scope Test_W4IS03_Coder_Liberalidad_Pura:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_W4IS03_Coder_Liberalidad_Pura:
  # Art. 15.e), párrafo primero: «Los donativos y liberalidades» no son deducibles. Sin ninguno de los
  # hechos que el párrafo segundo y el cuarto excluyen, el donativo no tiene amparo.
  definition result.expenses equals [
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $1,000.00
      -- expense_class: GiftsAndLiberalities
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $0.00
  assertion result.non_deductible_expenses = $1,000.00
```

## 2. Art. 15.e), párrafo segundo y cuarto — las cinco excepciones a la letra

```catala
#[test]
declaration scope Test_W4IS03_Coder_Excepciones_Letra_E:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_W4IS03_Coder_Excepciones_Letra_E:
  # Art. 15.e), párrafo segundo: no son liberalidad los gastos con arreglo a los usos y costumbres con
  # respecto al personal (100,00), los realizados para promocionar la venta (200,00) ni los
  # correlacionados con los ingresos (300,00). Art. 15.e), párrafo cuarto: tampoco la retribución a los
  # administradores por funciones de alta dirección (400,00), que el ADR 020 §7 separa de la letra a).
  # Los cuatro son deducibles: 100,00 + 200,00 + 300,00 + 400,00 = 1.000,00.
  definition result.expenses equals [
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $100.00
      -- expense_class: GiftsAndLiberalities
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: true
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00 };
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $200.00
      -- expense_class: GiftsAndLiberalities
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: true
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00 };
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $300.00
      -- expense_class: GiftsAndLiberalities
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: true
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00 };
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $400.00
      -- expense_class: GiftsAndLiberalities
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: true
      -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $1,000.00
  assertion result.non_deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_W4IS03_Coder_Alta_Direccion_No_Salva_La_Letra_A:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_W4IS03_Coder_Alta_Direccion_No_Salva_La_Letra_A:
  # Art. 15.a): la retribución de los fondos propios no es deducible «con independencia de su
  # consideración contable». El hecho de alta dirección solo excluye la letra e), no la letra a): el
  # ítem llega con la clase de la letra a) y ahí no hay excepción que aplicar (ADR 020 §7).
  definition result.expenses equals [
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $50,000.00
      -- expense_class: OwnFundsRemuneration
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: true
      -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $0.00
  assertion result.non_deductible_expenses = $50,000.00
```

## 3. Art. 15.e), párrafo tercero — límite del 1 por 100 de la cifra de negocios

```catala
#[test]
declaration scope Test_W4IS03_Coder_Atenciones_Bajo_El_Limite:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_W4IS03_Coder_Atenciones_Bajo_El_Limite:
  # 1 por 100 de 100.000,00 = 1.000,00. Una atención de 999,99 está por debajo del límite y es
  # deducible entera.
  definition result.expenses equals [
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $999.99
      -- expense_class: GiftsAndLiberalities
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: true
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $999.99
  assertion result.non_deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_W4IS03_Coder_Atenciones_En_El_Limite:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_W4IS03_Coder_Atenciones_En_El_Limite:
  # «con el límite del 1 por ciento» deja pasar el valor exacto del límite (ADR 003 §1.2): una
  # atención de 1.000,00 es deducible entera y no deja céntimo no deducible.
  definition result.expenses equals [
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
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $1,000.00
  assertion result.non_deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_W4IS03_Coder_Atenciones_Sobre_El_Limite:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_W4IS03_Coder_Atenciones_Sobre_El_Limite:
  # Un céntimo por encima del límite: la atención topa en 1.000,00 y el céntimo de exceso es no
  # deducible.
  definition result.expenses equals [
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $1,000.01
      -- expense_class: GiftsAndLiberalities
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: true
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $1,000.00
  assertion result.non_deductible_expenses = $0.01
```

```catala
#[test]
declaration scope Test_W4IS03_Coder_Atenciones_Con_Dos_Partidas:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_W4IS03_Coder_Atenciones_Con_Dos_Partidas:
  # El límite recae sobre la suma de las atenciones, no sobre cada partida: 700,00 + 700,00 = 1.400,00
  # y el 1 por 100 de la cifra de negocios es 1.000,00, de modo que el exceso no deducible es 400,00.
  # Si el límite se aplicara partida a partida no habría exceso, que es lo que distingue las dos
  # lecturas.
  definition result.expenses equals [
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $700.00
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
      -- expense_amount: $700.00
      -- expense_class: GiftsAndLiberalities
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: true
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $1,000.00
  assertion result.non_deductible_expenses = $400.00
```

```catala
#[test]
declaration scope Test_W4IS03_Coder_Atenciones_Sin_Cifra_De_Negocios:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_W4IS03_Coder_Atenciones_Sin_Cifra_De_Negocios:
  # Frontera de `$0` de la cifra de negocios: el 1 por 100 de cero es cero, así que el primer céntimo
  # de atención que la ley admite probar (0,01) ya no es deducible.
  definition result.expenses equals [
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $0.01
      -- expense_class: GiftsAndLiberalities
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: true
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $0.00
  assertion result.deductible_expenses = $0.00
  assertion result.non_deductible_expenses = $0.01
```

```catala
#[test]
declaration scope Test_W4IS03_Coder_Cifra_De_Negocios_Negativa:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_W4IS03_Coder_Cifra_De_Negocios_Negativa:
  # Una cifra de negocios negativa no habilita límite alguno: el 1 por 100 sería negativo y el suelo del
  # techo lo lleva a cero (decisión 13), de modo que la atención no se deduce. El suelo es del límite y no
  # del gasto: lo que se acota es el techo, que no puede ser negativo, y el importe de la atención conserva
  # su valor. La lectura del techo queda abierta en la propuesta de ADR 038 §2.
  definition result.expenses equals [
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $500.00
      -- expense_class: GiftsAndLiberalities
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: true
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals -$50,000.00
  assertion result.deductible_expenses = $0.00
  assertion result.non_deductible_expenses = $500.00
```

```catala
#[test]
declaration scope Test_W4IS03_Coder_Medio_Centimo_Del_Limite:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_W4IS03_Coder_Medio_Centimo_Del_Limite:
  # Redondeo único del límite (ADR 003 §3.d.1): el 1 por 100 de 10.000,50 es 100,005, que redondea a
  # 100,01. Una atención de 100,01 es deducible entera; si la cadena truncara el límite a 100,00
  # quedaría un céntimo no deducible.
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
  assertion result.deductible_expenses = $100.01
  assertion result.non_deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_W4IS03_Coder_Medio_Centimo_Del_Limite_Sobre:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_W4IS03_Coder_Medio_Centimo_Del_Limite_Sobre:
  # El mismo límite de 100,01 con una atención de 100,02: sobra un céntimo no deducible.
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
  assertion result.deductible_expenses = $100.01
  assertion result.non_deductible_expenses = $0.01
```

## 4. Art. 15.g) y h) — las dos pruebas del contribuyente

```catala
#[test]
declaration scope Test_W4IS03_Coder_Paraiso_Fiscal_Con_Prueba:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_W4IS03_Coder_Paraiso_Fiscal_Con_Prueba:
  # Art. 15.g): «excepto que el contribuyente pruebe que el gasto devengado responde a una operación o
  # transacción efectivamente realizada». Probado el hecho, el gasto no cae en la letra.
  definition result.expenses equals [
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $1,000.00
      -- expense_class: TaxHavenServices
      -- effective_transaction_proven: true
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $1,000.00
  assertion result.non_deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_W4IS03_Coder_Paraiso_Fiscal_Sin_Prueba:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_W4IS03_Coder_Paraiso_Fiscal_Sin_Prueba:
  # Sin la prueba del art. 15.g), el gasto de servicios con entidades residentes en paraísos fiscales
  # es no deducible.
  definition result.expenses equals [
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $1,000.00
      -- expense_class: TaxHavenServices
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $0.00
  assertion result.non_deductible_expenses = $1,000.00
```

```catala
#[test]
declaration scope Test_W4IS03_Coder_Financiacion_Intragrupo_Con_Motivos:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_W4IS03_Coder_Financiacion_Intragrupo_Con_Motivos:
  # Art. 15.h): «salvo que el contribuyente acredite que existen motivos económicos válidos para la
  # realización de dichas operaciones». Acreditados, los gastos financieros no caen en la letra.
  definition result.expenses equals [
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $2,000.00
      -- expense_class: IntragroupAcquisitionFinancingExpenses
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: true
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $2,000.00
  assertion result.non_deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_W4IS03_Coder_Financiacion_Intragrupo_Sin_Motivos:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_W4IS03_Coder_Financiacion_Intragrupo_Sin_Motivos:
  # Art. 15.h): sin acreditar los motivos económicos válidos, los gastos financieros de las deudas
  # intragrupo destinadas a adquirir participaciones son no deducibles.
  definition result.expenses equals [
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $2,000.00
      -- expense_class: IntragroupAcquisitionFinancingExpenses
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $0.00
  assertion result.non_deductible_expenses = $2,000.00
```

## 5. Art. 15.l) — la disminución deducible hasta el incremento previo

```catala
#[test]
declaration scope Test_W4IS03_Coder_Disminucion_Con_Incremento_Igual:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_W4IS03_Coder_Disminucion_Con_Incremento_Igual:
  # Art. 15.l): «salvo que, con carácter previo, se haya integrado en la base imponible … un
  # incremento de valor correspondiente a valores homogéneos del mismo importe». Con el incremento
  # previo igual a la disminución, la disminución es deducible entera.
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
      -- prior_increase_in_taxable_base: $500.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $500.00
  assertion result.non_deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_W4IS03_Coder_Disminucion_Sin_Incremento:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_W4IS03_Coder_Disminucion_Sin_Incremento:
  # Frontera de `$0` del incremento previo: sin incremento integrado en la base imponible no hay
  # excepción que aplicar y la disminución de valor es no deducible.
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
      -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $0.00
  assertion result.non_deductible_expenses = $500.00
```

```catala
#[test]
declaration scope Test_W4IS03_Coder_Disminucion_Con_Incremento_Parcial:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_W4IS03_Coder_Disminucion_Con_Incremento_Parcial:
  # Incremento previo de 200,00 frente a una disminución de 500,00: se deduce hasta el importe ya
  # integrado en la base imponible y los 300,00 restantes son no deducibles (decisión 5 del módulo).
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
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $200.00
  assertion result.non_deductible_expenses = $300.00
```

## 6. Clase `negative_money` — importes con signo

```catala
#[test]
declaration scope Test_W4IS03_Coder_Gasto_Negativo:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_W4IS03_Coder_Gasto_Negativo:
  # Una multa negativa —la rectificación de una sanción devengada— es de una clase que la letra c)
  # excluye por completo: vale `$0` como importe deducible porque la letra la excluye, no porque se
  # acote, y el importe negativo se conserva en la partida no deducible, de modo que las dos salidas
  # siguen sumando el gasto del llamador (decisión 10 y ADR 023 §2.1).
  definition result.expenses equals [
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: -$1,234.56
      -- expense_class: FinesAndPenalties
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $0.00
  assertion result.non_deductible_expenses = -$1,234.56
```

```catala
#[test]
declaration scope Test_W4IS03_Coder_Atencion_Negativa:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_W4IS03_Coder_Atencion_Negativa:
  # Una atención negativa es la devolución o la rectificación de una atención: resta de las demás en
  # el agregado y llega con su signo al deducible, porque ninguna partida de la base se acota en `$0`
  # (decisión 9, ADR 023 §2.1 y ADR 028 §0.2). Con el límite en 1.000,00 el agregado es -100,00 y el
  # tope no lo alcanza, así que la atención deduce -100,00 y no deja nada no deducible.
  definition result.expenses equals [
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: -$100.00
      -- expense_class: GiftsAndLiberalities
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: true
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = -$100.00
  assertion result.non_deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_W4IS03_Coder_Mixto_Las_Dos_Salidas:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_W4IS03_Coder_Mixto_Las_Dos_Salidas:
  # Un gasto de cada tipo: una atención de 1.200,00 (límite 1.000,00), una disminución de valor de
  # 300,00 sin incremento previo que la ampare, un donativo puro de 50,00 y una retribución de fondos
  # propios de 2.000,00. Deducible: 1.000,00 + 0,00 + 0,00 + 0,00 = 1.000,00; el resto,
  # 200,00 + 300,00 + 50,00 + 2.000,00 = 2.550,00, es no deducible. Total 3.550,00.
  definition result.expenses equals [
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $1,200.00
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
      -- expense_amount: $300.00
      -- expense_class: FairValueDecreases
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
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00 };
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $2,000.00
      -- expense_class: OwnFundsRemuneration
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $1,000.00
  assertion result.non_deductible_expenses = $2,550.00
  assertion (result.deductible_expenses + result.non_deductible_expenses) = $3,550.00
```

```catala
#[test]
declaration scope Test_W4IS03_Coder_Atenciones_Mixtas_Bajo_El_Limite:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_W4IS03_Coder_Atenciones_Mixtas_Bajo_El_Limite:
  # Mezcla de signos bajo el tope: una atención de 1.200,00 y la devolución de otra de 300,00 suman un
  # agregado de 900,00, que cabe entero en el límite de 1.000,00 (1 por 100 de 100.000,00). Deducible
  # 900,00 y nada no deducible; las dos salidas suman las dos atenciones (decisión 8).
  definition result.expenses equals [
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $1,200.00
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
      -- expense_amount: -$300.00
      -- expense_class: GiftsAndLiberalities
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: true
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $900.00
  assertion result.non_deductible_expenses = $0.00
  assertion (result.deductible_expenses + result.non_deductible_expenses) = $900.00
```

```catala
#[test]
declaration scope Test_W4IS03_Coder_Atenciones_Mixtas_Sobre_El_Limite:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_W4IS03_Coder_Atenciones_Mixtas_Sobre_El_Limite:
  # La misma mezcla con el tope mordiendo: 1.200,00 menos 100,00 dan un agregado de 1.100,00 frente al
  # límite de 1.000,00, así que se deducen 1.000,00 y quedan 100,00 no deducibles. El tope se aplica una
  # sola vez al agregado y no por partida, de modo que el orden de las dos atenciones no cambia el par.
  definition result.expenses equals [
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $1,200.00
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
      -- expense_amount: -$100.00
      -- expense_class: GiftsAndLiberalities
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: true
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $1,000.00
  assertion result.non_deductible_expenses = $100.00
  assertion (result.deductible_expenses + result.non_deductible_expenses) = $1,100.00
```

```catala
#[test]
declaration scope Test_W4IS03_Coder_Paraiso_Fiscal_Negativo_Con_Prueba:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_W4IS03_Coder_Paraiso_Fiscal_Negativo_Con_Prueba:
  # Letra g): el gasto con una entidad de paraíso fiscal es deducible si el contribuyente prueba la
  # operación. Un importe negativo probado —la rectificación de un servicio ya deducido— llega con su
  # signo al deducible, sin suelo (decisión 9 y ADR 023 §2.1).
  definition result.expenses equals [
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: -$800.00
      -- expense_class: TaxHavenServices
      -- effective_transaction_proven: true
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = -$800.00
  assertion result.non_deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_W4IS03_Coder_Intragrupo_Negativo_Con_Motivos:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_W4IS03_Coder_Intragrupo_Negativo_Con_Motivos:
  # Letra h): con motivos económicos válidos acreditados el gasto financiero intragrupo es deducible, y
  # un importe negativo llega con su signo (decisión 9 y ADR 028 §0.2).
  definition result.expenses equals [
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: -$400.00
      -- expense_class: IntragroupAcquisitionFinancingExpenses
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: true
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = -$400.00
  assertion result.non_deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_W4IS03_Coder_Reversion_Disminucion_Valor_Solo_Conservacion:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_W4IS03_Coder_Reversion_Disminucion_Valor_Solo_Conservacion:
  # Letra l): reversión de una disminución de valor (-500,00) con un incremento previo de 200,00. Solo se
  # asevera la conservación de las dos salidas —que suman el importe entregado—, que es cierta con las dos
  # lecturas en liza: repartir -500,00 / 0,00 (el importe con su signo, el tope del incremento no muerde
  # porque el importe es negativo) o -200,00 / -300,00 (acotar la reversión por el incremento en valor
  # absoluto). El reparto no se asevera: queda abierto en la propuesta de ADR 038 §1 y en la duda del
  # cierre del ticket (decisión 14).
  definition result.expenses equals [
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: -$500.00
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
  assertion (result.deductible_expenses + result.non_deductible_expenses) = -$500.00
```

```catala
#[test]
declaration scope Test_W4IS03_Coder_Mezcla_De_Signos_Conservacion:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_W4IS03_Coder_Mezcla_De_Signos_Conservacion:
  # Cuatro partidas con los dos signos: una atención de -100,00 (deduce -100,00), una multa de -50,00
  # (letra c), no deducible entera), un donativo de 30,00 (letra e), no deducible) y una disminución de
  # valor de -20,00 sin incremento previo. Deducible -120,00 y no deducible -20,00: las dos salidas suman
  # las partidas entregadas (-140,00) y ninguna se acota en `$0` (decisiones 9 y 10).
  definition result.expenses equals [
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: -$100.00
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
      -- expense_amount: -$50.00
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
      -- expense_amount: $30.00
      -- expense_class: GiftsAndLiberalities
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00 };
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: -$20.00
      -- expense_class: FairValueDecreases
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = -$120.00
  assertion result.non_deductible_expenses = -$20.00
  assertion (result.deductible_expenses + result.non_deductible_expenses) = -$140.00
```

## 7. `LisSeverancePaymentDeduction` — frontera de `$0` y del millón

```catala
#[test]
declaration scope Test_W4IS03_Coder_Indemnizacion_Cero:
  output result scope Lis_non_deductible_expenses.LisSeverancePaymentDeduction

scope Test_W4IS03_Coder_Indemnizacion_Cero:
  # Un perceptor sin indemnización: el umbral es el millón (la cuantía obligatoria del Estatuto es
  # cero) y no hay nada que deducir ni que rechazar.
  definition result.severance_payment_for_each_recipient equals [$0.00]
  definition result.mandatory_employment_statute_amount equals $0.00
  assertion result.deductible_severance_payments = $0.00
  assertion result.non_deductible_severance_payments = $0.00
```

```catala
#[test]
declaration scope Test_W4IS03_Coder_Indemnizacion_Un_Centimo:
  output result scope Lis_non_deductible_expenses.LisSeverancePaymentDeduction

scope Test_W4IS03_Coder_Indemnizacion_Un_Centimo:
  # El primer céntimo de indemnización está muy por debajo del umbral del millón: es deducible entero.
  definition result.severance_payment_for_each_recipient equals [$0.01]
  definition result.mandatory_employment_statute_amount equals $0.00
  assertion result.deductible_severance_payments = $0.01
  assertion result.non_deductible_severance_payments = $0.00
```

```catala
#[test]
declaration scope Test_W4IS03_Coder_Umbral_Millon_Bajo:
  output result scope Lis_non_deductible_expenses.LisSeverancePaymentDeduction

scope Test_W4IS03_Coder_Umbral_Millon_Bajo:
  # Un céntimo por debajo del ordinal 1.º de la letra i): la indemnización es deducible entera.
  definition result.severance_payment_for_each_recipient equals [$999,999.99]
  definition result.mandatory_employment_statute_amount equals $0.00
  assertion result.deductible_severance_payments = $999,999.99
  assertion result.non_deductible_severance_payments = $0.00
```

```catala
#[test]
declaration scope Test_W4IS03_Coder_Umbral_Millon_Exacto:
  output result scope Lis_non_deductible_expenses.LisSeverancePaymentDeduction

scope Test_W4IS03_Coder_Umbral_Millon_Exacto:
  # «que excedan … del mayor de los siguientes importes»: la indemnización que iguala el millón no lo
  # excede, así que no hay exceso no deducible (ADR 003 §1.2).
  definition result.severance_payment_for_each_recipient equals [$1,000,000.00]
  definition result.mandatory_employment_statute_amount equals $0.00
  assertion result.deductible_severance_payments = $1,000,000.00
  assertion result.non_deductible_severance_payments = $0.00
```

```catala
#[test]
declaration scope Test_W4IS03_Coder_Umbral_Millon_Encima:
  output result scope Lis_non_deductible_expenses.LisSeverancePaymentDeduction

scope Test_W4IS03_Coder_Umbral_Millon_Encima:
  # Un céntimo por encima del millón: ese céntimo es el exceso no deducible del art. 15.i).
  definition result.severance_payment_for_each_recipient equals [$1,000,000.01]
  definition result.mandatory_employment_statute_amount equals $0.00
  assertion result.deductible_severance_payments = $1,000,000.00
  assertion result.non_deductible_severance_payments = $0.01
```

```catala
#[test]
declaration scope Test_W4IS03_Coder_Estatuto_Mayor_Que_El_Millon:
  output result scope Lis_non_deductible_expenses.LisSeverancePaymentDeduction

scope Test_W4IS03_Coder_Estatuto_Mayor_Que_El_Millon:
  # «del mayor de los siguientes importes»: cuando la cuantía obligatoria del Estatuto supera el
  # millón, el umbral es la del Estatuto (1.200.000,00) y la indemnización de 1.300.000,00 deja
  # 100.000,00 no deducibles.
  definition result.severance_payment_for_each_recipient equals [$1,300,000.00]
  definition result.mandatory_employment_statute_amount equals $1,200,000.00
  assertion result.deductible_severance_payments = $1,200,000.00
  assertion result.non_deductible_severance_payments = $100,000.00
```

```catala
#[test]
declaration scope Test_W4IS03_Coder_Estatuto_Menor_Que_El_Millon:
  output result scope Lis_non_deductible_expenses.LisSeverancePaymentDeduction

scope Test_W4IS03_Coder_Estatuto_Menor_Que_El_Millon:
  # La cuantía obligatoria del Estatuto (180.000,00) es menor que el millón, así que el umbral sigue
  # siendo el millón: la indemnización de 200.000,00 es deducible entera.
  definition result.severance_payment_for_each_recipient equals [$200,000.00]
  definition result.mandatory_employment_statute_amount equals $180,000.00
  assertion result.deductible_severance_payments = $200,000.00
  assertion result.non_deductible_severance_payments = $0.00
```

```catala
#[test]
declaration scope Test_W4IS03_Coder_Varios_Perceptores:
  output result scope Lis_non_deductible_expenses.LisSeverancePaymentDeduction

scope Test_W4IS03_Coder_Varios_Perceptores:
  # El límite es «para cada perceptor»: 500.000,00 deduce entero y 1.500.000,00 deja 500.000,00 no
  # deducibles. Deducible 1.500.000,00 y no deducible 500.000,00.
  definition result.severance_payment_for_each_recipient equals [$500,000.00; $1,500,000.00]
  definition result.mandatory_employment_statute_amount equals $0.00
  assertion result.deductible_severance_payments = $1,500,000.00
  assertion result.non_deductible_severance_payments = $500,000.00
  assertion (result.deductible_severance_payments + result.non_deductible_severance_payments)
    = $2,000,000.00
```

```catala
#[test]
declaration scope Test_W4IS03_Coder_Sin_Perceptores:
  output result scope Lis_non_deductible_expenses.LisSeverancePaymentDeduction

scope Test_W4IS03_Coder_Sin_Perceptores:
  # Lista de perceptores vacía: no hay indemnización satisfecha, luego no hay nada deducible.
  definition result.severance_payment_for_each_recipient equals []
  definition result.mandatory_employment_statute_amount equals $1,000,000.00
  assertion result.deductible_severance_payments = $0.00
  assertion result.non_deductible_severance_payments = $0.00
```

```catala
#[test]
declaration scope Test_W4IS03_Coder_Indemnizacion_Negativa:
  output result scope Lis_non_deductible_expenses.LisSeverancePaymentDeduction

scope Test_W4IS03_Coder_Indemnizacion_Negativa:
  # Una indemnización negativa es la devolución de una indemnización satisfecha: llega con su signo y
  # resta de las demás, porque la indemnización es un gasto de la base y el artículo no la acota
  # (decisión 9, ADR 023 §2.1 y ADR 028 §0.2). El umbral es el mayor de 1.000.000,00 y 0,00 y no la
  # alcanza, así que deduce -1.234,56 y no deja nada no deducible.
  definition result.severance_payment_for_each_recipient equals [-$1,234.56]
  definition result.mandatory_employment_statute_amount equals $0.00
  assertion result.deductible_severance_payments = -$1,234.56
  assertion result.non_deductible_severance_payments = $0.00
```

```catala
#[test]
declaration scope Test_W4IS03_Coder_Indemnizacion_Mixta_Con_Devolucion:
  output result scope Lis_non_deductible_expenses.LisSeverancePaymentDeduction

scope Test_W4IS03_Coder_Indemnizacion_Mixta_Con_Devolucion:
  # Mezcla de signos con el umbral del millón: 2.000.000,00 dejan 1.000.000,00 deducibles y 1.000.000,00
  # no deducibles, y la devolución de 1.234,56 resta del deducible en lugar de acotarse en `$0`, de modo
  # que el par es 998.765,44 / 1.000.000,00 y las dos salidas suman lo satisfecho (1.998.765,44). El
  # perceptor es cada importe de la lista: la devolución no compensa el exceso del otro perceptor
  # (decisión 9 y decisión 10).
  definition result.severance_payment_for_each_recipient equals [$2,000,000.00; -$1,234.56]
  definition result.mandatory_employment_statute_amount equals $0.00
  assertion result.deductible_severance_payments = $998,765.44
  assertion result.non_deductible_severance_payments = $1,000,000.00
  assertion (result.deductible_severance_payments + result.non_deductible_severance_payments)
    = $1,998,765.44
```
