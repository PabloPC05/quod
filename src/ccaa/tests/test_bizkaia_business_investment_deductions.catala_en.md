> Using Bizkaia_business_investment_deductions

# Tests de frontera — W2-BI-24. Participación de los trabajadores, inversión en pymes y Fondos Europeos (arts. 89, 90 y 90 bis)

Los umbrales en dinero del ticket son los cinco límites anuales que la norma escribe en euros:
1.200 y 1.800 del art. 89.1, 6.000 y 9.000 del art. 89.3 y 750 del art. 90 bis.2. Cada uno lleva
sus tres puntos de frontera —`u-0.01`, `u` y `u+0.01`— sobre la base que lo alcanza: como el tipo es
del 10, 15 o 25 por 100, la base se elige para que el producto caiga exactamente en el céntimo
anterior al tope, en el tope y en el céntimo siguiente, y el tercer caso fija que el exceso no se
deduce. Los porcentajes del ticket —10, 15, 25, 30, 35, 40 y 20 por 100— se prueban como tipo: un
caso por cada uno de los seis tipos que el contrato congelado puede devolver en su salida; el 20 por
100 del art. 90.7 es un tope sobre la base liquidable que el contrato no recibe y que aplica el
ticket de cierre, así que aquí solo se documenta.

Los importes esperados están calculados a mano desde el texto de la norma, sin ejecutar el módulo:

- art. 89: `min(tipo × cantidades satisfechas; límite anual)` con 10 ó 15 por 100 y el límite de
  1.200 / 1.800 euros, o el de 6.000 / 9.000 si las cantidades provienen de préstamos de Fondos de
  las Administraciones Públicas vascas;
- art. 90: `tipo × (valor de adquisición − participaciones que superan el 25 por 100 del capital)`,
  con 25 ó 30 por 100 y 35 ó 40 para las innovadoras o de economía plateada;
- art. 90 bis: `min(15 por 100 × cantidades satisfechas; 750 euros)`.

La clase de entrada del ticket, `negative_money`, se cubre con una base negativa en cada uno de los
tres *scopes*: es un dato fuera de dominio del llamador (ADR 003 §4.4) y la deducción se acota en
`$0` en lugar de devolver un importe negativo (ADR 003 §4.1). `$0` se prueba en `$0` y en `$0.01` en
los tres *scopes*.

## Art. 89.1 — tipo general del 10 por 100 y del 15 por 100 si es mujer

```catala
#[test]
declaration scope Test_W2BI24_89_1_Tipo_General:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_W2BI24_89_1_Tipo_General:
  definition result.cash_paid_for_shares equals $10,000.00
  definition result.taxpayer_is_woman equals false
  definition result.financed_by_basque_public_funds equals false
  # Art. 89.1: 10.000,00 × 10 % = 1.000,00, por debajo del límite de 1.200,00.
  assertion result.worker_participation_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2BI24_89_1_Tipo_Mujer:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_W2BI24_89_1_Tipo_Mujer:
  definition result.cash_paid_for_shares equals $10,000.00
  definition result.taxpayer_is_woman equals true
  definition result.financed_by_basque_public_funds equals false
  # Art. 89.1: 10.000,00 × 15 % = 1.500,00, por debajo del límite de 1.800,00 de las mujeres.
  assertion result.worker_participation_deduction = $1,500.00
```

## Art. 89.1 — frontera del límite de 1.200 euros (10 por 100)

```catala
#[test]
declaration scope Test_W2BI24_89_1_Limite_1200_Por_Debajo:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_W2BI24_89_1_Limite_1200_Por_Debajo:
  definition result.cash_paid_for_shares equals $11,999.90
  definition result.taxpayer_is_woman equals false
  definition result.financed_by_basque_public_funds equals false
  # Art. 89.1: 11.999,90 × 10 % = 1.199,99, un céntimo por debajo del límite.
  assertion result.worker_participation_deduction = $1,199.99
```

