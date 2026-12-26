> Using Navarre_movable_capital_gross

# Tests (Oracle) — W2-NA-11 Navarra: rendimientos íntegros del capital mobiliario (arts. 27, 28 y 29)

**Oracle ciego.** Los valores esperados se calculan a mano desde el texto fijado y la
`catala-metadata` congelada en `docs/wave2_backlog/navarra.json` (huella
`a00ed6c6a303846d8659d2711a9b099b3da20b478566500c819ae89f95ebc571`). No se ha leído el módulo
del Coder ni sus tests.

Texto fijado: `sources/ccaa/2026/navarra/BON-n-2008-90013.md`, artículos **27** (línea 873),
**28** (línea 883) y **29** (línea 923), en la redacción consolidada fijada.

## 1. Lectura literal y aritmética

1. **Art. 28.a) — dividendos.** Los dividendos y participaciones en beneficios son rendimientos
   íntegros por la participación en fondos propios; se integran siempre, sin condición de
   permanencia ni de porcentaje.
2. **Art. 28.d) — prima de emisión, regla del párrafo primero.** «El importe obtenido minorará,
   hasta su anulación, el valor de adquisición ... y el exceso que pudiera resultar tributará como
   rendimiento». Con `P = share_premium_distribution` y `A = acquisition_value_of_shares`:
   minoración `min(P, A)`, valor ajustado `max(A - P, 0)` y exceso tributable `max(P - A, 0)`.
3. **Art. 28.d), párrafos segundo a cuarto — valores no admitidos a negociación.** Si
   `D = equity_value_last_closed_year - acquisition_value_of_shares` es **positiva**, el importe de
   la prima se considera rendimiento con el límite de `D`: tributa `min(P, D)`. El exceso sobre ese
   límite, `P - D`, minora el valor de adquisición conforme al párrafo primero (hasta anularlo) y
   el exceso que aún quede sobre el valor de adquisición también tributa. Por tanto:
   `tributa = min(P, D) + max(0, P - D - A)` y `A_ajustado = A - min(max(0, P - D), A)`.
   Si `D <= 0` no se aplica el párrafo segundo y rige la regla general del punto 2.
4. **Art. 29.2 — transmisión de activos financieros.** Rendimiento =
   `transfer_value_of_financial_assets - acquisition_value_of_financial_assets - accessory_expenses`,
   en `decimal`. Si es negativo y `homogeneous_assets_acquired_within_two_months` es verdadero,
   «se integrarán a medida que se transmitan los activos financieros que permanezcan en el
   patrimonio»: no entra en el rendimiento íntegro del período y se publica como importe diferido
   con su signo negativo. Si el booleano es falso, el rendimiento negativo se integra en el
   período con su signo (un rendimiento negativo conserva su signo; no hay cláusula de no
   negatividad).
5. **Art. 28.e) — derechos económicos de carácter especial.** La interfaz congelada no trae una
   magnitud para esas cantidades; solo `holding_years` y `group_participation_percentage`. El texto
   exige al menos cinco años ininterrumpidos y un 1 % conjunto de participación para ese supuesto.
   Esos requisitos no condicionan la regla de prima de emisión del art. 28.d); el caso §3.17
   comprueba que la prima sujeta al límite de fondos propios se calcula aunque no se alcance ninguno.
6. **Redondeo único.** Los componentes se suman en `decimal` y se convierten a `money` una sola vez
   por salida (ADR 003 §3.d), con redondeo al céntimo más próximo y mitad alejándose de cero.

## 2. Aritmética de la prima de emisión

| Caso | P | A | E | D = E - A | Prima tributable | A ajustado |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| general | 3.000,00 | 10.000,00 | 8.000,00 | -2.000,00 | 0,00 | 7.000,00 |
| general, exceso | 12.000,00 | 10.000,00 | 8.000,00 | -2.000,00 | 2.000,00 | 0,00 |
| no negociados, dentro del límite | 4.000,00 | 10.000,00 | 16.000,00 | 6.000,00 | 4.000,00 | 10.000,00 |
| no negociados, en el límite | 6.000,00 | 10.000,00 | 16.000,00 | 6.000,00 | 6.000,00 | 10.000,00 |
| no negociados, exceso | 8.000,00 | 10.000,00 | 16.000,00 | 6.000,00 | 6.000,00 | 8.000,00 |
| no negociados, sobrepasa A | 20.000,00 | 10.000,00 | 16.000,00 | 6.000,00 | 10.000,00 | 0,00 |

