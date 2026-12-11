> Using Andalucia_legal_defence_and_donations_deductions

# Tests de frontera — W2-AN-10. Deducciones por gastos de defensa jurídica de la relación laboral y
# por donativos con finalidad ecológica

Los dos umbrales del ticket son los topes de los arts. 21.1 —«con el límite de 200 euros»— y 22.2
—«El límite de deducción aplicable será de 150 euros»— y se prueban en `u-0.01`, `u` y `u+0.01`. El
del art. 21 recae sobre el propio importe satisfecho, de modo que su `u+0.01` se ve directamente en la
entrada ($200.01, que el límite devuelve a $200.00). El del art. 22 recae sobre el 10 por ciento de la
donación, así que su frontera se alcanza con una donación de $1,500.00; el punto $150.01 solo existe en
el producto sin tope y el límite lo devuelve a $150.00.

La clase de entrada del ticket, `negative_money`, se cubre con las dos entradas en importe negativo: el
suelo en `$0` del ADR 003 §4.1 no puede dejar una deducción negativa. Las dos entradas se prueban
además en `$0` y en `$0.01`.

Los importes esperados están calculados a mano desde los arts. 21 y 22 de la Ley 5/2021, sin ejecutar
el módulo: `min(gasto; 200)` y `min(10 % × donación; 150)`, cada uno acotado en `$0` y el segundo con
una sola conversión a `money` al céntimo (ADR 003 §3.d.1 y §4.1).

## Cero y un céntimo en las dos entradas

```catala
#[test]
declaration scope Test_W2AN10_Defensa_Cero_Sin_Deduccion:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaLegalDefenceExpensesDeduction
scope Test_W2AN10_Defensa_Cero_Sin_Deduccion:
  definition result.legal_defence_expenses equals $0
  # Sin gasto satisfecho no hay deducción.
  assertion result.legal_defence_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN10_Defensa_Un_Centimo:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaLegalDefenceExpensesDeduction
scope Test_W2AN10_Defensa_Un_Centimo:
  definition result.legal_defence_expenses equals $0.01
  # El art. 21 deduce el importe satisfecho: un céntimo de gasto son un céntimo de deducción.
  assertion result.legal_defence_expenses_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2AN10_Donativos_Cero_Sin_Deduccion:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaEcologicalDonationsDeduction
scope Test_W2AN10_Donativos_Cero_Sin_Deduccion:
  definition result.ecological_donations_amount equals $0
  # Sin cantidades donadas, el 10 por ciento es cero.
  assertion result.ecological_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN10_Donativos_Un_Centimo_Sin_Deduccion:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaEcologicalDonationsDeduction
scope Test_W2AN10_Donativos_Un_Centimo_Sin_Deduccion:
  definition result.ecological_donations_amount equals $0.01
  # El 10 % de un céntimo son 0,001 euros: no llega al céntimo y la deducción es cero.
  assertion result.ecological_donations_deduction = $0.00
```

## Art. 21.1: límite de 200 euros

```catala
#[test]
declaration scope Test_W2AN10_Defensa_Tope_Doscientos_U_Menos:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaLegalDefenceExpensesDeduction
scope Test_W2AN10_Defensa_Tope_Doscientos_U_Menos:
  definition result.legal_defence_expenses equals $199.99
  # u-0.01: el gasto satisfecho queda un céntimo por debajo del límite del art. 21.1.
  assertion result.legal_defence_expenses_deduction = $199.99
```

```catala
#[test]
declaration scope Test_W2AN10_Defensa_Tope_Doscientos_U:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaLegalDefenceExpensesDeduction
scope Test_W2AN10_Defensa_Tope_Doscientos_U:
  definition result.legal_defence_expenses equals $200.00
  # u: el gasto es exactamente el límite de 200 euros del art. 21.1 y se deduce entero.
  assertion result.legal_defence_expenses_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2AN10_Defensa_Tope_Doscientos_U_Mas:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaLegalDefenceExpensesDeduction
scope Test_W2AN10_Defensa_Tope_Doscientos_U_Mas:
  definition result.legal_defence_expenses equals $200.01
  # u+0.01: el gasto supera el límite en un céntimo y la deducción se queda en los 200 euros, porque
  # el art. 21.1 acota el importe satisfecho y no lo deduce entero.
  assertion result.legal_defence_expenses_deduction = $200.00
```