```catala
#[test]
declaration scope Test_W2BI24_89_1_Limite_1200_En_El_Limite:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_W2BI24_89_1_Limite_1200_En_El_Limite:
  definition result.cash_paid_for_shares equals $12,000.00
  definition result.taxpayer_is_woman equals false
  definition result.financed_by_basque_public_funds equals false
  # Art. 89.1: 12.000,00 × 10 % = 1.200,00, exactamente el límite anual máximo.
  assertion result.worker_participation_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_W2BI24_89_1_Limite_1200_Por_Encima:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_W2BI24_89_1_Limite_1200_Por_Encima:
  definition result.cash_paid_for_shares equals $12,000.10
  definition result.taxpayer_is_woman equals false
  definition result.financed_by_basque_public_funds equals false
  # Art. 89.1: 12.000,10 × 10 % = 1.200,01, que el límite anual máximo deja en 1.200,00.
  assertion result.worker_participation_deduction = $1,200.00
```

## Art. 89.1 — frontera del límite de 1.800 euros (15 por 100 si es mujer)

```catala
#[test]
declaration scope Test_W2BI24_89_1_Limite_1800_Por_Debajo:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_W2BI24_89_1_Limite_1800_Por_Debajo:
  definition result.cash_paid_for_shares equals $11,999.93
  definition result.taxpayer_is_woman equals true
  definition result.financed_by_basque_public_funds equals false
  # Art. 89.1: 11.999,93 × 15 % = 1.799,9895, que redondeado al céntimo es 1.799,99, un céntimo por
  # debajo del límite de las mujeres.
  assertion result.worker_participation_deduction = $1,799.99
```

```catala
#[test]
declaration scope Test_W2BI24_89_1_Limite_1800_En_El_Limite:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_W2BI24_89_1_Limite_1800_En_El_Limite:
  definition result.cash_paid_for_shares equals $12,000.00
  definition result.taxpayer_is_woman equals true
  definition result.financed_by_basque_public_funds equals false
  # Art. 89.1: 12.000,00 × 15 % = 1.800,00, exactamente el límite de las mujeres.
  assertion result.worker_participation_deduction = $1,800.00
```

```catala
#[test]
declaration scope Test_W2BI24_89_1_Limite_1800_Por_Encima:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_W2BI24_89_1_Limite_1800_Por_Encima:
  definition result.cash_paid_for_shares equals $12,000.07
  definition result.taxpayer_is_woman equals true
  definition result.financed_by_basque_public_funds equals false
  # Art. 89.1: 12.000,07 × 15 % = 1.800,0105, que redondeado al céntimo es 1.800,01 y el límite de
  # las mujeres deja en 1.800,00.
  assertion result.worker_participation_deduction = $1,800.00
```

## Art. 89.3 — frontera del límite de 6.000 euros (Fondos públicos, 10 por 100)

```catala
#[test]
declaration scope Test_W2BI24_89_3_Limite_6000_Por_Debajo:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_W2BI24_89_3_Limite_6000_Por_Debajo:
  definition result.cash_paid_for_shares equals $59,999.90
  definition result.taxpayer_is_woman equals false
  definition result.financed_by_basque_public_funds equals true
  # Art. 89.3: 59.999,90 × 10 % = 5.999,99, un céntimo por debajo del límite de 6.000,00.
  assertion result.worker_participation_deduction = $5,999.99
```

```catala
#[test]
declaration scope Test_W2BI24_89_3_Limite_6000_En_El_Limite:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_W2BI24_89_3_Limite_6000_En_El_Limite:
  definition result.cash_paid_for_shares equals $60,000.00
  definition result.taxpayer_is_woman equals false
  definition result.financed_by_basque_public_funds equals true
  # Art. 89.3: 60.000,00 × 10 % = 6.000,00, exactamente el límite anual máximo.
  assertion result.worker_participation_deduction = $6,000.00
```

```catala
#[test]
declaration scope Test_W2BI24_89_3_Limite_6000_Por_Encima:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_W2BI24_89_3_Limite_6000_Por_Encima:
  definition result.cash_paid_for_shares equals $60,000.10
  definition result.taxpayer_is_woman equals false
  definition result.financed_by_basque_public_funds equals true
  # Art. 89.3: 60.000,10 × 10 % = 6.000,01, que el límite anual máximo deja en 6.000,00.
  assertion result.worker_participation_deduction = $6,000.00
```