## 3. Casos

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA11_Dividends_And_Interest:
  output result scope Navarre_movable_capital_gross.NavarreMovableCapitalGross
scope Test_Oracle_Navarra_W2NA11_Dividends_And_Interest:
  # Dividendos 1.000,00 + intereses 2.000,00 = 3.000,00. Sin prima, el valor de
  # adquisición de las acciones queda intacto en 5.000,00.
  definition result.dividends_received equals $1,000.00
  definition result.share_premium_distribution equals $0.00
  definition result.acquisition_value_of_shares equals $5,000.00
  definition result.equity_value_last_closed_year equals $5,000.00
  definition result.holding_years equals 5
  definition result.group_participation_percentage equals 0.01
  definition result.interest_income equals $2,000.00
  definition result.transfer_value_of_financial_assets equals $0.00
  definition result.acquisition_value_of_financial_assets equals $0.00
  definition result.accessory_expenses equals $0.00
  definition result.homogeneous_assets_acquired_within_two_months equals false
  assertion result.movable_capital_income_gross = $3,000.00
  assertion result.adjusted_acquisition_value = $5,000.00
  assertion result.deferred_negative_income = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA11_Premium_General_Reduces_Acquisition:
  output result scope Navarre_movable_capital_gross.NavarreMovableCapitalGross
scope Test_Oracle_Navarra_W2NA11_Premium_General_Reduces_Acquisition:
  # D = 8.000,00 - 10.000,00 = -2.000,00 (no positiva): regla general.
  # La prima 3.000,00 reduce el valor de adquisición a 7.000,00 sin exceso.
  definition result.dividends_received equals $0.00
  definition result.share_premium_distribution equals $3,000.00
  definition result.acquisition_value_of_shares equals $10,000.00
  definition result.equity_value_last_closed_year equals $8,000.00
  definition result.holding_years equals 5
  definition result.group_participation_percentage equals 0.01
  definition result.interest_income equals $0.00
  definition result.transfer_value_of_financial_assets equals $0.00
  definition result.acquisition_value_of_financial_assets equals $0.00
  definition result.accessory_expenses equals $0.00
  definition result.homogeneous_assets_acquired_within_two_months equals false
  assertion result.movable_capital_income_gross = $0.00
  assertion result.adjusted_acquisition_value = $7,000.00
  assertion result.deferred_negative_income = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA11_Premium_General_Excess:
  output result scope Navarre_movable_capital_gross.NavarreMovableCapitalGross
scope Test_Oracle_Navarra_W2NA11_Premium_General_Excess:
  # Prima 12.000,00 sobre adquisición 10.000,00: anula el valor (0,00) y el
  # exceso 2.000,00 tributa como rendimiento íntegro.
  definition result.dividends_received equals $0.00
  definition result.share_premium_distribution equals $12,000.00
  definition result.acquisition_value_of_shares equals $10,000.00
  definition result.equity_value_last_closed_year equals $8,000.00
  definition result.holding_years equals 5
  definition result.group_participation_percentage equals 0.01
  definition result.interest_income equals $0.00
  definition result.transfer_value_of_financial_assets equals $0.00
  definition result.acquisition_value_of_financial_assets equals $0.00
  definition result.accessory_expenses equals $0.00
  definition result.homogeneous_assets_acquired_within_two_months equals false
  assertion result.movable_capital_income_gross = $2,000.00
  assertion result.adjusted_acquisition_value = $0.00
  assertion result.deferred_negative_income = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA11_Premium_Equals_Acquisition:
  output result scope Navarre_movable_capital_gross.NavarreMovableCapitalGross
scope Test_Oracle_Navarra_W2NA11_Premium_Equals_Acquisition:
  # Prima igual al valor de adquisición (10.000,00): lo anula exactamente y no
  # queda exceso tributable.
  definition result.dividends_received equals $0.00
  definition result.share_premium_distribution equals $10,000.00
  definition result.acquisition_value_of_shares equals $10,000.00
  definition result.equity_value_last_closed_year equals $8,000.00
  definition result.holding_years equals 5
  definition result.group_participation_percentage equals 0.01
  definition result.interest_income equals $0.00
  definition result.transfer_value_of_financial_assets equals $0.00
  definition result.acquisition_value_of_financial_assets equals $0.00
  definition result.accessory_expenses equals $0.00
  definition result.homogeneous_assets_acquired_within_two_months equals false
  assertion result.movable_capital_income_gross = $0.00
  assertion result.adjusted_acquisition_value = $0.00
  assertion result.deferred_negative_income = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA11_Premium_NonListed_Within_Positive_Difference:
  output result scope Navarre_movable_capital_gross.NavarreMovableCapitalGross
