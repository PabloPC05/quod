> Using Lis_related_party_transactions

# Tests (Coder) — W4-IS-04. Operaciones vinculadas: límite de gastos financieros, valoración y ajuste del art. 18.11 (arts. 16, 17 y 18 LIS)

Los umbrales en dinero del ticket son `$0`, `$1,000,000.00` (el suelo del art. 16.1), `$250,000.00`
(la exención de documentación del art. 18.3.d) y `$45,000,000.00` (el contenido simplificado del
art. 18.3, párrafo segundo); los umbrales en porcentaje son el 30 por ciento del art. 16.1, el 70 por
ciento del art. 16.5, el 75 por ciento del art. 18.6.a) y b), el `1,5` del art. 18.6.c) 2.º y el `5`
veces el IPREM del mismo número. Cada umbral `u` se prueba en `u - 0.01`, `u` y `u + 0.01`, y `$0` en
`$0` y `$0.01`. Los importes esperados están calculados a mano desde los artículos y el redondeo de
`money` de `src/core/fiscal_types.catala_en.md` §4 (a céntimos, mitad hacia arriba en valor
absoluto), sin ejecutar el módulo.

Las fronteras en dinero se alcanzan por la entrada que el artículo compara en cada caso:

| Umbral | Artículo | Cómo se alcanza | Casos |
| :--- | :--- | :--- | :--- |
| `$0` | 16.1 y 18.11 | el gasto neto nulo y la diferencia nula | 17, 18, 47 |
| `$1,000,000.00` | 16.1, párrafo cuarto | gastos netos con el beneficio operativo bajo (30 por ciento = `$300,000.00`) | 4, 5, 6 |
| `$250,000.00` | 18.3.d) | contraprestación del conjunto de operaciones | 30, 31, 32 |
| `$45,000,000.00` | 18.3, párrafo segundo | importe neto de la cifra de negocios | 28, 29, 30 |
| 30 % | 16.1 | el 30 por ciento del beneficio operativo frente al millón de euros | 1, 2, 3, 7, 8, 9 |
| 70 % | 16.5 | el hecho que excluye el límite adicional | 19, 20 |
| 75 % | 18.6.a) y b) | el porcentaje de ingresos profesionales y el de retribuciones | 38, 39, 40, 41, 43 |
| 1,5 veces | 18.6.c) 2.º | la retribución de cada socio frente al salario medio | 38, 39, 40 |
| 5 veces | 18.6.c) 2.º | la retribución de cada socio frente al IPREM | 42, 43, 44 |

La clase de entrada obligatoria del ticket, `negative_money`, se cubre con un beneficio operativo de
`-$5,000,000.00` (caso 19) y con un gasto neto de `-$1,000,000.00` (caso 20): ninguno de los dos es
un dato del dominio de los arts. 16 y 17, y el módulo no los enmascara.

## 1. Art. 16.1 — el 30 por ciento del beneficio operativo frente al millón

Con un beneficio operativo de `$10,000,000.00`, el 30 por ciento es `$3,000,000.00` y supera al
millón, así que el límite aplicable es el 30 por ciento y la frontera se prueba en el gasto neto.

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art16_Gastos_30_Menos_Centimo:
  output result scope Lis_related_party_transactions.LisNetFinancialExpensesDeduction

scope Test_W4IS04_Coder_Art16_Gastos_30_Menos_Centimo:
  # Art. 16.1: «serán deducibles con el límite del 30 por ciento del beneficio operativo del
  # ejercicio». Con `$10,000,000.00` de beneficio operativo el límite es `$3,000,000.00`.
  definition result.net_financial_expenses equals $2,999,999.99
  definition result.operating_profit equals $10,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_credit_institution_or_insurer equals false
  definition result.period_is_entity_extinction equals false
  definition result.acquisition_debt_at_most_70_percent_of_price equals false
  assertion result.deductible_net_financial_expenses = $2,999,999.99
  assertion result.non_deductible_net_financial_expenses = $0.00
  # Art. 16.2: la diferencia entre el límite y los gastos netos es el remanente que se adiciona a
  # los cinco años siguientes.
  assertion result.unused_limit_to_carry_forward = $0.01
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art16_Gastos_30:
  output result scope Lis_related_party_transactions.LisNetFinancialExpensesDeduction

scope Test_W4IS04_Coder_Art16_Gastos_30:
  # Art. 16.1: gasto neto exactamente igual al 30 por ciento del beneficio operativo.
  definition result.net_financial_expenses equals $3,000,000.00
  definition result.operating_profit equals $10,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_credit_institution_or_insurer equals false
  definition result.period_is_entity_extinction equals false
  definition result.acquisition_debt_at_most_70_percent_of_price equals false
  assertion result.deductible_net_financial_expenses = $3,000,000.00
  assertion result.non_deductible_net_financial_expenses = $0.00
  assertion result.unused_limit_to_carry_forward = $0.00
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art16_Gastos_30_Mas_Centimo:
  output result scope Lis_related_party_transactions.LisNetFinancialExpensesDeduction

scope Test_W4IS04_Coder_Art16_Gastos_30_Mas_Centimo:
  # Art. 16.1: un céntimo por encima del 30 por ciento del beneficio operativo queda fuera del
  # límite, y el art. 16.1, párrafo quinto, lo difiere a los períodos siguientes.
  definition result.net_financial_expenses equals $3,000,000.01
  definition result.operating_profit equals $10,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_credit_institution_or_insurer equals false
  definition result.period_is_entity_extinction equals false
  definition result.acquisition_debt_at_most_70_percent_of_price equals false
  assertion result.deductible_net_financial_expenses = $3,000,000.00
  assertion result.non_deductible_net_financial_expenses = $0.01
  assertion result.unused_limit_to_carry_forward = $0.00
```

## 2. Art. 16.1, párrafo cuarto — el suelo del millón de euros

Con un beneficio operativo de `$1,000,000.00` el 30 por ciento es `$300,000.00`, por debajo del
millón: «En todo caso, serán deducibles gastos financieros netos del período impositivo por importe
de 1 millón de euros», y la frontera se prueba en el gasto neto.

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art16_Millon_Menos_Centimo:
  output result scope Lis_related_party_transactions.LisNetFinancialExpensesDeduction

scope Test_W4IS04_Coder_Art16_Millon_Menos_Centimo:
  # Art. 16.1, párrafo cuarto: el suelo del millón no llega a agotarse.
  definition result.net_financial_expenses equals $999,999.99
  definition result.operating_profit equals $1,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_credit_institution_or_insurer equals false
  definition result.period_is_entity_extinction equals false
  definition result.acquisition_debt_at_most_70_percent_of_price equals false
  assertion result.deductible_net_financial_expenses = $999,999.99
  assertion result.non_deductible_net_financial_expenses = $0.00
  assertion result.unused_limit_to_carry_forward = $0.01
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art16_Millon:
  output result scope Lis_related_party_transactions.LisNetFinancialExpensesDeduction

scope Test_W4IS04_Coder_Art16_Millon:
  # Art. 16.1, párrafo cuarto: el gasto neto es exactamente el millón de euros.
  definition result.net_financial_expenses equals $1,000,000.00
  definition result.operating_profit equals $1,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_credit_institution_or_insurer equals false
  definition result.period_is_entity_extinction equals false
  definition result.acquisition_debt_at_most_70_percent_of_price equals false
  assertion result.deductible_net_financial_expenses = $1,000,000.00
  assertion result.non_deductible_net_financial_expenses = $0.00
  assertion result.unused_limit_to_carry_forward = $0.00
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art16_Millon_Mas_Centimo:
  output result scope Lis_related_party_transactions.LisNetFinancialExpensesDeduction

scope Test_W4IS04_Coder_Art16_Millon_Mas_Centimo:
  # Art. 16.1, párrafo cuarto: un céntimo por encima del millón no es deducible en el período.
  definition result.net_financial_expenses equals $1,000,000.01
  definition result.operating_profit equals $1,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_credit_institution_or_insurer equals false
  definition result.period_is_entity_extinction equals false
  definition result.acquisition_debt_at_most_70_percent_of_price equals false
  assertion result.deductible_net_financial_expenses = $1,000,000.00
  assertion result.non_deductible_net_financial_expenses = $0.01
  assertion result.unused_limit_to_carry_forward = $0.00
```

## 3. Art. 16.1 — dónde el 30 por ciento cruza el millón