## Art. 89.3 — frontera del límite de 9.000 euros (Fondos públicos, 15 por 100 si es mujer)

```catala
#[test]
declaration scope Test_W2BI24_89_3_Limite_9000_Por_Debajo:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_W2BI24_89_3_Limite_9000_Por_Debajo:
  definition result.cash_paid_for_shares equals $59,999.93
  definition result.taxpayer_is_woman equals true
  definition result.financed_by_basque_public_funds equals true
  # Art. 89.3: 59.999,93 × 15 % = 8.999,9895, que redondeado al céntimo es 8.999,99, un céntimo por
  # debajo del límite de las mujeres.
  assertion result.worker_participation_deduction = $8,999.99
```

```catala
#[test]
declaration scope Test_W2BI24_89_3_Limite_9000_En_El_Limite:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_W2BI24_89_3_Limite_9000_En_El_Limite:
  definition result.cash_paid_for_shares equals $60,000.00
  definition result.taxpayer_is_woman equals true
  definition result.financed_by_basque_public_funds equals true
  # Art. 89.3: 60.000,00 × 15 % = 9.000,00, exactamente el límite de las mujeres.
  assertion result.worker_participation_deduction = $9,000.00
```

```catala
#[test]
declaration scope Test_W2BI24_89_3_Limite_9000_Por_Encima:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_W2BI24_89_3_Limite_9000_Por_Encima:
  definition result.cash_paid_for_shares equals $60,000.07
  definition result.taxpayer_is_woman equals true
  definition result.financed_by_basque_public_funds equals true
  # Art. 89.3: 60.000,07 × 15 % = 9.000,0105, que redondeado al céntimo es 9.000,01 y el límite de
  # las mujeres deja en 9.000,00.
  assertion result.worker_participation_deduction = $9,000.00
```

## Art. 89 — base cero, base de un céntimo y base negativa

```catala
#[test]
declaration scope Test_W2BI24_89_Base_Cero:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_W2BI24_89_Base_Cero:
  definition result.cash_paid_for_shares equals $0
  definition result.taxpayer_is_woman equals false
  definition result.financed_by_basque_public_funds equals false
  # Sin cantidades satisfechas no hay deducción.
  assertion result.worker_participation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI24_89_Base_Un_Centimo:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_W2BI24_89_Base_Un_Centimo:
  definition result.cash_paid_for_shares equals $0.01
  definition result.taxpayer_is_woman equals true
  definition result.financed_by_basque_public_funds equals false
  # Art. 89.1: 0,01 × 15 % = 0,0015, que redondeado al céntimo es 0,00.
  assertion result.worker_participation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI24_89_Base_Negativa:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_W2BI24_89_Base_Negativa:
  # Dato fuera de dominio del llamador (ADR 003 §4.4): la deducción se acota en $0 y no devuelve un
  # importe negativo.
  definition result.cash_paid_for_shares equals -$12,000.00
  definition result.taxpayer_is_woman equals false
  definition result.financed_by_basque_public_funds equals false
  assertion result.worker_participation_deduction = $0.00
```

## Art. 90 — los cuatro tipos del apartado 1 y del apartado 2

```catala
#[test]
declaration scope Test_W2BI24_90_Tipo_25_Por_Ciento:
  output result scope Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestmentDeduction
scope Test_W2BI24_90_Tipo_25_Por_Ciento:
  definition result.acquisition_value_of_shares equals $10,000.00
  definition result.shares_over_25_percent_of_capital equals $0
  definition result.taxpayer_is_woman equals false
  definition result.innovative_or_silver_economy_company equals false
  # Art. 90.1: 10.000,00 × 25 % = 2.500,00.
  assertion result.new_company_investment_deduction = $2,500.00
```