scope Test_Oracle_Navarra_W2NA11_Premium_NonListed_Within_Positive_Difference:
  # Valores no admitidos a negociación: D = 16.000,00 - 10.000,00 = 6.000,00 > 0.
  # La prima 4.000,00 se considera rendimiento con el límite de D; no minora el
  # valor de adquisición, que sigue en 10.000,00.
  definition result.dividends_received equals $0.00
  definition result.share_premium_distribution equals $4,000.00
  definition result.acquisition_value_of_shares equals $10,000.00
  definition result.equity_value_last_closed_year equals $16,000.00
  definition result.holding_years equals 5
  definition result.group_participation_percentage equals 0.01
  definition result.interest_income equals $0.00
  definition result.transfer_value_of_financial_assets equals $0.00
  definition result.acquisition_value_of_financial_assets equals $0.00
  definition result.accessory_expenses equals $0.00
  definition result.homogeneous_assets_acquired_within_two_months equals false
  assertion result.movable_capital_income_gross = $4,000.00
  assertion result.adjusted_acquisition_value = $10,000.00
  assertion result.deferred_negative_income = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA11_Premium_NonListed_At_Difference_Limit:
  output result scope Navarre_movable_capital_gross.NavarreMovableCapitalGross
scope Test_Oracle_Navarra_W2NA11_Premium_NonListed_At_Difference_Limit:
  # D = 6.000,00 y prima = 6.000,00: todo el importe es rendimiento (6.000,00) y
  # no hay exceso sobre el límite; el valor de adquisición no se toca.
  definition result.dividends_received equals $0.00
  definition result.share_premium_distribution equals $6,000.00
  definition result.acquisition_value_of_shares equals $10,000.00
  definition result.equity_value_last_closed_year equals $16,000.00
  definition result.holding_years equals 5
  definition result.group_participation_percentage equals 0.01
  definition result.interest_income equals $0.00
  definition result.transfer_value_of_financial_assets equals $0.00
  definition result.acquisition_value_of_financial_assets equals $0.00
  definition result.accessory_expenses equals $0.00
  definition result.homogeneous_assets_acquired_within_two_months equals false
  assertion result.movable_capital_income_gross = $6,000.00
  assertion result.adjusted_acquisition_value = $10,000.00
  assertion result.deferred_negative_income = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA11_Premium_NonListed_Excess_Reduces_Acquisition:
  output result scope Navarre_movable_capital_gross.NavarreMovableCapitalGross
scope Test_Oracle_Navarra_W2NA11_Premium_NonListed_Excess_Reduces_Acquisition:
  # D = 6.000,00 y prima = 8.000,00: tributan 6.000,00; el exceso de 2.000,00
  # sobre el límite minora el valor de adquisición de 10.000,00 a 8.000,00.
  definition result.dividends_received equals $0.00
  definition result.share_premium_distribution equals $8,000.00
  definition result.acquisition_value_of_shares equals $10,000.00
  definition result.equity_value_last_closed_year equals $16,000.00
  definition result.holding_years equals 5
  definition result.group_participation_percentage equals 0.01
  definition result.interest_income equals $0.00
  definition result.transfer_value_of_financial_assets equals $0.00
  definition result.acquisition_value_of_financial_assets equals $0.00
  definition result.accessory_expenses equals $0.00
  definition result.homogeneous_assets_acquired_within_two_months equals false
  assertion result.movable_capital_income_gross = $6,000.00
  assertion result.adjusted_acquisition_value = $8,000.00
  assertion result.deferred_negative_income = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA11_Premium_NonListed_Excess:
  output result scope Navarre_movable_capital_gross.NavarreMovableCapitalGross