El 30 por ciento del beneficio operativo cruza el suelo del millón cuando el beneficio operativo
cruza `$3,333,333.33`. Con un gasto neto de `$1,000,000.01`, el céntimo que separa «cabe en el
límite» de «no cabe» es el que revela qué límite se aplica.

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art16_Treinta_Bajo_El_Millon:
  output result scope Lis_related_party_transactions.LisNetFinancialExpensesDeduction

scope Test_W4IS04_Coder_Art16_Treinta_Bajo_El_Millon:
  # 30 por ciento de `$3,333,333.30` = `$999,999.99`, por debajo del millón: el límite aplicable es
  # el suelo del párrafo cuarto y el céntimo que excede el gasto no cabe.
  definition result.net_financial_expenses equals $1,000,000.01
  definition result.operating_profit equals $3,333,333.30
  definition result.tax_period_days equals 365
  definition result.entity_is_credit_institution_or_insurer equals false
  definition result.period_is_entity_extinction equals false
  definition result.acquisition_debt_at_most_70_percent_of_price equals false
  assertion result.deductible_net_financial_expenses = $1,000,000.00
  assertion result.non_deductible_net_financial_expenses = $0.01
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art16_Treinta_Igual_Al_Millon:
  output result scope Lis_related_party_transactions.LisNetFinancialExpensesDeduction

scope Test_W4IS04_Coder_Art16_Treinta_Igual_Al_Millon:
  # 30 por ciento de `$3,333,333.33` = `$999,999.999`, que redondeado al céntimo es
  # `$1,000,000.00`: los dos límites coinciden y el céntimo que excede el gasto no cabe.
  definition result.net_financial_expenses equals $1,000,000.01
  definition result.operating_profit equals $3,333,333.33
  definition result.tax_period_days equals 365
  definition result.entity_is_credit_institution_or_insurer equals false
  definition result.period_is_entity_extinction equals false
  definition result.acquisition_debt_at_most_70_percent_of_price equals false
  assertion result.deductible_net_financial_expenses = $1,000,000.00
  assertion result.non_deductible_net_financial_expenses = $0.01
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art16_Treinta_Sobre_El_Millon:
  output result scope Lis_related_party_transactions.LisNetFinancialExpensesDeduction

scope Test_W4IS04_Coder_Art16_Treinta_Sobre_El_Millon:
  # 30 por ciento de `$3,333,333.36` = `$1,000,000.008`, que redondeado al céntimo es
  # `$1,000,000.01`: ahora el 30 por ciento supera al millón y el céntimo sí cabe.
  definition result.net_financial_expenses equals $1,000,000.01
  definition result.operating_profit equals $3,333,333.36
  definition result.tax_period_days equals 365
  definition result.entity_is_credit_institution_or_insurer equals false
  definition result.period_is_entity_extinction equals false
  definition result.acquisition_debt_at_most_70_percent_of_price equals false
  assertion result.deductible_net_financial_expenses = $1,000,000.01
  assertion result.non_deductible_net_financial_expenses = $0.00
```

## 4. Art. 16.4 — el período impositivo inferior al año

«El importe previsto en el párrafo cuarto del apartado 1 de este artículo será el resultado de
multiplicar 1 millón de euros por la proporción existente entre la duración del período impositivo
respecto del año». Se prueba en 1, 100, 364, 365 y 366 días, que es la frontera de la duración del
año, con un beneficio operativo nulo para que el único límite sea el millón.

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art16_Periodo_Un_Dia:
  output result scope Lis_related_party_transactions.LisNetFinancialExpensesDeduction

scope Test_W4IS04_Coder_Art16_Periodo_Un_Dia:
  # Art. 16.4 con un período de un día: `1,000,000 × 1 / 365 = 2,739.7260…`, que redondeado al
  # céntimo es `$2,739.73`.
  definition result.net_financial_expenses equals $5,000.00
  definition result.operating_profit equals $0.00
  definition result.tax_period_days equals 1
  definition result.entity_is_credit_institution_or_insurer equals false
  definition result.period_is_entity_extinction equals false
  definition result.acquisition_debt_at_most_70_percent_of_price equals false
  assertion result.deductible_net_financial_expenses = $2,739.73
  assertion result.non_deductible_net_financial_expenses = $2,260.27
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art16_Periodo_Cien_Dias:
  output result scope Lis_related_party_transactions.LisNetFinancialExpensesDeduction

scope Test_W4IS04_Coder_Art16_Periodo_Cien_Dias:
  # Art. 16.4 con un período de cien días: `1,000,000 × 100 / 365 = 273,972.6027…`, que redondeado
  # al céntimo es `$273,972.60`.
  definition result.net_financial_expenses equals $300,000.00
  definition result.operating_profit equals $0.00
  definition result.tax_period_days equals 100
  definition result.entity_is_credit_institution_or_insurer equals false
  definition result.period_is_entity_extinction equals false
  definition result.acquisition_debt_at_most_70_percent_of_price equals false
  assertion result.deductible_net_financial_expenses = $273,972.60
  assertion result.non_deductible_net_financial_expenses = $26,027.40
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art16_Periodo_364_Dias:
  output result scope Lis_related_party_transactions.LisNetFinancialExpensesDeduction

scope Test_W4IS04_Coder_Art16_Periodo_364_Dias:
  # Art. 16.4 a un día del año: `1,000,000 × 364 / 365 = 997,260.2739…`, que redondeado al céntimo
  # es `$997,260.27`.
  definition result.net_financial_expenses equals $1,000,000.00
  definition result.operating_profit equals $0.00
  definition result.tax_period_days equals 364
  definition result.entity_is_credit_institution_or_insurer equals false
  definition result.period_is_entity_extinction equals false
  definition result.acquisition_debt_at_most_70_percent_of_price equals false
  assertion result.deductible_net_financial_expenses = $997,260.27
  assertion result.non_deductible_net_financial_expenses = $2,739.73
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art16_Periodo_365_Dias:
  output result scope Lis_related_party_transactions.LisNetFinancialExpensesDeduction

scope Test_W4IS04_Coder_Art16_Periodo_365_Dias:
  # Art. 16.4: el período de 365 días no es «inferior al año», así que el millón no se prorratea.
  definition result.net_financial_expenses equals $1,000,000.00
  definition result.operating_profit equals $0.00
  definition result.tax_period_days equals 365
  definition result.entity_is_credit_institution_or_insurer equals false
  definition result.period_is_entity_extinction equals false
  definition result.acquisition_debt_at_most_70_percent_of_price equals false
  assertion result.deductible_net_financial_expenses = $1,000,000.00
  assertion result.non_deductible_net_financial_expenses = $0.00
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art16_Periodo_366_Dias:
  output result scope Lis_related_party_transactions.LisNetFinancialExpensesDeduction

scope Test_W4IS04_Coder_Art16_Periodo_366_Dias:
  # Art. 16.4: un período de 366 días tampoco es inferior al año y el millón no se prorratea.
  definition result.net_financial_expenses equals $1,000,000.00
  definition result.operating_profit equals $0.00
  definition result.tax_period_days equals 366
  definition result.entity_is_credit_institution_or_insurer equals false
  definition result.period_is_entity_extinction equals false
  definition result.acquisition_debt_at_most_70_percent_of_price equals false
  assertion result.deductible_net_financial_expenses = $1,000,000.00
  assertion result.non_deductible_net_financial_expenses = $0.00
```

## 5. Art. 16.6 — las dos excepciones a la limitación

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art16_Excepcion_Entidad_Credito:
  output result scope Lis_related_party_transactions.LisNetFinancialExpensesDeduction

scope Test_W4IS04_Coder_Art16_Excepcion_Entidad_Credito:
  # Art. 16.6.a): la limitación no se aplica a las entidades de crédito y aseguradoras, así que el
  # gasto neto es deducible en su totalidad y no queda remanente de límite que adicionar.
  definition result.net_financial_expenses equals $5,000,000.00
  definition result.operating_profit equals $1,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_credit_institution_or_insurer equals true
  definition result.period_is_entity_extinction equals false
  definition result.acquisition_debt_at_most_70_percent_of_price equals false
  assertion result.deductible_net_financial_expenses = $5,000,000.00
  assertion result.non_deductible_net_financial_expenses = $0.00
  assertion result.unused_limit_to_carry_forward = $0.00
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art16_Excepcion_Extincion:
  output result scope Lis_related_party_transactions.LisNetFinancialExpensesDeduction