```catala
#[test]
declaration scope Test_W2BI24_90_Tipo_30_Por_Ciento:
  output result scope Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestmentDeduction
scope Test_W2BI24_90_Tipo_30_Por_Ciento:
  definition result.acquisition_value_of_shares equals $10,000.00
  definition result.shares_over_25_percent_of_capital equals $0
  definition result.taxpayer_is_woman equals true
  definition result.innovative_or_silver_economy_company equals false
  # Art. 90.1: 10.000,00 × 30 % = 3.000,00 para las mujeres.
  assertion result.new_company_investment_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_W2BI24_90_Tipo_35_Por_Ciento:
  output result scope Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestmentDeduction
scope Test_W2BI24_90_Tipo_35_Por_Ciento:
  definition result.acquisition_value_of_shares equals $10,000.00
  definition result.shares_over_25_percent_of_capital equals $0
  definition result.taxpayer_is_woman equals false
  definition result.innovative_or_silver_economy_company equals true
  # Art. 90.2: 10.000,00 × 35 % = 3.500,00 en empresas innovadoras o de economía plateada.
  assertion result.new_company_investment_deduction = $3,500.00
```

```catala
#[test]
declaration scope Test_W2BI24_90_Tipo_40_Por_Ciento:
  output result scope Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestmentDeduction
scope Test_W2BI24_90_Tipo_40_Por_Ciento:
  definition result.acquisition_value_of_shares equals $10,000.00
  definition result.shares_over_25_percent_of_capital equals $0
  definition result.taxpayer_is_woman equals true
  definition result.innovative_or_silver_economy_company equals true
  # Art. 90.2: 10.000,00 × 40 % = 4.000,00 para las mujeres en esas empresas.
  assertion result.new_company_investment_deduction = $4,000.00
```

## Art. 90.3 — la base excluye la participación superior al 25 por 100 del capital

```catala
#[test]
declaration scope Test_W2BI24_90_Exclusion_Participacion_Sobre_25:
  output result scope Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestmentDeduction
scope Test_W2BI24_90_Exclusion_Participacion_Sobre_25:
  definition result.acquisition_value_of_shares equals $10,000.00
  definition result.shares_over_25_percent_of_capital equals $3,000.00
  definition result.taxpayer_is_woman equals false
  definition result.innovative_or_silver_economy_company equals false
  # Art. 90.3: la base es 10.000,00 − 3.000,00 = 7.000,00 y el 25 por 100 del art. 90.1 da 1.750,00.
  assertion result.new_company_investment_deduction = $1,750.00
```

```catala
#[test]
declaration scope Test_W2BI24_90_Exclusion_Supera_La_Inversion:
  output result scope Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestmentDeduction
scope Test_W2BI24_90_Exclusion_Supera_La_Inversion:
  definition result.acquisition_value_of_shares equals $5,000.00
  definition result.shares_over_25_percent_of_capital equals $6,000.00
  definition result.taxpayer_is_woman equals true
  definition result.innovative_or_silver_economy_company equals true
  # Base fuera de dominio (ADR 003 §4.4): se acota en $0 y la deducción es $0.
  assertion result.new_company_investment_deduction = $0.00
```

## Art. 90 — base cero, base de un céntimo y base negativa

```catala
#[test]
declaration scope Test_W2BI24_90_Base_Cero:
  output result scope Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestmentDeduction
scope Test_W2BI24_90_Base_Cero:
  definition result.acquisition_value_of_shares equals $0
  definition result.shares_over_25_percent_of_capital equals $0
  definition result.taxpayer_is_woman equals false
  definition result.innovative_or_silver_economy_company equals false
  assertion result.new_company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI24_90_Base_Un_Centimo:
  output result scope Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestmentDeduction
scope Test_W2BI24_90_Base_Un_Centimo:
  definition result.acquisition_value_of_shares equals $0.01
  definition result.shares_over_25_percent_of_capital equals $0
  definition result.taxpayer_is_woman equals false
  definition result.innovative_or_silver_economy_company equals false
  # Art. 90.1: 0,01 × 25 % = 0,0025, que redondeado al céntimo es 0,00.
  assertion result.new_company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI24_90_Base_Negativa:
  output result scope Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestmentDeduction
scope Test_W2BI24_90_Base_Negativa:
  definition result.acquisition_value_of_shares equals -$1,000.00
  definition result.shares_over_25_percent_of_capital equals $0
  definition result.taxpayer_is_woman equals true
  definition result.innovative_or_silver_economy_company equals false
  # Dato fuera de dominio del llamador (ADR 003 §4.4): la base se acota en $0.
  assertion result.new_company_investment_deduction = $0.00
```