scope Test_Oracle_Navarra_W2NA11_Premium_NonListed_Excess:
  # P = 20.000,00, D = 6.000,00, A = 10.000,00. Tributan 6.000,00 por el límite;
  # el exceso sobre el límite (14.000,00) anula el valor de adquisición (10.000,00)
  # y el resto (4.000,00) tributa conforme al párrafo primero: 6.000,00 + 4.000,00
  # = 10.000,00. Valor ajustado 0,00.
  definition result.dividends_received equals $0.00
  definition result.share_premium_distribution equals $20,000.00
  definition result.acquisition_value_of_shares equals $10,000.00
  definition result.equity_value_last_closed_year equals $16,000.00
  definition result.holding_years equals 5
  definition result.group_participation_percentage equals 0.01
  definition result.interest_income equals $0.00
  definition result.transfer_value_of_financial_assets equals $0.00
  definition result.acquisition_value_of_financial_assets equals $0.00
  definition result.accessory_expenses equals $0.00
  definition result.homogeneous_assets_acquired_within_two_months equals false
  assertion result.movable_capital_income_gross = $10,000.00
  assertion result.adjusted_acquisition_value = $0.00
  assertion result.deferred_negative_income = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA11_Premium_Zero_Difference_Is_General_Rule:
  output result scope Navarre_movable_capital_gross.NavarreMovableCapitalGross
scope Test_Oracle_Navarra_W2NA11_Premium_Zero_Difference_Is_General_Rule:
  # D = 10.000,00 - 10.000,00 = 0 no es positiva: no se aplica el párrafo
  # segundo. Prima 4.000,00 reduce el valor de adquisición a 6.000,00; nada tributa.
  definition result.dividends_received equals $0.00
  definition result.share_premium_distribution equals $4,000.00
  definition result.acquisition_value_of_shares equals $10,000.00
  definition result.equity_value_last_closed_year equals $10,000.00
  definition result.holding_years equals 5
  definition result.group_participation_percentage equals 0.01
  definition result.interest_income equals $0.00
  definition result.transfer_value_of_financial_assets equals $0.00
  definition result.acquisition_value_of_financial_assets equals $0.00
  definition result.accessory_expenses equals $0.00
  definition result.homogeneous_assets_acquired_within_two_months equals false
  assertion result.movable_capital_income_gross = $0.00
  assertion result.adjusted_acquisition_value = $6,000.00
  assertion result.deferred_negative_income = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA11_Financial_Asset_Transfer_Profit:
  output result scope Navarre_movable_capital_gross.NavarreMovableCapitalGross
scope Test_Oracle_Navarra_W2NA11_Financial_Asset_Transfer_Profit:
  # 12.000,00 - 9.000,00 - 500,00 = 2.500,00 de rendimiento positivo.
  definition result.dividends_received equals $0.00
  definition result.share_premium_distribution equals $0.00
  definition result.acquisition_value_of_shares equals $0.00
  definition result.equity_value_last_closed_year equals $0.00
  definition result.holding_years equals 5
  definition result.group_participation_percentage equals 0.01
  definition result.interest_income equals $0.00
  definition result.transfer_value_of_financial_assets equals $12,000.00
  definition result.acquisition_value_of_financial_assets equals $9,000.00
  definition result.accessory_expenses equals $500.00
  definition result.homogeneous_assets_acquired_within_two_months equals false
  assertion result.movable_capital_income_gross = $2,500.00
  assertion result.adjusted_acquisition_value = $0.00
  assertion result.deferred_negative_income = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA11_Financial_Asset_Transfer_Loss_Included:
  output result scope Navarre_movable_capital_gross.NavarreMovableCapitalGross
scope Test_Oracle_Navarra_W2NA11_Financial_Asset_Transfer_Loss_Included:
  # 8.000,00 - 10.000,00 - 500,00 = -2.500,00. No hay activos homogéneos
  # adquiridos en los dos meses: el rendimiento negativo se integra con su signo.
  definition result.dividends_received equals $0.00
  definition result.share_premium_distribution equals $0.00
  definition result.acquisition_value_of_shares equals $0.00
  definition result.equity_value_last_closed_year equals $0.00
  definition result.holding_years equals 5
  definition result.group_participation_percentage equals 0.01
  definition result.interest_income equals $0.00
  definition result.transfer_value_of_financial_assets equals $8,000.00
  definition result.acquisition_value_of_financial_assets equals $10,000.00
  definition result.accessory_expenses equals $500.00
  definition result.homogeneous_assets_acquired_within_two_months equals false
  assertion result.movable_capital_income_gross = -$2,500.00
  assertion result.adjusted_acquisition_value = $0.00
  assertion result.deferred_negative_income = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA11_Financial_Asset_Transfer_Loss_Deferred:
  output result scope Navarre_movable_capital_gross.NavarreMovableCapitalGross
