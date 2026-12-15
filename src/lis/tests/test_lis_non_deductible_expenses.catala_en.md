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
prueban vacías y con un solo elemento. `negative_money`: se prueban un gasto negativo, una atención negativa
y una indemnización negativa, que son importes fuera de dominio y no minoran las demás partidas.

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
  # **Caso bloqueado (ADR 039 §2).** Con cifra de negocios negativa el texto no dice qué es el «límite
  # del 1 por ciento»: acotar el techo en `$0` (lectura A, la implementada), arrastrarlo con su signo
  # o dejarlo sin efecto dan importes distintos y no hay fuente que decida. El caso deja de aseverar
  # el reparto y solo conserva la suma, hasta que haya arbitraje; el dubte queda en el cierre con
  # severidad alta y `needs_adr`.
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
  assertion result.deductible_expenses + result.non_deductible_expenses = $500.00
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

Los casos de esta sección ejercitan **solo disminuciones positivas**. La **reversión** de una
disminución de valor razonable —el mismo hecho con importe negativo— no es una disminución: la
gobierna el art. 11.5 («No se integrará en la base imponible la reversión de gastos que no hayan sido
fiscalmente deducibles»), que no está entre los artículos congelados de `W4-IS-03` y cuyo contrato
está **bloqueado en `W4-IS-11`** (`docs/ADR/039-propuesta-techo-y-reversion.md` §1 y §3). Este fichero
no entrega ningún importe negativo de `FairValueDecreases` ni asevera su reparto, y la duda queda
registrada en el cierre del ticket con la severidad que fija el ADR 039 §1 (puede cambiar un
resultado). Este rol no toca el fichero ni el cierre del Oracle. La evidencia de la reversión que la
PR #47 borró de su propio diff vive hoy solo en la rama del Oracle `review-fix/is03-oracle-r2-20261215`,
no fusionada: reponerla en `main` es paso del Oracle y del Planner, no de este rol, y queda declarado
como pendiente en vez de afirmar que ya está restaurada.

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

## 6. Clase `negative_money` — importes fuera de dominio

Los casos de esta sección son el límite declarado de la clase de entrada `negative_money`, no el
contrato del consumidor: un gasto del período llega con importe positivo (§9.1). Aquí se fija lo que
el módulo hace con un importe negativo —acotarlo en `$0` al deducir y conservar el signo en la
partida no deducible— para que las dos salidas sigan sumando lo entregado, sin acreditar su
calificación.

```catala
#[test]
declaration scope Test_W4IS03_Coder_Gasto_Negativo:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_W4IS03_Coder_Gasto_Negativo:
  # Un gasto negativo no es una base de deducción: el suelo en `$0` de cada partida (ADR 003 §4.1) lo
  # deja sin importe deducible y el importe negativo se conserva en la partida no deducible, de modo
  # que las dos salidas siguen sumando el gasto del llamador.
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
  # Una atención negativa no resta del límite del 1 por 100 ni de las demás atenciones: se acota en
  # `$0` antes de sumarse y no habilita deducción.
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
  assertion result.deductible_expenses = $0.00
  assertion result.non_deductible_expenses = -$100.00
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
  # Una indemnización negativa (fuera de dominio) no genera gasto deducible: la partida se acota en
  # `$0` y el importe negativo se conserva en lo no deducible (ADR 003 §4.1).
  definition result.severance_payment_for_each_recipient equals [-$1,234.56]
  definition result.mandatory_employment_statute_amount equals $0.00
  assertion result.deductible_severance_payments = $0.00
  assertion result.non_deductible_severance_payments = -$1,234.56
```

## 8. Art. 15.e), párrafo cuarto — el estado válido de la excepción del administrador

El párrafo cuarto exceptúa de la letra e) «las retribuciones a los administradores por el desempeño
de funciones de alta dirección, u otras funciones derivadas de un contrato de carácter laboral con la
entidad». La excepción no la activa la condición de administrador: la activa el hecho de que la
retribución retribuya funciones de alta dirección o derive de un contrato laboral, y ese hecho lo
califica el llamador (`is_high_management_director_remuneration`, ADR 020 §7). Los dos casos de esta
sección fijan las dos orillas del estado válido.

**Lo que estos casos no dicen.** «Deducible» en este `scope` significa «no excluido por el art. 15»
(decisión 11 del módulo), no «gasto deducible en la base imponible». Que la retribución del
administrador sea además deducible exige los requisitos generales —la inscripción contable del
art. 11.3.1.º, que el Planner asigna a `LisAccountingImputation` (`W4-IS-07`), y la calificación
estatutaria y el límite de la LSC, que publican `W4-LSC-05` y `W4-LSC-06`— y la correlación con los
ingresos cuando el llamador no la aporte como hecho. Nada de eso se asevera aquí.

```catala
#[test]
declaration scope Test_W4IS03_Delimitacion_Remuneracion_Sin_Funcion_De_Alta_Direccion:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_W4IS03_Delimitacion_Remuneracion_Sin_Funcion_De_Alta_Direccion:
  # Orilla de no deducibilidad del art. 15: una retribución de 60.000,00 que no retribuye funciones
  # de alta dirección ni deriva de un contrato laboral (el hecho llega a false) sigue dentro de la
  # letra e) como donativo o liberalidad. Ser administrador no la saca de la letra por sí solo.
  definition result.expenses equals [
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $60,000.00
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
  assertion result.non_deductible_expenses = $60,000.00
```