scope Test_W4IS04_Coder_Art16_Excepcion_Extincion:
  # Art. 16.6.b): tampoco en el período impositivo en que se extingue la entidad, salvo que sea una
  # operación de reestructuración, que el llamador no marca como extinción.
  definition result.net_financial_expenses equals $5,000,000.00
  definition result.operating_profit equals $1,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_credit_institution_or_insurer equals false
  definition result.period_is_entity_extinction equals true
  definition result.acquisition_debt_at_most_70_percent_of_price equals false
  assertion result.deductible_net_financial_expenses = $5,000,000.00
  assertion result.non_deductible_net_financial_expenses = $0.00
  assertion result.unused_limit_to_carry_forward = $0.00
```

Las dos excepciones del art. 16.6 publican el gasto neto entero y llevan su propio suelo `$0`. Con
un gasto neto positivo el suelo no liga, así que ninguna de las dos lo ejecuta. Los dos casos
siguientes usan un gasto neto de `-$1,000,000.00`: el importe deducible de la excepción solo puede ser
`$0.00` por el suelo —sin él sería `-$1,000,000.00`—, y el resto de salidas se quedan en `$0.00`.

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art16_Excepcion_Entidad_Credito_Gasto_Negativo:
  output result scope Lis_related_party_transactions.LisNetFinancialExpensesDeduction

scope Test_W4IS04_Coder_Art16_Excepcion_Entidad_Credito_Gasto_Negativo:
  # Art. 16.6.a) con el suelo `$0` de la consecuencia (ADR 003 §4.1): la excepción publica el gasto
  # neto entero, y un gasto neto negativo no puede generar una deducción negativa.
  definition result.net_financial_expenses equals -$1,000,000.00
  definition result.operating_profit equals $1,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_credit_institution_or_insurer equals true
  definition result.period_is_entity_extinction equals false
  definition result.acquisition_debt_at_most_70_percent_of_price equals false
  assertion result.deductible_net_financial_expenses = $0.00
  assertion result.non_deductible_net_financial_expenses = $0.00
  assertion result.unused_limit_to_carry_forward = $0.00
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art16_Excepcion_Extincion_Gasto_Negativo:
  output result scope Lis_related_party_transactions.LisNetFinancialExpensesDeduction

scope Test_W4IS04_Coder_Art16_Excepcion_Extincion_Gasto_Negativo:
  # Art. 16.6.b) con el mismo suelo `$0`: el apartado no limita el gasto neto, y el suelo impide que
  # un gasto neto negativo del llamador se convierta en una deducción negativa.
  definition result.net_financial_expenses equals -$1,000,000.00
  definition result.operating_profit equals $1,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_credit_institution_or_insurer equals false
  definition result.period_is_entity_extinction equals true
  definition result.acquisition_debt_at_most_70_percent_of_price equals false
  assertion result.deductible_net_financial_expenses = $0.00
  assertion result.non_deductible_net_financial_expenses = $0.00
  assertion result.unused_limit_to_carry_forward = $0.00
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art16_Sin_Excepcion:
  output result scope Lis_related_party_transactions.LisNetFinancialExpensesDeduction

scope Test_W4IS04_Coder_Art16_Sin_Excepcion:
  # Contraprueba de las dos excepciones: con los mismos datos y sin ninguna de ellas la limitación
  # del art. 16.1 se aplica y el exceso sobre el millón no es deducible.
  definition result.net_financial_expenses equals $5,000,000.00
  definition result.operating_profit equals $1,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_credit_institution_or_insurer equals false
  definition result.period_is_entity_extinction equals false
  definition result.acquisition_debt_at_most_70_percent_of_price equals false
  assertion result.deductible_net_financial_expenses = $1,000,000.00
  assertion result.non_deductible_net_financial_expenses = $4,000,000.00
  assertion result.unused_limit_to_carry_forward = $0.00
```

## 6. Art. 16.1 — los importes nulos y negativos

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art16_Gasto_Cero:
  output result scope Lis_related_party_transactions.LisNetFinancialExpensesDeduction

scope Test_W4IS04_Coder_Art16_Gasto_Cero:
  # Art. 16.1 y 16.2 en `$0`: no hay gasto que deducir y el límite entero queda como remanente.
  definition result.net_financial_expenses equals $0.00
  definition result.operating_profit equals $1,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_credit_institution_or_insurer equals false
  definition result.period_is_entity_extinction equals false
  definition result.acquisition_debt_at_most_70_percent_of_price equals false
  assertion result.deductible_net_financial_expenses = $0.00
  assertion result.non_deductible_net_financial_expenses = $0.00
  assertion result.unused_limit_to_carry_forward = $1,000,000.00
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art16_Gasto_Un_Centimo:
  output result scope Lis_related_party_transactions.LisNetFinancialExpensesDeduction

scope Test_W4IS04_Coder_Art16_Gasto_Un_Centimo:
  # Art. 16.1 y 16.2 en `$0.01`: el céntimo cabe entero en el suelo del millón y deja
  # `$999,999.99` de remanente.
  definition result.net_financial_expenses equals $0.01
  definition result.operating_profit equals $1,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_credit_institution_or_insurer equals false
  definition result.period_is_entity_extinction equals false
  definition result.acquisition_debt_at_most_70_percent_of_price equals false
  assertion result.deductible_net_financial_expenses = $0.01
  assertion result.non_deductible_net_financial_expenses = $0.00
  assertion result.unused_limit_to_carry_forward = $999,999.99
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art16_Beneficio_Operativo_Negativo:
  output result scope Lis_related_party_transactions.LisNetFinancialExpensesDeduction

scope Test_W4IS04_Coder_Art16_Beneficio_Operativo_Negativo:
  # Clase `negative_money`: un beneficio operativo de `-$5,000,000.00` no genera un límite negativo
  # (el 30 por ciento se acota en `$0`), pero la entidad conserva el suelo del millón del párrafo
  # cuarto, que no depende del beneficio operativo.
  definition result.net_financial_expenses equals $2,000,000.00
  definition result.operating_profit equals -$5,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_credit_institution_or_insurer equals false
  definition result.period_is_entity_extinction equals false
  definition result.acquisition_debt_at_most_70_percent_of_price equals false
  assertion result.deductible_net_financial_expenses = $1,000,000.00
  assertion result.non_deductible_net_financial_expenses = $1,000,000.00
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art16_Gasto_Neto_Negativo:
  output result scope Lis_related_party_transactions.LisNetFinancialExpensesDeduction

scope Test_W4IS04_Coder_Art16_Gasto_Neto_Negativo:
  # Clase `negative_money`: un gasto financiero neto negativo —más ingresos por cesión de capitales
  # propios que gastos— está fuera del dominio del art. 16.1, y el módulo no lo convierte en un
  # gasto deducible negativo: la deducción se acota en `$0`.
  definition result.net_financial_expenses equals -$1,000,000.00
  definition result.operating_profit equals $10,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_credit_institution_or_insurer equals false
  definition result.period_is_entity_extinction equals false
  definition result.acquisition_debt_at_most_70_percent_of_price equals false
  assertion result.deductible_net_financial_expenses = $0.00
  assertion result.non_deductible_net_financial_expenses = $0.00
```

## 7. Art. 16.5 — el hecho del 70 por ciento no altera el importe

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art16_Deuda_Sesenta_Y_Siete:
  output result scope Lis_related_party_transactions.LisNetFinancialExpensesDeduction

scope Test_W4IS04_Coder_Art16_Deuda_Sesenta_Y_Siete:
  # Art. 16.5, párrafo tercero: «El límite previsto en este apartado no resultará de aplicación …
  # si la adquisición se financia con deuda, como máximo, en un 70 por ciento del precio de
  # adquisición». El hecho entra como dato del llamador y el límite del art. 16.1 se aplica igual.
  definition result.net_financial_expenses equals $3,500,000.00
  definition result.operating_profit equals $10,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_credit_institution_or_insurer equals false
  definition result.period_is_entity_extinction equals false
  definition result.acquisition_debt_at_most_70_percent_of_price equals true
  assertion result.deductible_net_financial_expenses = $3,000,000.00
  assertion result.non_deductible_net_financial_expenses = $500,000.00
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art16_Deuda_Sobre_Setenta:
  output result scope Lis_related_party_transactions.LisNetFinancialExpensesDeduction

scope Test_W4IS04_Coder_Art16_Deuda_Sobre_Setenta:
  # Art. 16.5: si la deuda supera el 70 por ciento del precio el límite adicional se aplica, y sus
  # gastos «se tendrán en cuenta, igualmente, en el límite a que se refiere el apartado 1»: con un
  # solo beneficio operativo y una sola bolsa de gastos el importe es el mismo que sin el apartado
  # 5, que es lo que fija este caso frente al anterior.
  definition result.net_financial_expenses equals $3,500,000.00
  definition result.operating_profit equals $10,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_credit_institution_or_insurer equals false
  definition result.period_is_entity_extinction equals false
  definition result.acquisition_debt_at_most_70_percent_of_price equals false
  assertion result.deductible_net_financial_expenses = $3,000,000.00
  assertion result.non_deductible_net_financial_expenses = $500,000.00
```