scope Test_Oracle_Navarra_W2NA11_Financial_Asset_Transfer_Loss_Deferred:
  # Misma pérdida de -2.500,00 pero con activos financieros homogéneos adquiridos
  # dentro de los dos meses: se difiere. No entra en el íntegro (0,00) y se
  # publica como rendimiento negativo diferido con su signo (-2.500,00).
  definition result.dividends_received equals $0.00
  definition result.share_premium_distribution equals $0.00
  definition result.acquisition_value_of_shares equals $0.00
  definition result.equity_value_last_closed_year equals $0.00
  definition result.holding_years equals 5
  definition result.group_participation_percentage equals 0.01
  definition result.interest_income equals $0.00
  definition result.transfer_value_of_financial_assets equals $8,000.00
  definition result.acquisition_value_of_financial_assets equals $10,000.00
  definition result.accessory_expenses equals $500.00
  definition result.homogeneous_assets_acquired_within_two_months equals true
  assertion result.movable_capital_income_gross = $0.00
  assertion result.adjusted_acquisition_value = $0.00
  assertion result.deferred_negative_income = -$2,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA11_Deferred_Loss_Does_Not_Offset_Dividends:
  output result scope Navarre_movable_capital_gross.NavarreMovableCapitalGross
scope Test_Oracle_Navarra_W2NA11_Deferred_Loss_Does_Not_Offset_Dividends:
  # Dividendos 5.000,00 y pérdida diferida -2.500,00: el íntegro es 5.000,00
  # (la pérdida no compensa dividendos del período) y el diferido -2.500,00.
  definition result.dividends_received equals $5,000.00
  definition result.share_premium_distribution equals $0.00
  definition result.acquisition_value_of_shares equals $0.00
  definition result.equity_value_last_closed_year equals $0.00
  definition result.holding_years equals 5
  definition result.group_participation_percentage equals 0.01
  definition result.interest_income equals $0.00
  definition result.transfer_value_of_financial_assets equals $8,000.00
  definition result.acquisition_value_of_financial_assets equals $10,000.00
  definition result.accessory_expenses equals $500.00
  definition result.homogeneous_assets_acquired_within_two_months equals true
  assertion result.movable_capital_income_gross = $5,000.00
  assertion result.adjusted_acquisition_value = $0.00
  assertion result.deferred_negative_income = -$2,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA11_Financial_Asset_Transfer_Zero_Result:
  output result scope Navarre_movable_capital_gross.NavarreMovableCapitalGross
scope Test_Oracle_Navarra_W2NA11_Financial_Asset_Transfer_Zero_Result:
  # 10.000,00 - 10.000,00 - 0,00 = 0,00: no es negativo y nada se difiere.
  definition result.dividends_received equals $0.00
  definition result.share_premium_distribution equals $0.00
  definition result.acquisition_value_of_shares equals $0.00
  definition result.equity_value_last_closed_year equals $0.00
  definition result.holding_years equals 5
  definition result.group_participation_percentage equals 0.01
  definition result.interest_income equals $0.00
  definition result.transfer_value_of_financial_assets equals $10,000.00
  definition result.acquisition_value_of_financial_assets equals $10,000.00
  definition result.accessory_expenses equals $0.00
  definition result.homogeneous_assets_acquired_within_two_months equals true
  assertion result.movable_capital_income_gross = $0.00
  assertion result.adjusted_acquisition_value = $0.00
  assertion result.deferred_negative_income = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA11_Negative_Interest_Sign:
  output result scope Navarre_movable_capital_gross.NavarreMovableCapitalGross