```catala
#[test]
declaration scope Test_W4IS03_Delimitacion_Remuneracion_Alta_Direccion_Estado_Valido:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_W4IS03_Delimitacion_Remuneracion_Alta_Direccion_Estado_Valido:
  # Orilla opuesta: 80.000,00 que sí retribuyen funciones de alta dirección (el hecho llega a true)
  # quedan fuera de la letra e) y el art. 15 no las excluye; el `scope` publica 80.000,00 como no
  # excluidas. No se asevera que sean deducibles en la base imponible: eso depende del art. 11.3.1.º
  # (W4-IS-07) y de la calificación de la LSC (W4-LSC-05 y W4-LSC-06), que este módulo no calcula.
  definition result.expenses equals [
    Lis_non_deductible_expenses.LisExpenseItem {
      -- expense_amount: $80,000.00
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
  assertion result.deductible_expenses = $80,000.00
  assertion result.non_deductible_expenses = $0.00
```

## 9. Contrato del consumidor: los hechos que hacen determinista la base

El módulo no reclasifica gastos ni valora pruebas (decisión 1 del módulo): recibe, por cada gasto del
período, su importe, su clase y los hechos que el precepto exige. De ahí que la base solo sea
determinista si el llamador **acredita** cuatro hechos. Esta sección los fija como contrato del
consumidor y **no cambia el módulo**: no hay salida nueva, ni estado, ni recongelado de la metadata
(ADR 056). Lo que se delimita son los hechos que el llamador entrega, no lo que el `scope` calcula.

1. **Gasto devengado positivo.** `LisExpenseItem.expense_amount` llega con el importe del gasto
   devengado en el período, que es positivo en el caso normal («Los que representen una retribución
   de los fondos propios», art. 15.a) y ss.). Un importe negativo no es un gasto: es una reversión o
   un ingreso, y su integración la gobierna el art. 11.5, que no está entre los artículos congelados
   de `W4-IS-03` y cuyo contrato está bloqueado en `W4-IS-11`
   (`docs/ADR/039-propuesta-techo-y-reversion.md` §1 y §3). Los casos de §6 conservan la clase de
   entrada `negative_money` como **límite declarado**: el módulo acota en `$0` lo que deduce y
   conserva el signo en la partida no deducible para que las dos salidas sigan sumando el importe
   entregado, pero no acredita la calificación de un importe negativo ni la ruta puede consumirlo
   como gasto del período.
2. **Cifra de negocios no negativa.** `net_turnover_amount` es «el importe neto de la cifra de
   negocios del período impositivo» (art. 15.e), párrafo tercero), una magnitud no negativa. Con una
   cifra negativa el «límite del 1 por ciento» no tiene lectura única —acotarlo en `$0`, arrastrar su
   signo o dejarlo sin efecto dan importes distintos y ninguna es texto legal—, así que
   `Test_W4IS03_Coder_Cifra_De_Negocios_Negativa` (§3) se queda como duda `alta` con `needs_adr` en
   el cierre (ADR 039 §2) y no como contrato: solo asevera la suma de las dos salidas, no el reparto.
3. **Sin reversión.** Ninguna entrada de `FairValueDecreases` con importe negativo. La disminución de
   valor del art. 15.l) es deducible hasta el incremento previo ya integrado en la base; la
   **reversión** del art. 11.5 («No se integrará en la base imponible la reversión de gastos que no
   hayan sido fiscalmente deducibles») es otro hecho, con un reparto propio entre la parte deducida en
   origen y la no deducida, y está bloqueada en `W4-IS-11` (ADR 039 §1 y §3). Los casos de §5
   entregan solo disminuciones positivas y así lo declaran.
4. **«No excluido por el art. 15» no es «deducible en la base imponible».** `deductible_expenses` es
   el importe que el art. 15 **no excluye** (decisión 11 del módulo). Que ese gasto sea además
   deducible exige los requisitos generales: la inscripción contable del art. 11.3.1.º, que el
   Planner asigna a `LisAccountingImputation` (`W4-IS-07`); la calificación estatutaria y el límite
   de la LSC, que publican `W4-LSC-05` y `W4-LSC-06`; y la correlación con los ingresos cuando el
   llamador no la aporte como hecho (`is_correlated_with_income`). Nada de eso se asevera aquí, y el
   nombre de la salida no lo insinúa: es el resto de la lista del art. 15, no una base certificada.

| Hecho que el consumidor acredita | Campo | Si falta | Dónde queda |
| :--- | :--- | :--- | :--- |
| Gasto devengado positivo | `expense_amount` | el suelo de `$0` y la conservación del signo evitan que reste, y la calificación no se acredita | §6 y ADR 056 §2 |
| Cifra de negocios no negativa | `net_turnover_amount` | el techo del 1 por 100 no tiene lectura única | duda `alta`/`needs_adr`, ADR 039 §2 |
| Sin reversión de valor razonable | `FairValueDecreases` con importe positivo | el reparto de la reversión no está modelado | `W4-IS-11`, ADR 039 §1 y §3 |
| Requisitos generales de deducibilidad | art. 11.3.1.º y calificación de la LSC | el importe sigue siendo «no excluido» por el art. 15 | `W4-IS-07`, `W4-LSC-05` y `W4-LSC-06` |

Ningún caso de este fichero asevera la base imponible del período ni la deducibilidad completa de un
gasto: la ruta que compone el actor sociedad recibe `deductible_expenses` como una partida de la lista
del art. 15, y la base del art. 10 la publica `Lis_taxable_base` con su propia certificación de
correcciones completas (ADR 038 §13 bis y §17.2). Que el art. 15 no excluya un gasto no completa esa
certificación.