## Art. 22.2: límite de 150 euros sobre el 10 por ciento de la donación

```catala
#[test]
declaration scope Test_W2AN10_Donativos_Tope_Ciento_Cincuenta_U_Menos:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaEcologicalDonationsDeduction
scope Test_W2AN10_Donativos_Tope_Ciento_Cincuenta_U_Menos:
  definition result.ecological_donations_amount equals $1,499.90
  # u-0.01: el 10 % de 1.499,90 son 149,99, un céntimo por debajo del límite del art. 22.2.
  assertion result.ecological_donations_deduction = $149.99
```

```catala
#[test]
declaration scope Test_W2AN10_Donativos_Tope_Ciento_Cincuenta_U:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaEcologicalDonationsDeduction
scope Test_W2AN10_Donativos_Tope_Ciento_Cincuenta_U:
  definition result.ecological_donations_amount equals $1,500.00
  # u: el 10 % de 1.500,00 son exactamente los 150 euros del art. 22.2.
  assertion result.ecological_donations_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AN10_Donativos_Tope_Ciento_Cincuenta_U_Mas:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaEcologicalDonationsDeduction
scope Test_W2AN10_Donativos_Tope_Ciento_Cincuenta_U_Mas:
  definition result.ecological_donations_amount equals $1,500.10
  # u+0.01: el 10 % de 1.500,10 son 150,01 euros sin tope —el punto u+0.01 de un límite no es
  # alcanzable como resultado— y el art. 22.2 los devuelve a 150,00.
  assertion result.ecological_donations_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AN10_Donativos_Muy_Por_Encima_Del_Tope:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaEcologicalDonationsDeduction
scope Test_W2AN10_Donativos_Muy_Por_Encima_Del_Tope:
  definition result.ecological_donations_amount equals $9,000.00
  # El 10 % de 9.000,00 son 900,00 euros y el límite del art. 22.2 deja la deducción en 150,00.
  assertion result.ecological_donations_deduction = $150.00
```

## Redondeo único del art. 22.1

```catala
#[test]
declaration scope Test_W2AN10_Donativos_Redondeo_Al_Centimo_Superior:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaEcologicalDonationsDeduction
scope Test_W2AN10_Donativos_Redondeo_Al_Centimo_Superior:
  definition result.ecological_donations_amount equals $1,234.56
  # El 10 % de 1.234,56 son 123,456 euros: la única conversión a `money` redondea al céntimo más
  # próximo, 123,46, y no trunca a 123,45 (ADR 003 §3.d.1 y §3.e.1).
  assertion result.ecological_donations_deduction = $123.46
```

```catala
#[test]
declaration scope Test_W2AN10_Donativos_Redondeo_Al_Centimo_Inferior:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaEcologicalDonationsDeduction
scope Test_W2AN10_Donativos_Redondeo_Al_Centimo_Inferior:
  definition result.ecological_donations_amount equals $1,234.54
  # El 10 % de 1.234,54 son 123,454 euros: la conversión única redondea a 123,45.
  assertion result.ecological_donations_deduction = $123.45
```

## `negative_money`: suelo en `$0` en las dos deducciones

```catala
#[test]
declaration scope Test_W2AN10_Defensa_Negativa_Suelo_Cero:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaLegalDefenceExpensesDeduction
scope Test_W2AN10_Defensa_Negativa_Suelo_Cero:
  definition result.legal_defence_expenses equals -$1,234.56
  # Un gasto negativo —dato fuera de dominio del llamador— no puede producir una deducción negativa:
  # el importe se acota en $0 (ADR 003 §4.1).
  assertion result.legal_defence_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN10_Donativos_Negativos_Suelo_Cero:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaEcologicalDonationsDeduction
scope Test_W2AN10_Donativos_Negativos_Suelo_Cero:
  definition result.ecological_donations_amount equals -$1,234.56
  # La donación negativa da -123,456 euros y el suelo en $0 la deja en cero, sin compensar con nada
  # (ADR 003 §4.1).
  assertion result.ecological_donations_deduction = $0.00
```