## 8. Art. 17.5 — la diferencia entre el valor de mercado y el valor fiscal

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art17_Mas_Valor:
  output result scope Lis_related_party_transactions.LisMarketValueIncome

scope Test_W4IS04_Coder_Art17_Mas_Valor:
  # Art. 17.5: «la entidad transmitente integrará en su base imponible la diferencia entre el valor
  # de mercado de los elementos transmitidos y su valor fiscal».
  definition result.market_value_of_element equals $150,000.00
  definition result.tax_value_of_element equals $100,000.00
  assertion result.integrated_income = $50,000.00
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art17_Valores_Iguales:
  output result scope Lis_related_party_transactions.LisMarketValueIncome

scope Test_W4IS04_Coder_Art17_Valores_Iguales:
  # Art. 17.5 en `$0`: sin diferencia entre el valor de mercado y el fiscal no hay renta.
  definition result.market_value_of_element equals $100,000.00
  definition result.tax_value_of_element equals $100,000.00
  assertion result.integrated_income = $0.00
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art17_Diferencia_De_Un_Centimo:
  output result scope Lis_related_party_transactions.LisMarketValueIncome

scope Test_W4IS04_Coder_Art17_Diferencia_De_Un_Centimo:
  # Art. 17.5 en `$0.01` de diferencia.
  definition result.market_value_of_element equals $100.01
  definition result.tax_value_of_element equals $100.00
  assertion result.integrated_income = $0.01
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art17_Menos_Valor:
  output result scope Lis_related_party_transactions.LisMarketValueIncome

scope Test_W4IS04_Coder_Art17_Menos_Valor:
  # Art. 17.5: la ley integra «la diferencia», no su exceso, así que una diferencia negativa es una
  # renta negativa y el módulo no la acota en `$0`: el suelo de ADR 003 §4.1 alcanza a las
  # deducciones y a los importes que la ley no permite negativos (ADR 025 §1.6).
  definition result.market_value_of_element equals $100,000.00
  definition result.tax_value_of_element equals $150,000.00
  assertion result.integrated_income = -$50,000.00
```

## 9. Art. 17.6 y 17.10 — la reducción de capital con devolución de aportaciones

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art17_Reduccion_Exceso:
  output result scope Lis_related_party_transactions.LisCapitalReductionIncome

scope Test_W4IS04_Coder_Art17_Reduccion_Exceso:
  # Art. 17.6: el exceso del valor de mercado de los elementos recibidos sobre el valor fiscal de
  # la participación.
  definition result.market_value_of_element_received equals $150,000.00
  definition result.tax_value_of_participation equals $100,000.00
  definition result.capital_reduction_returns_contributions equals true
  assertion result.integrated_income = $50,000.00
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art17_Reduccion_Sin_Exceso:
  output result scope Lis_related_party_transactions.LisCapitalReductionIncome

scope Test_W4IS04_Coder_Art17_Reduccion_Sin_Exceso:
  # Art. 17.6: «el exceso» es un importe no negativo; si los elementos recibidos valen menos que la
  # participación no hay exceso que integrar.
  definition result.market_value_of_element_received equals $100,000.00
  definition result.tax_value_of_participation equals $150,000.00
  definition result.capital_reduction_returns_contributions equals true
  assertion result.integrated_income = $0.00
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art17_Reduccion_Que_No_Devuelve_Aportaciones:
  output result scope Lis_related_party_transactions.LisCapitalReductionIncome

scope Test_W4IS04_Coder_Art17_Reduccion_Que_No_Devuelve_Aportaciones:
  # Art. 17.10: «La reducción de capital cuya finalidad sea diferente a la devolución de
  # aportaciones no determinará para los socios rentas, positivas o negativas, integrables en la
  # base imponible», aunque los elementos recibidos valgan más que la participación.
  definition result.market_value_of_element_received equals $150,000.00
  definition result.tax_value_of_participation equals $100,000.00
  definition result.capital_reduction_returns_contributions equals false
  assertion result.integrated_income = $0.00
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art17_Reduccion_Exceso_De_Un_Centimo:
  output result scope Lis_related_party_transactions.LisCapitalReductionIncome

scope Test_W4IS04_Coder_Art17_Reduccion_Exceso_De_Un_Centimo:
  # Art. 17.6, párrafo primero: «el exceso del valor de mercado de los elementos recibidos sobre el
  # valor fiscal de la participación» con un exceso de `$0.01`. La prima de emisión del párrafo
  # segundo queda fuera del `scope` (ADR 025 §1.4).
  definition result.market_value_of_element_received equals $100.01
  definition result.tax_value_of_participation equals $100.00
  definition result.capital_reduction_returns_contributions equals true
  assertion result.integrated_income = $0.01
```

## 10. Art. 18.3 — la documentación específica y su contenido simplificado

La documentación del art. 18.3 tiene tres estados y no dos (ADR 025 §1.1):
`specific_documentation_required` es la exigibilidad de la documentación del párrafo primero
—verdadera también cuando el contenido exigido es el simplificado— y
`simplified_documentation_required` dice si el contenido exigido es el simplificado. Las dos salidas
son `false` solo en los supuestos del párrafo cuarto que la interfaz recoge —el mismo grupo de
consolidación fiscal y la contraprestación que no supera los 250.000 euros—; son `true` y `true`
cuando la documentación se debe con el contenido simplificado del párrafo segundo y `true` y `false`
cuando se debe con el contenido general.

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art18_Cifra_Negocios_Bajo_45_Millones:
  output result scope Lis_related_party_transactions.LisRelatedPartyDocumentation

scope Test_W4IS04_Coder_Art18_Cifra_Negocios_Bajo_45_Millones:
  # Art. 18.3, párrafo segundo: «cuyo importe neto de la cifra de negocios … sea inferior a 45
  # millones de euros» da acceso al contenido simplificado, y la contraprestación supera los
  # 250.000 euros, así que la documentación es exigible y lo es en su forma simplificada
  # (ADR 025 §1.1): el párrafo segundo reduce el contenido de «dicha documentación», no la exime.
  definition result.net_turnover_amount equals $44,999,999.99
  definition result.counterparty_transactions_amount equals $250,000.01
  definition result.transaction_is_business_transfer equals false
  definition result.transaction_is_share_transfer equals false
  definition result.transaction_is_real_estate equals false
  definition result.transaction_is_intangible_asset equals false
  definition result.entity_and_counterparty_in_same_fiscal_group equals false
  definition result.objective_estimation_related_party_transaction equals false
  assertion result.simplified_documentation_required = true
  assertion result.specific_documentation_required = true
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art18_Cifra_Negocios_45_Millones:
  output result scope Lis_related_party_transactions.LisRelatedPartyDocumentation

scope Test_W4IS04_Coder_Art18_Cifra_Negocios_45_Millones:
  # Art. 18.3, párrafo segundo: 45 millones exactos ya no son «inferiores a 45 millones», así que
  # la documentación es la específica con su contenido general.
  definition result.net_turnover_amount equals $45,000,000.00
  definition result.counterparty_transactions_amount equals $250,000.01
  definition result.transaction_is_business_transfer equals false
  definition result.transaction_is_share_transfer equals false
  definition result.transaction_is_real_estate equals false
  definition result.transaction_is_intangible_asset equals false
  definition result.entity_and_counterparty_in_same_fiscal_group equals false
  definition result.objective_estimation_related_party_transaction equals false
  assertion result.simplified_documentation_required = false
  assertion result.specific_documentation_required = true
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art18_Cifra_Negocios_Sobre_45_Millones:
  output result scope Lis_related_party_transactions.LisRelatedPartyDocumentation