## Art. 90 bis — 15 por 100 y frontera del límite de 750 euros

```catala
#[test]
declaration scope Test_W2BI24_90bis_Tipo_15_Por_Ciento:
  output result scope Bizkaia_business_investment_deductions.BizkaiaEuropeanFundsDeduction
scope Test_W2BI24_90bis_Tipo_15_Por_Ciento:
  definition result.amounts_paid_for_fund_units equals $1,000.00
  # Art. 90 bis.1: 1.000,00 × 15 % = 150,00, por debajo del límite del apartado 2.
  assertion result.european_funds_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2BI24_90bis_Limite_750_Por_Debajo:
  output result scope Bizkaia_business_investment_deductions.BizkaiaEuropeanFundsDeduction
scope Test_W2BI24_90bis_Limite_750_Por_Debajo:
  definition result.amounts_paid_for_fund_units equals $4,999.93
  # Art. 90 bis.1 y .2: 4.999,93 × 15 % = 749,9895, que redondeado al céntimo es 749,99, un céntimo
  # por debajo del límite de 750,00.
  assertion result.european_funds_deduction = $749.99
```

```catala
#[test]
declaration scope Test_W2BI24_90bis_Limite_750_En_El_Limite:
  output result scope Bizkaia_business_investment_deductions.BizkaiaEuropeanFundsDeduction
scope Test_W2BI24_90bis_Limite_750_En_El_Limite:
  definition result.amounts_paid_for_fund_units equals $5,000.00
  # Art. 90 bis.2: 5.000,00 × 15 % = 750,00, exactamente la cantidad que no se puede superar.
  assertion result.european_funds_deduction = $750.00
```

```catala
#[test]
declaration scope Test_W2BI24_90bis_Limite_750_Por_Encima:
  output result scope Bizkaia_business_investment_deductions.BizkaiaEuropeanFundsDeduction
scope Test_W2BI24_90bis_Limite_750_Por_Encima:
  definition result.amounts_paid_for_fund_units equals $5,000.07
  # Art. 90 bis.2: 5.000,07 × 15 % = 750,0105, que redondeado al céntimo es 750,01 y el apartado 2
  # deja en 750,00.
  assertion result.european_funds_deduction = $750.00
```

## Art. 90 bis — base cero, base de un céntimo y base negativa

```catala
#[test]
declaration scope Test_W2BI24_90bis_Base_Cero:
  output result scope Bizkaia_business_investment_deductions.BizkaiaEuropeanFundsDeduction
scope Test_W2BI24_90bis_Base_Cero:
  definition result.amounts_paid_for_fund_units equals $0
  assertion result.european_funds_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI24_90bis_Base_Un_Centimo:
  output result scope Bizkaia_business_investment_deductions.BizkaiaEuropeanFundsDeduction
scope Test_W2BI24_90bis_Base_Un_Centimo:
  definition result.amounts_paid_for_fund_units equals $0.01
  # Art. 90 bis.1: 0,01 × 15 % = 0,0015, que redondeado al céntimo es 0,00.
  assertion result.european_funds_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI24_90bis_Base_Negativa:
  output result scope Bizkaia_business_investment_deductions.BizkaiaEuropeanFundsDeduction
scope Test_W2BI24_90bis_Base_Negativa:
  # Dato fuera de dominio del llamador (ADR 003 §4.4): la deducción se acota en $0.
  definition result.amounts_paid_for_fund_units equals -$1,000.00
  assertion result.european_funds_deduction = $0.00
```