scope Test_Oracle_Navarra_W2NA11_Negative_Interest_Sign:
  # Evidencia de negative_money en un sumando del art. 29.1: 100,00 - 500,00
  # = -400,00; el rendimiento negativo conserva su signo y no se acota en 0.
  definition result.dividends_received equals $100.00
  definition result.share_premium_distribution equals $0.00
  definition result.acquisition_value_of_shares equals $0.00
  definition result.equity_value_last_closed_year equals $0.00
  definition result.holding_years equals 5
  definition result.group_participation_percentage equals 0.01
  definition result.interest_income equals -$500.00
  definition result.transfer_value_of_financial_assets equals $0.00
  definition result.acquisition_value_of_financial_assets equals $0.00
  definition result.accessory_expenses equals $0.00
  definition result.homogeneous_assets_acquired_within_two_months equals false
  assertion result.movable_capital_income_gross = -$400.00
  assertion result.adjusted_acquisition_value = $0.00
  assertion result.deferred_negative_income = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA11_Combined_Premium_Dividends_Interest:
  output result scope Navarre_movable_capital_gross.NavarreMovableCapitalGross
scope Test_Oracle_Navarra_W2NA11_Combined_Premium_Dividends_Interest:
  # Prima 3.000,00 con A=10.000,00 y E=8.000,00: reduce A a 7.000,00, sin exceso.
  # Dividendos 1.000,00 + intereses 500,00 = 1.500,00 de íntegro.
  definition result.dividends_received equals $1,000.00
  definition result.share_premium_distribution equals $3,000.00
  definition result.acquisition_value_of_shares equals $10,000.00
  definition result.equity_value_last_closed_year equals $8,000.00
  definition result.holding_years equals 5
  definition result.group_participation_percentage equals 0.01
  definition result.interest_income equals $500.00
  definition result.transfer_value_of_financial_assets equals $0.00
  definition result.acquisition_value_of_financial_assets equals $0.00
  definition result.accessory_expenses equals $0.00
  definition result.homogeneous_assets_acquired_within_two_months equals false
  assertion result.movable_capital_income_gross = $1,500.00
  assertion result.adjusted_acquisition_value = $7,000.00
  assertion result.deferred_negative_income = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA11_Holding_Four_Years_Dividends_Still_Gross:
  output result scope Navarre_movable_capital_gross.NavarreMovableCapitalGross
scope Test_Oracle_Navarra_W2NA11_Holding_Four_Years_Dividends_Still_Gross:
  # Art. 28.e) d'): cuatro años, por debajo de los cinco años del supuesto de
  # derechos especiales. Los dividendos del art. 28.a) tributan igualmente:
  # 1.000,00.
  definition result.dividends_received equals $1,000.00
  definition result.share_premium_distribution equals $0.00
  definition result.acquisition_value_of_shares equals $0.00
  definition result.equity_value_last_closed_year equals $0.00
  definition result.holding_years equals 4
  definition result.group_participation_percentage equals 0.01
  definition result.interest_income equals $0.00
  definition result.transfer_value_of_financial_assets equals $0.00
  definition result.acquisition_value_of_financial_assets equals $0.00
  definition result.accessory_expenses equals $0.00
  definition result.homogeneous_assets_acquired_within_two_months equals false
  assertion result.movable_capital_income_gross = $1,000.00
  assertion result.adjusted_acquisition_value = $0.00
  assertion result.deferred_negative_income = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA11_Participation_Below_One_Percent:
  output result scope Navarre_movable_capital_gross.NavarreMovableCapitalGross
scope Test_Oracle_Navarra_W2NA11_Participation_Below_One_Percent:
  # Art. 28.d): con D = 10.000,00 - 6.000,00 = 4.000,00, tributan 4.000,00
  # de la prima aunque la participación sea 0,99 % y la tenencia solo cuatro años;
  # esos requisitos pertenecen al supuesto del art. 28.e), no al de esta letra.
  definition result.dividends_received equals $0.00
  definition result.share_premium_distribution equals $5,000.00
  definition result.acquisition_value_of_shares equals $6,000.00
  definition result.equity_value_last_closed_year equals $10,000.00
  definition result.holding_years equals 4
  definition result.group_participation_percentage equals 0.0099
  definition result.interest_income equals $0.00
  definition result.transfer_value_of_financial_assets equals $0.00
  definition result.acquisition_value_of_financial_assets equals $0.00
  definition result.accessory_expenses equals $0.00
  definition result.homogeneous_assets_acquired_within_two_months equals false
  assertion result.movable_capital_income_gross = $4,000.00
  assertion result.adjusted_acquisition_value = $5,000.00
  assertion result.deferred_negative_income = $0.00
```