scope Test_W4IS04_Coder_Art18_Cifra_Negocios_Sobre_45_Millones:
  # Art. 18.3, párrafo segundo: por encima de 45 millones tampoco hay contenido simplificado.
  definition result.net_turnover_amount equals $45,000,000.01
  definition result.counterparty_transactions_amount equals $250,000.01
  definition result.transaction_is_business_transfer equals false
  definition result.transaction_is_share_transfer equals false
  definition result.transaction_is_real_estate equals false
  definition result.transaction_is_intangible_asset equals false
  definition result.entity_and_counterparty_in_same_fiscal_group equals false
  definition result.objective_estimation_related_party_transaction equals false
  assertion result.simplified_documentation_required = false
  assertion result.specific_documentation_required = true
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art18_Contraprestacion_250_Menos_Centimo:
  output result scope Lis_related_party_transactions.LisRelatedPartyDocumentation

scope Test_W4IS04_Coder_Art18_Contraprestacion_250_Menos_Centimo:
  # Art. 18.3.d): la documentación específica no es exigible si «el importe de la contraprestación
  # del conjunto de operaciones no supere los 250.000 euros».
  definition result.net_turnover_amount equals $1,000,000.00
  definition result.counterparty_transactions_amount equals $249,999.99
  definition result.transaction_is_business_transfer equals false
  definition result.transaction_is_share_transfer equals false
  definition result.transaction_is_real_estate equals false
  definition result.transaction_is_intangible_asset equals false
  definition result.entity_and_counterparty_in_same_fiscal_group equals false
  definition result.objective_estimation_related_party_transaction equals false
  assertion result.simplified_documentation_required = false
  assertion result.specific_documentation_required = false
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art18_Contraprestacion_250:
  output result scope Lis_related_party_transactions.LisRelatedPartyDocumentation

scope Test_W4IS04_Coder_Art18_Contraprestacion_250:
  # Art. 18.3.d): 250.000 euros exactos «no superan» el umbral y la operación sigue exenta.
  definition result.net_turnover_amount equals $1,000,000.00
  definition result.counterparty_transactions_amount equals $250,000.00
  definition result.transaction_is_business_transfer equals false
  definition result.transaction_is_share_transfer equals false
  definition result.transaction_is_real_estate equals false
  definition result.transaction_is_intangible_asset equals false
  definition result.entity_and_counterparty_in_same_fiscal_group equals false
  definition result.objective_estimation_related_party_transaction equals false
  assertion result.simplified_documentation_required = false
  assertion result.specific_documentation_required = false
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art18_Contraprestacion_250_Mas_Centimo:
  output result scope Lis_related_party_transactions.LisRelatedPartyDocumentation

scope Test_W4IS04_Coder_Art18_Contraprestacion_250_Mas_Centimo:
  # Art. 18.3.d): un céntimo por encima de 250.000 euros ya es «superar» el umbral, así que la
  # documentación del párrafo primero vuelve a ser exigible —aquí con el contenido simplificado del
  # párrafo segundo, de modo que las dos salidas son verdaderas (ADR 025 §1.1)—.
  definition result.net_turnover_amount equals $1,000,000.00
  definition result.counterparty_transactions_amount equals $250,000.01
  definition result.transaction_is_business_transfer equals false
  definition result.transaction_is_share_transfer equals false
  definition result.transaction_is_real_estate equals false
  definition result.transaction_is_intangible_asset equals false
  definition result.entity_and_counterparty_in_same_fiscal_group equals false
  definition result.objective_estimation_related_party_transaction equals false
  assertion result.simplified_documentation_required = true
  assertion result.specific_documentation_required = true
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art18_Mismo_Grupo_Fiscal:
  output result scope Lis_related_party_transactions.LisRelatedPartyDocumentation

scope Test_W4IS04_Coder_Art18_Mismo_Grupo_Fiscal:
  # Art. 18.3.a): no es exigible a las operaciones realizadas entre entidades que se integren en un
  # mismo grupo de consolidación fiscal, aunque la contraprestación supere los 250.000 euros.
  definition result.net_turnover_amount equals $1,000,000.00
  definition result.counterparty_transactions_amount equals $250,000.01
  definition result.transaction_is_business_transfer equals false
  definition result.transaction_is_share_transfer equals false
  definition result.transaction_is_real_estate equals false
  definition result.transaction_is_intangible_asset equals false
  definition result.entity_and_counterparty_in_same_fiscal_group equals true
  definition result.objective_estimation_related_party_transaction equals false
  assertion result.simplified_documentation_required = false
  assertion result.specific_documentation_required = false
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art18_Transmision_Negocios:
  output result scope Lis_related_party_transactions.LisRelatedPartyDocumentation

scope Test_W4IS04_Coder_Art18_Transmision_Negocios:
  # Art. 18.3, párrafo tercero, 2.º: «En ningún caso, el contenido simplificado de la
  # documentación resultará de aplicación a … Las operaciones de transmisión de negocios».
  definition result.net_turnover_amount equals $1,000,000.00
  definition result.counterparty_transactions_amount equals $250,000.01
  definition result.transaction_is_business_transfer equals true
  definition result.transaction_is_share_transfer equals false
  definition result.transaction_is_real_estate equals false
  definition result.transaction_is_intangible_asset equals false
  definition result.entity_and_counterparty_in_same_fiscal_group equals false
  definition result.objective_estimation_related_party_transaction equals false
  assertion result.simplified_documentation_required = false
  assertion result.specific_documentation_required = true
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art18_Transmision_Valores:
  output result scope Lis_related_party_transactions.LisRelatedPartyDocumentation

scope Test_W4IS04_Coder_Art18_Transmision_Valores:
  # Art. 18.3, párrafo tercero, 3.º: la transmisión de valores o participaciones representativos de
  # la participación en los fondos propios de entidades no admitidas a negociación.
  definition result.net_turnover_amount equals $1,000,000.00
  definition result.counterparty_transactions_amount equals $250,000.01
  definition result.transaction_is_business_transfer equals false
  definition result.transaction_is_share_transfer equals true
  definition result.transaction_is_real_estate equals false
  definition result.transaction_is_intangible_asset equals false
  definition result.entity_and_counterparty_in_same_fiscal_group equals false
  definition result.objective_estimation_related_party_transaction equals false
  assertion result.simplified_documentation_required = false
  assertion result.specific_documentation_required = true
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art18_Inmuebles:
  output result scope Lis_related_party_transactions.LisRelatedPartyDocumentation

scope Test_W4IS04_Coder_Art18_Inmuebles:
  # Art. 18.3, párrafo tercero, 4.º: «Las operaciones sobre inmuebles» nunca admiten contenido
  # simplificado.
  definition result.net_turnover_amount equals $1,000,000.00
  definition result.counterparty_transactions_amount equals $250,000.01
  definition result.transaction_is_business_transfer equals false
  definition result.transaction_is_share_transfer equals false
  definition result.transaction_is_real_estate equals true
  definition result.transaction_is_intangible_asset equals false
  definition result.entity_and_counterparty_in_same_fiscal_group equals false
  definition result.objective_estimation_related_party_transaction equals false
  assertion result.simplified_documentation_required = false
  assertion result.specific_documentation_required = true
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art18_Activos_Intangibles:
  output result scope Lis_related_party_transactions.LisRelatedPartyDocumentation

scope Test_W4IS04_Coder_Art18_Activos_Intangibles:
  # Art. 18.3, párrafo tercero, 5.º: «Las operaciones sobre activos intangibles» nunca admiten
  # contenido simplificado.
  definition result.net_turnover_amount equals $1,000,000.00
  definition result.counterparty_transactions_amount equals $250,000.01
  definition result.transaction_is_business_transfer equals false
  definition result.transaction_is_share_transfer equals false
  definition result.transaction_is_real_estate equals false
  definition result.transaction_is_intangible_asset equals true
  definition result.entity_and_counterparty_in_same_fiscal_group equals false
  definition result.objective_estimation_related_party_transaction equals false
  assertion result.simplified_documentation_required = false
  assertion result.specific_documentation_required = true
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art18_Estimacion_Objetiva:
  output result scope Lis_related_party_transactions.LisRelatedPartyDocumentation

scope Test_W4IS04_Coder_Art18_Estimacion_Objetiva:
  # Art. 18.3, párrafo tercero, 1.º: las operaciones de los contribuyentes del IRPF por estimación
  # objetiva con entidades en las que ellos o sus familiares tengan al menos el 25 por ciento.
  definition result.net_turnover_amount equals $1,000,000.00
  definition result.counterparty_transactions_amount equals $250,000.01
  definition result.transaction_is_business_transfer equals false
  definition result.transaction_is_share_transfer equals false
  definition result.transaction_is_real_estate equals false
  definition result.transaction_is_intangible_asset equals false
  definition result.entity_and_counterparty_in_same_fiscal_group equals false
  definition result.objective_estimation_related_party_transaction equals true
  assertion result.simplified_documentation_required = false
  assertion result.specific_documentation_required = true
```

## 11. Art. 18.6 — la presunción de valor de mercado del socio profesional

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art18_6_Presuncion_Procedente:
  output result scope Lis_related_party_transactions.LisRelatedPartyProfessionalServices

scope Test_W4IS04_Coder_Art18_6_Presuncion_Procedente:
  # Art. 18.6: los tres requisitos se cumplen. La letra a) pide «más del 75 por ciento» de los
  # ingresos por actividades profesionales; la letra b) que la retribución de todos los
  # socios-profesionales no sea inferior al 75 por ciento del resultado previo; la letra c) 2.º que
  # la de cada socio no sea inferior a 1,5 veces el salario medio: `$20,000.00 × 1,5 = $30,000.00`.
  definition result.professional_activity_income_share equals 76%
  definition result.partners_remuneration_over_prior_result equals 75%
  definition result.partner_remuneration_amount equals $30,000.00
  definition result.average_salary_of_comparable_employees equals $20,000.00
  definition result.public_multiple_income_indicator equals $7,200.00
  definition result.comparable_employees_exist equals true
  assertion result.market_value_presumption_applicable = true
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art18_6_Retribucion_Bajo_1_5_Veces:
  output result scope Lis_related_party_transactions.LisRelatedPartyProfessionalServices

scope Test_W4IS04_Coder_Art18_6_Retribucion_Bajo_1_5_Veces:
  # Art. 18.6.c) 2.º: un céntimo por debajo de 1,5 veces el salario medio rompe la presunción.
  definition result.professional_activity_income_share equals 76%
  definition result.partners_remuneration_over_prior_result equals 75%
  definition result.partner_remuneration_amount equals $29,999.99
  definition result.average_salary_of_comparable_employees equals $20,000.00
  definition result.public_multiple_income_indicator equals $7,200.00
  definition result.comparable_employees_exist equals true
  assertion result.market_value_presumption_applicable = false
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art18_6_Retribucion_Sobre_1_5_Veces:
  output result scope Lis_related_party_transactions.LisRelatedPartyProfessionalServices

scope Test_W4IS04_Coder_Art18_6_Retribucion_Sobre_1_5_Veces:
  # Art. 18.6.c) 2.º: un céntimo por encima de 1,5 veces el salario medio mantiene la presunción.
  definition result.professional_activity_income_share equals 76%
  definition result.partners_remuneration_over_prior_result equals 75%
  definition result.partner_remuneration_amount equals $30,000.01
  definition result.average_salary_of_comparable_employees equals $20,000.00
  definition result.public_multiple_income_indicator equals $7,200.00
  definition result.comparable_employees_exist equals true
  assertion result.market_value_presumption_applicable = true
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art18_6_Sin_Asalariados_Comparables_IPREM:
  output result scope Lis_related_party_transactions.LisRelatedPartyProfessionalServices

scope Test_W4IS04_Coder_Art18_6_Sin_Asalariados_Comparables_IPREM:
  # Art. 18.6.c) 2.º: «En ausencia de estos últimos, la cuantía de las citadas retribuciones no
  # podrá ser inferior a 5 veces el Indicador Público de Renta de Efectos Múltiples»:
  # `$7,200.00 × 5 = $36,000.00`.
  definition result.professional_activity_income_share equals 76%
  definition result.partners_remuneration_over_prior_result equals 75%
  definition result.partner_remuneration_amount equals $36,000.00
  definition result.average_salary_of_comparable_employees equals $20,000.00
  definition result.public_multiple_income_indicator equals $7,200.00
  definition result.comparable_employees_exist equals false
  assertion result.market_value_presumption_applicable = true
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art18_6_Bajo_5_Veces_IPREM:
  output result scope Lis_related_party_transactions.LisRelatedPartyProfessionalServices

scope Test_W4IS04_Coder_Art18_6_Bajo_5_Veces_IPREM:
  # Art. 18.6.c) 2.º: un céntimo por debajo de 5 veces el IPREM rompe la presunción.
  definition result.professional_activity_income_share equals 76%
  definition result.partners_remuneration_over_prior_result equals 75%
  definition result.partner_remuneration_amount equals $35,999.99
  definition result.average_salary_of_comparable_employees equals $20,000.00
  definition result.public_multiple_income_indicator equals $7,200.00
  definition result.comparable_employees_exist equals false
  assertion result.market_value_presumption_applicable = false
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art18_6_Sobre_5_Veces_IPREM:
  output result scope Lis_related_party_transactions.LisRelatedPartyProfessionalServices

scope Test_W4IS04_Coder_Art18_6_Sobre_5_Veces_IPREM:
  # Art. 18.6.c) 2.º: un céntimo por encima de 5 veces el IPREM mantiene la presunción.
  definition result.professional_activity_income_share equals 76%
  definition result.partners_remuneration_over_prior_result equals 75%
  definition result.partner_remuneration_amount equals $36,000.01
  definition result.average_salary_of_comparable_employees equals $20,000.00
  definition result.public_multiple_income_indicator equals $7,200.00
  definition result.comparable_employees_exist equals false
  assertion result.market_value_presumption_applicable = true
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art18_6_Ingresos_75_Exacto:
  output result scope Lis_related_party_transactions.LisRelatedPartyProfessionalServices

scope Test_W4IS04_Coder_Art18_6_Ingresos_75_Exacto:
  # Art. 18.6.a): el corte es «más del 75 por ciento», así que el 75 por ciento exacto no llega.
  definition result.professional_activity_income_share equals 75%
  definition result.partners_remuneration_over_prior_result equals 75%
  definition result.partner_remuneration_amount equals $30,000.00
  definition result.average_salary_of_comparable_employees equals $20,000.00
  definition result.public_multiple_income_indicator equals $7,200.00
  definition result.comparable_employees_exist equals true
  assertion result.market_value_presumption_applicable = false
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art18_6_Ingresos_Bajo_75:
  output result scope Lis_related_party_transactions.LisRelatedPartyProfessionalServices

scope Test_W4IS04_Coder_Art18_6_Ingresos_Bajo_75:
  # Art. 18.6.a): un céntimo de punto porcentual por debajo del 75 por ciento.
  definition result.professional_activity_income_share equals 74.99%
  definition result.partners_remuneration_over_prior_result equals 75%
  definition result.partner_remuneration_amount equals $30,000.00
  definition result.average_salary_of_comparable_employees equals $20,000.00
  definition result.public_multiple_income_indicator equals $7,200.00
  definition result.comparable_employees_exist equals true
  assertion result.market_value_presumption_applicable = false
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art18_6_Ingresos_Sobre_75:
  output result scope Lis_related_party_transactions.LisRelatedPartyProfessionalServices

scope Test_W4IS04_Coder_Art18_6_Ingresos_Sobre_75:
  # Art. 18.6.a): un céntimo de punto porcentual por encima del 75 por ciento ya es «más del 75 por
  # ciento».
  definition result.professional_activity_income_share equals 75.01%
  definition result.partners_remuneration_over_prior_result equals 75%
  definition result.partner_remuneration_amount equals $30,000.00
  definition result.average_salary_of_comparable_employees equals $20,000.00
  definition result.public_multiple_income_indicator equals $7,200.00
  definition result.comparable_employees_exist equals true
  assertion result.market_value_presumption_applicable = true
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art18_6_Retribuciones_Bajo_75:
  output result scope Lis_related_party_transactions.LisRelatedPartyProfessionalServices

scope Test_W4IS04_Coder_Art18_6_Retribuciones_Bajo_75:
  # Art. 18.6.b): la retribución de todos los socios-profesionales no puede ser inferior al 75 por
  # ciento del resultado previo; un céntimo de punto por debajo lo incumple, aunque cada socio cobre
  # 1,5 veces el salario medio.
  definition result.professional_activity_income_share equals 76%
  definition result.partners_remuneration_over_prior_result equals 74.99%
  definition result.partner_remuneration_amount equals $30,000.00
  definition result.average_salary_of_comparable_employees equals $20,000.00
  definition result.public_multiple_income_indicator equals $7,200.00
  definition result.comparable_employees_exist equals true
  assertion result.market_value_presumption_applicable = false
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art18_6_Retribuciones_Sobre_75:
  output result scope Lis_related_party_transactions.LisRelatedPartyProfessionalServices

scope Test_W4IS04_Coder_Art18_6_Retribuciones_Sobre_75:
  # Art. 18.6.b): un céntimo de punto por encima del 75 por ciento cumple el requisito.
  definition result.professional_activity_income_share equals 76%
  definition result.partners_remuneration_over_prior_result equals 75.01%
  definition result.partner_remuneration_amount equals $30,000.00
  definition result.average_salary_of_comparable_employees equals $20,000.00
  definition result.public_multiple_income_indicator equals $7,200.00
  definition result.comparable_employees_exist equals true
  assertion result.market_value_presumption_applicable = true
```

## 12. Art. 18.11 — el reparto de la diferencia

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art18_11_Diferencia_A_Favor_Del_Socio:
  output result scope Lis_related_party_transactions.LisRelatedPartyDifferenceAllocation

scope Test_W4IS04_Coder_Art18_11_Diferencia_A_Favor_Del_Socio:
  # Art. 18.11.a): con un 25 por ciento de participación, la diferencia de `$20,000.00` a favor del
  # socio es retribución de fondos propios para la entidad en su totalidad, y para el socio
  # `$5,000.00` de participación en beneficios y `$15,000.00` de utilidad percibida por su condición
  # de socio (art. 25.1.d LIRPF).
  definition result.agreed_value equals $120,000.00
  definition result.market_value equals $100,000.00
  definition result.participation_percentage equals 25%
  assertion result.own_funds_remuneration_amount = $20,000.00
  assertion result.partner_profit_distribution_amount = $5,000.00
  assertion result.partner_income_amount = $15,000.00
  assertion result.partner_liberality_amount = $0.00
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art18_11_Participacion_Cero:
  output result scope Lis_related_party_transactions.LisRelatedPartyDifferenceAllocation

scope Test_W4IS04_Coder_Art18_11_Participacion_Cero:
  # Art. 18.11.a) con una participación del 0 por ciento: no hay parte que se corresponda con el
  # porcentaje y toda la diferencia es utilidad percibida por el socio.
  definition result.agreed_value equals $120,000.00
  definition result.market_value equals $100,000.00
  definition result.participation_percentage equals 0%
  assertion result.own_funds_remuneration_amount = $20,000.00
  assertion result.partner_profit_distribution_amount = $0.00
  assertion result.partner_income_amount = $20,000.00
  assertion result.partner_liberality_amount = $0.00
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art18_11_Participacion_Total:
  output result scope Lis_related_party_transactions.LisRelatedPartyDifferenceAllocation

scope Test_W4IS04_Coder_Art18_11_Participacion_Total:
  # Art. 18.11.a) con una participación del 100 por ciento: toda la diferencia es participación en
  # beneficios y no queda utilidad percibida.
  definition result.agreed_value equals $120,000.00
  definition result.market_value equals $100,000.00
  definition result.participation_percentage equals 100%
  assertion result.own_funds_remuneration_amount = $20,000.00
  assertion result.partner_profit_distribution_amount = $20,000.00
  assertion result.partner_income_amount = $0.00
  assertion result.partner_liberality_amount = $0.00
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art18_11_Diferencia_A_Favor_De_La_Entidad:
  output result scope Lis_related_party_transactions.LisRelatedPartyDifferenceAllocation

scope Test_W4IS04_Coder_Art18_11_Diferencia_A_Favor_De_La_Entidad:
  # Art. 18.11.b): la diferencia de `$20,000.00` a favor de la entidad es, en la parte del 25 por
  # ciento, aportación del socio a los fondos propios —que aumenta el valor de adquisición de su
  # participación y no es renta—, y en el resto liberalidad para el socio.
  definition result.agreed_value equals $100,000.00
  definition result.market_value equals $120,000.00
  definition result.participation_percentage equals 25%
  assertion result.own_funds_remuneration_amount = $0.00
  assertion result.partner_profit_distribution_amount = $0.00
  assertion result.partner_income_amount = $0.00
  assertion result.partner_liberality_amount = $15,000.00
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art18_11_Sin_Diferencia:
  output result scope Lis_related_party_transactions.LisRelatedPartyDifferenceAllocation

scope Test_W4IS04_Coder_Art18_11_Sin_Diferencia:
  # Art. 18.11 en `$0`: si el valor convenido coincide con el de mercado no hay diferencia que
  # repartir.
  definition result.agreed_value equals $100,000.00
  definition result.market_value equals $100,000.00
  definition result.participation_percentage equals 25%
  assertion result.own_funds_remuneration_amount = $0.00
  assertion result.partner_profit_distribution_amount = $0.00
  assertion result.partner_income_amount = $0.00
  assertion result.partner_liberality_amount = $0.00
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art18_11_Diferencia_De_Dos_Centimos:
  output result scope Lis_related_party_transactions.LisRelatedPartyDifferenceAllocation

scope Test_W4IS04_Coder_Art18_11_Diferencia_De_Dos_Centimos:
  # Art. 18.11.a): una diferencia de dos céntimos al 50 por ciento deja un céntimo en cada una de las
  # dos partes del socio.
  definition result.agreed_value equals $100.02
  definition result.market_value equals $100.00
  definition result.participation_percentage equals 50%
  assertion result.own_funds_remuneration_amount = $0.02
  assertion result.partner_profit_distribution_amount = $0.01
  assertion result.partner_income_amount = $0.01
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art18_11_Porcentaje_Sobre_Uno:
  output result scope Lis_related_party_transactions.LisRelatedPartyDifferenceAllocation

scope Test_W4IS04_Coder_Art18_11_Porcentaje_Sobre_Uno:
  # ADR 003 §3.e.2: el porcentaje de participación se acota en `[0, 1]`, así que un 150 por ciento
  # llega al módulo como el 100 por ciento.
  definition result.agreed_value equals $120,000.00
  definition result.market_value equals $100,000.00
  definition result.participation_percentage equals 150%
  assertion result.partner_profit_distribution_amount = $20,000.00
  assertion result.partner_income_amount = $0.00
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art18_11_Porcentaje_Negativo:
  output result scope Lis_related_party_transactions.LisRelatedPartyDifferenceAllocation

scope Test_W4IS04_Coder_Art18_11_Porcentaje_Negativo:
  # ADR 003 §3.e.2: un porcentaje negativo se acota en el 0 por ciento, así que toda la diferencia a
  # favor del socio queda como utilidad percibida.
  definition result.agreed_value equals $120,000.00
  definition result.market_value equals $100,000.00
  definition result.participation_percentage equals -10%
  assertion result.partner_profit_distribution_amount = $0.00
  assertion result.partner_income_amount = $20,000.00
```

Los dos casos anteriores sacan el porcentaje del rango `[0 %, 100 %]` con la diferencia a favor del
socio, de modo que la cota superior se prueba en la letra a) y la inferior no llega a ejecutarse: con
la diferencia a favor del socio la rama de la letra b) vale `$0`. Los dos casos siguientes invierten
el signo de la diferencia —convenido `$900.00`, mercado `$1,000.00`, diferencia de `$100.00` a favor
de la entidad— y ponen el porcentaje fuera de rango: la aportación a fondos propios es el único
producto donde la cota liga, y la liberalidad es su resta. Sin cota, un 150 por ciento daría
`$100.00 × 150% = $150.00` de aportación y una liberalidad de `-$50.00`, y un −10 por ciento daría
`-$10.00` y una liberalidad de `$110.00`.

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art18_11_Porcentaje_Sobre_Uno_Letra_B:
  output result scope Lis_related_party_transactions.LisRelatedPartyDifferenceAllocation

scope Test_W4IS04_Coder_Art18_11_Porcentaje_Sobre_Uno_Letra_B:
  # ADR 003 §3.e.2: con la diferencia a favor de la entidad, el 150 por ciento llega como el 100 por
  # ciento, así que la aportación a fondos propios consume la diferencia entera y no hay liberalidad.
  definition result.agreed_value equals $900.00
  definition result.market_value equals $1,000.00
  definition result.participation_percentage equals 150%
  assertion result.own_funds_remuneration_amount = $0.00
  assertion result.partner_profit_distribution_amount = $0.00
  assertion result.partner_income_amount = $0.00
  assertion result.partner_liberality_amount = $0.00
```

```catala
#[test]
declaration scope Test_W4IS04_Coder_Art18_11_Porcentaje_Negativo_Letra_B:
  output result scope Lis_related_party_transactions.LisRelatedPartyDifferenceAllocation

scope Test_W4IS04_Coder_Art18_11_Porcentaje_Negativo_Letra_B:
  # ADR 003 §3.e.2: un porcentaje negativo se acota en el 0 por ciento, así que no hay aportación a
  # fondos propios y la diferencia a favor de la entidad es liberalidad entera para el socio.
  definition result.agreed_value equals $900.00
  definition result.market_value equals $1,000.00
  definition result.participation_percentage equals -10%
  assertion result.own_funds_remuneration_amount = $0.00
  assertion result.partner_profit_distribution_amount = $0.00
  assertion result.partner_income_amount = $0.00
  assertion result.partner_liberality_amount = $100.00
```

## 13. Prueba de la corrección — el reparto del art. 18.11 suma la diferencia en las dos letras

Prueba separada de la corrección que aplica la nota de redondeo congelada del ticket: la parte que
corresponde al porcentaje es un solo producto sobre `money` y el resto es una resta exacta. Los seis
casos usan diferencias de uno, tres y cinco céntimos, que es donde los dos productos independientes
dejaban de sumar la diferencia, y cubren las dos letras del apartado (a favor del socio y a favor de
la entidad). El redondeo de `money` es mitad hacia arriba en valor absoluto (`src/core/fiscal_types.catala_en.md`
§4), y cada caso deja escrito el producto del tramo para que la resta se pueda leer a mano.

```catala
#[test]
declaration scope Test_W4IS04_Correccion_Art18_11_Socio_Un_Centimo_Al_Cincuenta:
  output result scope Lis_related_party_transactions.LisRelatedPartyDifferenceAllocation

scope Test_W4IS04_Correccion_Art18_11_Socio_Un_Centimo_Al_Cincuenta:
  # Letra a), un céntimo al 50 por ciento: `$0.01 × 50% = $0.005` se redondea alejándose de cero a
  # `$0.01` de participación en beneficios y el resto es `0,01 − 0,01 = $0.00` de utilidad percibida.
  # Los dos tramos suman el céntimo de la diferencia.
  definition result.agreed_value equals $100.01
  definition result.market_value equals $100.00
  definition result.participation_percentage equals 50%
  assertion result.own_funds_remuneration_amount = $0.01
  assertion result.partner_profit_distribution_amount = $0.01
  assertion result.partner_income_amount = $0.00
```

```catala
#[test]
declaration scope Test_W4IS04_Correccion_Art18_11_Socio_Tres_Centimos_Al_Cincuenta:
  output result scope Lis_related_party_transactions.LisRelatedPartyDifferenceAllocation

scope Test_W4IS04_Correccion_Art18_11_Socio_Tres_Centimos_Al_Cincuenta:
  # Letra a), tres céntimos al 50 por ciento: `$0.03 × 50% = $0.015` se redondea a `$0.02` de
  # participación en beneficios y el resto es `0,03 − 0,02 = $0.01`. Con dos productos independientes
  # los tramos sumaban `$0.02 + $0.02 = $0.04`.
  definition result.agreed_value equals $100.03
  definition result.market_value equals $100.00
  definition result.participation_percentage equals 50%
  assertion result.partner_profit_distribution_amount = $0.02
  assertion result.partner_income_amount = $0.01
```

```catala
#[test]
declaration scope Test_W4IS04_Correccion_Art18_11_Socio_Cinco_Centimos_Al_Cincuenta:
  output result scope Lis_related_party_transactions.LisRelatedPartyDifferenceAllocation

scope Test_W4IS04_Correccion_Art18_11_Socio_Cinco_Centimos_Al_Cincuenta:
  # Letra a), cinco céntimos al 50 por ciento: `$0.05 × 50% = $0.025` se redondea a `$0.03` de
  # participación en beneficios y el resto es `0,05 − 0,03 = $0.02`. Es el caso en que el tramo del
  # porcentaje gana el céntimo: la resta lo devuelve al tramo complementario en vez de duplicarlo.
  definition result.agreed_value equals $100.05
  definition result.market_value equals $100.00
  definition result.participation_percentage equals 50%
  assertion result.partner_profit_distribution_amount = $0.03
  assertion result.partner_income_amount = $0.02
```

```catala
#[test]
declaration scope Test_W4IS04_Correccion_Art18_11_Entidad_Un_Centimo_Al_Cincuenta:
  output result scope Lis_related_party_transactions.LisRelatedPartyDifferenceAllocation

scope Test_W4IS04_Correccion_Art18_11_Entidad_Un_Centimo_Al_Cincuenta:
  # Letra b), un céntimo a favor de la entidad al 50 por ciento: la aportación a fondos propios
  # (sin salida) es `$0.01 × 50% = $0.005` redondeada a `$0.01` y la liberalidad es
  # `0,01 − 0,01 = $0.00`. Con el segundo producto independiente la liberalidad habría sido
  # `$0.01 × 50% = $0.01` y el céntimo se habría contado dos veces.
  definition result.agreed_value equals $100.00
  definition result.market_value equals $100.01
  definition result.participation_percentage equals 50%
  assertion result.own_funds_remuneration_amount = $0.00
  assertion result.partner_profit_distribution_amount = $0.00
  assertion result.partner_income_amount = $0.00
  assertion result.partner_liberality_amount = $0.00
```

```catala
#[test]
declaration scope Test_W4IS04_Correccion_Art18_11_Entidad_Tres_Centimos_Al_Cincuenta:
  output result scope Lis_related_party_transactions.LisRelatedPartyDifferenceAllocation

scope Test_W4IS04_Correccion_Art18_11_Entidad_Tres_Centimos_Al_Cincuenta:
  # Letra b), tres céntimos al 50 por ciento: aportación `$0.03 × 50% = $0.015` redondeada a `$0.02`
  # y liberalidad `0,03 − 0,02 = $0.01`. El segundo producto independiente daba `$0.02` de
  # liberalidad y los dos tramos sumaban `$0.04`.
  definition result.agreed_value equals $100.00
  definition result.market_value equals $100.03
  definition result.participation_percentage equals 50%
  assertion result.partner_liberality_amount = $0.01
```

```catala
#[test]
declaration scope Test_W4IS04_Correccion_Art18_11_Entidad_Cinco_Centimos_Al_Cincuenta:
  output result scope Lis_related_party_transactions.LisRelatedPartyDifferenceAllocation

scope Test_W4IS04_Correccion_Art18_11_Entidad_Cinco_Centimos_Al_Cincuenta:
  # Letra b), cinco céntimos al 50 por ciento: aportación `$0.05 × 50% = $0.025` redondeada a
  # `$0.03` y liberalidad `0,05 − 0,03 = $0.02`. El segundo producto independiente daba `$0.03` de
  # liberalidad.
  definition result.agreed_value equals $100.00
  definition result.market_value equals $100.05
  definition result.participation_percentage equals 50%
  assertion result.partner_liberality_amount = $0.02
```

```catala
#[test]
declaration scope Test_W4IS04_Correccion_Art18_11_Socio_Cinco_Centimos_Al_Setenta:
  output result scope Lis_related_party_transactions.LisRelatedPartyDifferenceAllocation

scope Test_W4IS04_Correccion_Art18_11_Socio_Cinco_Centimos_Al_Setenta:
  # Letra a), cinco céntimos al 70 por ciento: `$0.05 × 70% = $0.035` se redondea a `$0.04` de
  # participación en beneficios y el resto es `0,05 − 0,04 = $0.01`. Es el otro desdoblamiento de
  # medio céntimo del 50 por ciento, y el tramo del porcentaje vuelve a ganar el céntimo.
  definition result.agreed_value equals $100.05
  definition result.market_value equals $100.00
  definition result.participation_percentage equals 70%
  assertion result.partner_profit_distribution_amount = $0.04
  assertion result.partner_income_amount = $0.01
```

```catala
#[test]
declaration scope Test_W4IS04_Correccion_Art18_11_Entidad_Cinco_Centimos_Al_Setenta:
  output result scope Lis_related_party_transactions.LisRelatedPartyDifferenceAllocation

scope Test_W4IS04_Correccion_Art18_11_Entidad_Cinco_Centimos_Al_Setenta:
  # Letra b), cinco céntimos a favor de la entidad al 70 por ciento: aportación
  # `$0.05 × 70% = $0.035` redondeada a `$0.04` y liberalidad `0,05 − 0,04 = $0.01`. Con el segundo
  # producto independiente la liberalidad habría sido `$0.05 × 30% = $0.015 → $0.02`.
  definition result.agreed_value equals $100.00
  definition result.market_value equals $100.05
  definition result.participation_percentage equals 70%
  assertion result.partner_liberality_amount = $0.01
```
