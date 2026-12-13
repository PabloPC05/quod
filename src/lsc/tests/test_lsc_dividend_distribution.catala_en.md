> Using Lsc_dividend_distribution

# Tests (Coder) — W4-LSC-03 Límites al reparto de dividendos y prorrata de la distribución

Cubre los tres `scope` del módulo. `LscDividendDistributionLimit` (art. 273.2): la atención de la
reserva legal del art. 274.1, la compensación de las pérdidas de ejercicios anteriores, la
exclusión de los beneficios imputados directamente al patrimonio neto, la holgura del patrimonio
neto sobre el capital social y el menor de los dos límites. `LscResearchAndDevelopmentDistributionLimit`
(art. 273.3): la comparación entre reservas disponibles y gastos de investigación y desarrollo del
activo, con el importe exigido y no el déficit. `LscDividendDistribution` (art. 275): la prorrata
por participación en el capital social o por capital desembolsado, con la fracción acotada en
`[0, 1]` y un solo redondeo.

La base del reparto suma cada término con su signo y solo el total y la salida se acotan en `$0`
(`ADR 030 §0.3` y §2.2): por eso §1.6 prueba un resultado del ejercicio negativo que resta, y §1.7
el caso del arbitraje —`-$50,000.00` de resultado con `$80,000.00` de reservas de libre
disposición reparten `$30,000.00`, no `$80,000.00`—.

Umbrales del backlog, con sus literales:

- **`$0`.** La holgura del patrimonio neto se prueba en `$0.00` (patrimonio neto igual al capital
  social, reparto admisible nulo aunque el fondo repartible sea grande) y en `$0.01` (holgura de un
  céntimo). La reserva disponible exigida del art. 273.3 se prueba con los gastos de investigación
  y desarrollo en `$0.00` y en `$0.01` frente a unas reservas disponibles de `$0.00`, `$0.01` y
  `$0.02`. El fondo repartible se prueba en `$0.00` y en `$0.01`, y el importe acordado a repartir
  en `$0.00` y en `$0.01`.
- **`0 %`.** Participación nula: la sociedad limitada con participación `0.0` y la anónima con
  capital desembolsado `0.0` reparten `$0.00`; una participación negativa se acota en `0.0`.
- **`100 %`.** Participación `1.0` (socio único o capital íntegramente desembolsado) reparte el
  importe entero, `0.99` deja un uno por ciento y `1.01` se acota en `1.0`.

Clases de entrada del ticket:

- **`negative_money`:** beneficio del ejercicio negativo, reservas de libre disposición negativas,
  pérdidas de ejercicios anteriores negativas, beneficios imputados al patrimonio neto negativos,
  gastos de investigación y desarrollo negativos e importe acordado a repartir negativo.

## 1. Art. 273.2 — la holgura del patrimonio neto sobre el capital social ($0)

### 1.1 Sin holgura el reparto admisible es nulo

El fondo repartible es grande (`$140,000.00`: `$100,000.00` de beneficio menos `$10,000.00` de
reserva legal más `$50,000.00` de reservas de libre disposición), pero el patrimonio neto iguala el
capital social y el precepto no permite repartir nada.

```catala

#[test]
declaration scope Test_Lsc_Dividend_Limit_Holgura_Cero:
  output result scope Lsc_dividend_distribution.LscDividendDistributionLimit

scope Test_Lsc_Dividend_Limit_Holgura_Cero:
  definition result.profit_of_the_year equals $100,000.00
  definition result.freely_disposable_reserves equals $50,000.00
  definition result.legal_reserve_endowment equals $10,000.00
  definition result.net_assets equals $120,000.00
  definition result.share_capital equals $120,000.00
  definition result.prior_years_losses equals $0.00
  definition result.profit_directly_recognised_in_net_assets equals $0.00
  assertion result.profit_applied_to_prior_years_losses = $0.00
  assertion result.distributable_profit = $0.00
  assertion result.net_assets_after_distribution = $120,000.00

#[test]
declaration scope Test_Lsc_Dividend_Limit_Holgura_Un_Centimo:
  output result scope Lsc_dividend_distribution.LscDividendDistributionLimit

scope Test_Lsc_Dividend_Limit_Holgura_Un_Centimo:
  definition result.profit_of_the_year equals $100,000.00
  definition result.freely_disposable_reserves equals $50,000.00
  definition result.legal_reserve_endowment equals $10,000.00
  definition result.net_assets equals $120,000.01
  definition result.share_capital equals $120,000.00
  definition result.prior_years_losses equals $0.00
  definition result.profit_directly_recognised_in_net_assets equals $0.00
  assertion result.distributable_profit = $0.01
  assertion result.net_assets_after_distribution = $120,000.00
```

### 1.2 La holgura recorta el fondo repartible

Con `$130,000.00` de patrimonio neto y `$120,000.00` de capital, la holgura es `$10,000.00` y deja
el máximo distribuible en esa cifra aunque el fondo repartible sea de `$100,000.00`.

```catala

#[test]
declaration scope Test_Lsc_Dividend_Limit_Holgura_Recorta:
  output result scope Lsc_dividend_distribution.LscDividendDistributionLimit

scope Test_Lsc_Dividend_Limit_Holgura_Recorta:
  definition result.profit_of_the_year equals $100,000.00
  definition result.freely_disposable_reserves equals $0.00
  definition result.legal_reserve_endowment equals $0.00
  definition result.net_assets equals $130,000.00
  definition result.share_capital equals $120,000.00
  definition result.prior_years_losses equals $0.00
  definition result.profit_directly_recognised_in_net_assets equals $0.00
  assertion result.distributable_profit = $10,000.00
  assertion result.net_assets_after_distribution = $120,000.00

#[test]
declaration scope Test_Lsc_Dividend_Limit_Holgura_Recorta_Un_Centimo_Menos:
  output result scope Lsc_dividend_distribution.LscDividendDistributionLimit

scope Test_Lsc_Dividend_Limit_Holgura_Recorta_Un_Centimo_Menos:
  definition result.profit_of_the_year equals $100,000.00
  definition result.freely_disposable_reserves equals $0.00
  definition result.legal_reserve_endowment equals $0.00
  definition result.net_assets equals $129,999.99
  definition result.share_capital equals $120,000.00
  definition result.prior_years_losses equals $0.00
  definition result.profit_directly_recognised_in_net_assets equals $0.00
  assertion result.distributable_profit = $9,999.99
  assertion result.net_assets_after_distribution = $120,000.00

#[test]
declaration scope Test_Lsc_Dividend_Limit_Holgura_Recorta_Un_Centimo_Mas:
  output result scope Lsc_dividend_distribution.LscDividendDistributionLimit

scope Test_Lsc_Dividend_Limit_Holgura_Recorta_Un_Centimo_Mas:
  definition result.profit_of_the_year equals $100,000.00
  definition result.freely_disposable_reserves equals $0.00
  definition result.legal_reserve_endowment equals $0.00
  definition result.net_assets equals $130,000.01
  definition result.share_capital equals $120,000.00
  definition result.prior_years_losses equals $0.00
  definition result.profit_directly_recognised_in_net_assets equals $0.00
  assertion result.distributable_profit = $10,000.01
  assertion result.net_assets_after_distribution = $120,000.00
```

### 1.3 Los beneficios imputados directamente al patrimonio neto no se distribuyen ni indirectamente

`$150,000.00` de patrimonio neto sobre `$120,000.00` de capital darían `$30,000.00` de holgura, pero
`$20,000.00` son beneficios imputados directamente al patrimonio neto: la holgura distribuible es
`$10,000.00`, que es el menor de los dos límites del inciso final del párrafo primero (`ADR 030`
§2.4).

```catala

#[test]
declaration scope Test_Lsc_Dividend_Limit_Beneficios_Imputados_Al_Patrimonio_Neto:
  output result scope Lsc_dividend_distribution.LscDividendDistributionLimit

scope Test_Lsc_Dividend_Limit_Beneficios_Imputados_Al_Patrimonio_Neto:
  definition result.profit_of_the_year equals $200,000.00
  definition result.freely_disposable_reserves equals $0.00
  definition result.legal_reserve_endowment equals $0.00
  definition result.net_assets equals $150,000.00
  definition result.share_capital equals $120,000.00
  definition result.prior_years_losses equals $0.00
  definition result.profit_directly_recognised_in_net_assets equals $20,000.00
  assertion result.distributable_profit = $10,000.00
  assertion result.net_assets_after_distribution = $140,000.00

#[test]
declaration scope Test_Lsc_Dividend_Limit_Beneficios_Imputados_Consumen_La_Holgura:
  output result scope Lsc_dividend_distribution.LscDividendDistributionLimit

scope Test_Lsc_Dividend_Limit_Beneficios_Imputados_Consumen_La_Holgura:
  # Los beneficios imputados al patrimonio neto cubren la holgura entera: no queda reparto.
  definition result.profit_of_the_year equals $200,000.00
  definition result.freely_disposable_reserves equals $0.00
  definition result.legal_reserve_endowment equals $0.00
  definition result.net_assets equals $150,000.00
  definition result.share_capital equals $120,000.00
  definition result.prior_years_losses equals $0.00
  definition result.profit_directly_recognised_in_net_assets equals $30,000.00
  assertion result.distributable_profit = $0.00
  assertion result.net_assets_after_distribution = $150,000.00

#[test]
declaration scope Test_Lsc_Dividend_Limit_Beneficios_Imputados_Negativos:
  output result scope Lsc_dividend_distribution.LscDividendDistributionLimit

scope Test_Lsc_Dividend_Limit_Beneficios_Imputados_Negativos:
  # Un saldo negativo de beneficios imputados al patrimonio neto es una pérdida imputada a
  # patrimonio neto: de los dos límites del inciso final del párrafo primero el vinculante es
  # `patrimonio neto − capital social`, así que la holgura sigue siendo `$10,000.00` (ADR 030 §2.4).
  definition result.profit_of_the_year equals $100,000.00
  definition result.freely_disposable_reserves equals $0.00
  definition result.legal_reserve_endowment equals $0.00
  definition result.net_assets equals $130,000.00
  definition result.share_capital equals $120,000.00
  definition result.prior_years_losses equals $0.00
  definition result.profit_directly_recognised_in_net_assets equals -$5,000.00
  assertion result.distributable_profit = $10,000.00
  assertion result.net_assets_after_distribution = $120,000.00
```

### 1.4 El fondo repartible recorta cuando es menor que la holgura

Con `$1,000,000.00` de patrimonio neto la holgura (`$880,000.00`) no limita: manda el fondo
repartible, `$100,000.00` de beneficio menos `$10,000.00` de reserva legal más `$50,000.00` de
reservas de libre disposición.

```catala

#[test]
declaration scope Test_Lsc_Dividend_Limit_Fondo_Repartible_Recorta:
  output result scope Lsc_dividend_distribution.LscDividendDistributionLimit

scope Test_Lsc_Dividend_Limit_Fondo_Repartible_Recorta:
  definition result.profit_of_the_year equals $100,000.00
  definition result.freely_disposable_reserves equals $50,000.00
  definition result.legal_reserve_endowment equals $10,000.00
  definition result.net_assets equals $1,000,000.00
  definition result.share_capital equals $120,000.00
  definition result.prior_years_losses equals $0.00
  definition result.profit_directly_recognised_in_net_assets equals $0.00
  assertion result.distributable_profit = $140,000.00
  assertion result.net_assets_after_distribution = $860,000.00

#[test]
declaration scope Test_Lsc_Dividend_Limit_Fondo_Repartible_Cero:
  # El fondo repartible es exactamente `$0.00`: `$100,000.00` de beneficio menos `$100,000.00` de
  # reservas de libre disposición negativas. Todo el beneficio queda absorbido.
  output result scope Lsc_dividend_distribution.LscDividendDistributionLimit

scope Test_Lsc_Dividend_Limit_Fondo_Repartible_Cero:
  definition result.profit_of_the_year equals $100,000.00
  definition result.freely_disposable_reserves equals -$100,000.00
  definition result.legal_reserve_endowment equals $0.00
  definition result.net_assets equals $500,000.00
  definition result.share_capital equals $120,000.00
  definition result.prior_years_losses equals $0.00
  definition result.profit_directly_recognised_in_net_assets equals $0.00
  assertion result.distributable_profit = $0.00
  assertion result.net_assets_after_distribution = $500,000.00

#[test]
declaration scope Test_Lsc_Dividend_Limit_Fondo_Repartible_Un_Centimo:
  output result scope Lsc_dividend_distribution.LscDividendDistributionLimit

scope Test_Lsc_Dividend_Limit_Fondo_Repartible_Un_Centimo:
  definition result.profit_of_the_year equals $100,000.00
  definition result.freely_disposable_reserves equals -$99,999.99
  definition result.legal_reserve_endowment equals $0.00
  definition result.net_assets equals $500,000.00
  definition result.share_capital equals $120,000.00
  definition result.prior_years_losses equals $0.00
  definition result.profit_directly_recognised_in_net_assets equals $0.00
  assertion result.distributable_profit = $0.01
  assertion result.net_assets_after_distribution = $499,999.99
```

### 1.5 Pérdidas de ejercicios anteriores (art. 273.2, párrafo segundo)

```catala

#[test]
declaration scope Test_Lsc_Dividend_Limit_Perdidas_Anteriores:
  output result scope Lsc_dividend_distribution.LscDividendDistributionLimit

scope Test_Lsc_Dividend_Limit_Perdidas_Anteriores:
  # Patrimonio neto de `$100,000.00` por debajo de un capital de `$120,000.00`: el beneficio
  # disponible tras la reserva legal (`$90,000.00`) se destina a las pérdidas anteriores, hasta
  # donde estas alcanzan (`$30,000.00`). La holgura es nula, así que no hay reparto.
  definition result.profit_of_the_year equals $100,000.00
  definition result.freely_disposable_reserves equals $0.00
  definition result.legal_reserve_endowment equals $10,000.00
  definition result.net_assets equals $100,000.00
  definition result.share_capital equals $120,000.00
  definition result.prior_years_losses equals $30,000.00
  definition result.profit_directly_recognised_in_net_assets equals $0.00
  assertion result.profit_applied_to_prior_years_losses = $30,000.00
  assertion result.distributable_profit = $0.00
  assertion result.net_assets_after_distribution = $100,000.00

#[test]
declaration scope Test_Lsc_Dividend_Limit_Perdidas_Anteriores_Mayores_Que_El_Beneficio:
  output result scope Lsc_dividend_distribution.LscDividendDistributionLimit

scope Test_Lsc_Dividend_Limit_Perdidas_Anteriores_Mayores_Que_El_Beneficio:
  # Las pérdidas (`$60,000.00`) superan el beneficio disponible (`$45,000.00`): se compensa el
  # beneficio entero y no se imputa más pérdida de la que hay beneficio.
  definition result.profit_of_the_year equals $50,000.00
  definition result.freely_disposable_reserves equals $0.00
  definition result.legal_reserve_endowment equals $5,000.00
  definition result.net_assets equals $100,000.00
  definition result.share_capital equals $120,000.00
  definition result.prior_years_losses equals $60,000.00
  definition result.profit_directly_recognised_in_net_assets equals $0.00
  assertion result.profit_applied_to_prior_years_losses = $45,000.00
  assertion result.distributable_profit = $0.00
  assertion result.net_assets_after_distribution = $100,000.00

#[test]
declaration scope Test_Lsc_Dividend_Limit_Perdidas_Anteriores_Con_Patrimonio_Sobre_El_Capital:
  output result scope Lsc_dividend_distribution.LscDividendDistributionLimit

scope Test_Lsc_Dividend_Limit_Perdidas_Anteriores_Con_Patrimonio_Sobre_El_Capital:
  # Hay pérdidas anteriores, pero el patrimonio neto supera el capital: el párrafo segundo no
  # procede y no se destina nada a compensarlas.
  definition result.profit_of_the_year equals $100,000.00
  definition result.freely_disposable_reserves equals $0.00
  definition result.legal_reserve_endowment equals $10,000.00
  definition result.net_assets equals $120,000.01
  definition result.share_capital equals $120,000.00
  definition result.prior_years_losses equals $30,000.00
  definition result.profit_directly_recognised_in_net_assets equals $0.00
  assertion result.profit_applied_to_prior_years_losses = $0.00
  assertion result.distributable_profit = $0.01
  assertion result.net_assets_after_distribution = $120,000.00

#[test]
declaration scope Test_Lsc_Dividend_Limit_Perdidas_Anteriores_Negativas:
  output result scope Lsc_dividend_distribution.LscDividendDistributionLimit

scope Test_Lsc_Dividend_Limit_Perdidas_Anteriores_Negativas:
  # Unas «pérdidas» de signo negativo son un dato fuera de dominio: se acotan en `$0` y no hay
  # nada que compensar (ADR 003 §4.1).
  definition result.profit_of_the_year equals $100,000.00
  definition result.freely_disposable_reserves equals $0.00
  definition result.legal_reserve_endowment equals $0.00
  definition result.net_assets equals $100,000.00
  definition result.share_capital equals $120,000.00
  definition result.prior_years_losses equals -$20,000.00
  definition result.profit_directly_recognised_in_net_assets equals $0.00
  assertion result.profit_applied_to_prior_years_losses = $0.00
  assertion result.distributable_profit = $0.00
```

### 1.6 Beneficio del ejercicio negativo

```catala

#[test]
declaration scope Test_Lsc_Dividend_Limit_Beneficio_Negativo:
  output result scope Lsc_dividend_distribution.LscDividendDistributionLimit

scope Test_Lsc_Dividend_Limit_Beneficio_Negativo:
  # El resultado del ejercicio es una pérdida de `$25,000.00` y las reservas de libre disposición
  # son `$10,000.00`: la base (`-$15,000.00`) conserva su signo y el máximo distribuible se acota
  # en `$0.00` (`ADR 030 §0.3`, regla 2).
  definition result.profit_of_the_year equals -$25,000.00
  definition result.freely_disposable_reserves equals $10,000.00
  definition result.legal_reserve_endowment equals $0.00
  definition result.net_assets equals $130,000.00
  definition result.share_capital equals $120,000.00
  definition result.prior_years_losses equals $0.00
  definition result.profit_directly_recognised_in_net_assets equals $0.00
  assertion result.distributable_profit = $0.00
  assertion result.net_assets_after_distribution = $130,000.00

#[test]
declaration scope Test_Lsc_Dividend_Limit_Dotacion_Reserva_Legal_Mayor_Que_El_Beneficio:
  output result scope Lsc_dividend_distribution.LscDividendDistributionLimit

scope Test_Lsc_Dividend_Limit_Dotacion_Reserva_Legal_Mayor_Que_El_Beneficio:
  # La atención del art. 274.1 (`$80,000.00`) cubre el beneficio entero (`$50,000.00`) y las
  # reservas de libre disposición (`$20,000.00`) quedan como único fondo repartible.
  definition result.profit_of_the_year equals $50,000.00
  definition result.freely_disposable_reserves equals $20,000.00
  definition result.legal_reserve_endowment equals $80,000.00
  definition result.net_assets equals $500,000.00
  definition result.share_capital equals $120,000.00
  definition result.prior_years_losses equals $0.00
  definition result.profit_directly_recognised_in_net_assets equals $0.00
  assertion result.distributable_profit = $0.00
  assertion result.net_assets_after_distribution = $500,000.00
```

### 1.7 La pérdida del ejercicio resta de la base (ADR 030 §2.2)

La pérdida del ejercicio se aplica al resultado del art. 273.1 y resta de la base: `$80,000.00` de
reservas de libre disposición menos `$50,000.00` de resultado negativo dan `$30,000.00`, y no
`$80,000.00`. Solo el total se acota en `$0`.

```catala

#[test]
declaration scope Test_Lsc_Dividend_Limit_Perdida_Del_Ejercicio_Resta:
  output result scope Lsc_dividend_distribution.LscDividendDistributionLimit

scope Test_Lsc_Dividend_Limit_Perdida_Del_Ejercicio_Resta:
  definition result.profit_of_the_year equals -$50,000.00
  definition result.freely_disposable_reserves equals $80,000.00
  definition result.legal_reserve_endowment equals $0.00
  definition result.net_assets equals $200,000.00
  definition result.share_capital equals $120,000.00
  definition result.prior_years_losses equals $0.00
  definition result.profit_directly_recognised_in_net_assets equals $0.00
  assertion result.distributable_profit = $30,000.00
  assertion result.net_assets_after_distribution = $170,000.00

#[test]
declaration scope Test_Lsc_Dividend_Limit_Perdida_Del_Ejercicio_Absorbe_Las_Reservas:
  # La pérdida (`-$80,000.00`) se come las reservas de libre disposición (`$70,000.00`): la base
  # es `-$10,000.00` y el reparto admisible, `$0.00`.
  output result scope Lsc_dividend_distribution.LscDividendDistributionLimit

scope Test_Lsc_Dividend_Limit_Perdida_Del_Ejercicio_Absorbe_Las_Reservas:
  definition result.profit_of_the_year equals -$80,000.00
  definition result.freely_disposable_reserves equals $70,000.00
  definition result.legal_reserve_endowment equals $0.00
  definition result.net_assets equals $200,000.00
  definition result.share_capital equals $120,000.00
  definition result.prior_years_losses equals $0.00
  definition result.profit_directly_recognised_in_net_assets equals $0.00
  assertion result.distributable_profit = $0.00
  assertion result.net_assets_after_distribution = $200,000.00
```

## 2. Art. 273.3 — reservas disponibles frente a los gastos de investigación y desarrollo

La reserva disponible exigida es el saldo de gastos de investigación y desarrollo del activo —el
importe que las reservas deben alcanzar, no el déficit frente a él (ADR 030 §2.3)— y la prohibición
de distribuir cede cuando las reservas disponibles son, como mínimo, iguales a ese importe.

```catala

#[test]
declaration scope Test_Lsc_Research_And_Development_Ambos_Cero:
  output result scope Lsc_dividend_distribution.LscResearchAndDevelopmentDistributionLimit

scope Test_Lsc_Research_And_Development_Ambos_Cero:
  definition result.research_and_development_assets equals $0.00
  definition result.available_reserves equals $0.00
  assertion result.available_reserves_required = $0.00
  assertion result.distribution_permitted = true

#[test]
declaration scope Test_Lsc_Research_And_Development_Gastos_Un_Centimo:
  output result scope Lsc_dividend_distribution.LscResearchAndDevelopmentDistributionLimit

scope Test_Lsc_Research_And_Development_Gastos_Un_Centimo:
  definition result.research_and_development_assets equals $0.01
  definition result.available_reserves equals $0.00
  assertion result.available_reserves_required = $0.01
  assertion result.distribution_permitted = false

#[test]
declaration scope Test_Lsc_Research_And_Development_Reservas_Iguales:
  output result scope Lsc_dividend_distribution.LscResearchAndDevelopmentDistributionLimit

scope Test_Lsc_Research_And_Development_Reservas_Iguales:
  definition result.research_and_development_assets equals $0.01
  definition result.available_reserves equals $0.01
  assertion result.available_reserves_required = $0.01
  assertion result.distribution_permitted = true

#[test]
declaration scope Test_Lsc_Research_And_Development_Reservas_Un_Centimo_Mas:
  output result scope Lsc_dividend_distribution.LscResearchAndDevelopmentDistributionLimit

scope Test_Lsc_Research_And_Development_Reservas_Un_Centimo_Mas:
  definition result.research_and_development_assets equals $0.01
  definition result.available_reserves equals $0.02
  assertion result.available_reserves_required = $0.01
  assertion result.distribution_permitted = true

#[test]
declaration scope Test_Lsc_Research_And_Development_Reservas_Insuficientes:
  output result scope Lsc_dividend_distribution.LscResearchAndDevelopmentDistributionLimit

scope Test_Lsc_Research_And_Development_Reservas_Insuficientes:
  definition result.research_and_development_assets equals $500,000.00
  definition result.available_reserves equals $499,999.99
  assertion result.available_reserves_required = $500,000.00
  assertion result.distribution_permitted = false

#[test]
declaration scope Test_Lsc_Research_And_Development_Reservas_Suficientes:
  output result scope Lsc_dividend_distribution.LscResearchAndDevelopmentDistributionLimit

scope Test_Lsc_Research_And_Development_Reservas_Suficientes:
  definition result.research_and_development_assets equals $500,000.00
  definition result.available_reserves equals $500,000.00
  assertion result.available_reserves_required = $500,000.00
  assertion result.distribution_permitted = true

#[test]
declaration scope Test_Lsc_Research_And_Development_Reservas_Un_Centimo_De_Mas:
  output result scope Lsc_dividend_distribution.LscResearchAndDevelopmentDistributionLimit

scope Test_Lsc_Research_And_Development_Reservas_Un_Centimo_De_Mas:
  definition result.research_and_development_assets equals $500,000.00
  definition result.available_reserves equals $500,000.01
  assertion result.available_reserves_required = $500,000.00
  assertion result.distribution_permitted = true

#[test]
declaration scope Test_Lsc_Research_And_Development_Gastos_Negativos:
  output result scope Lsc_dividend_distribution.LscResearchAndDevelopmentDistributionLimit

scope Test_Lsc_Research_And_Development_Gastos_Negativos:
  # Un saldo negativo de gastos de investigación y desarrollo conserva su signo: el importe exigido
  # es `-$10,000.00` y la prohibición de distribuir no añade nada (ADR 023 §2 y ADR 030 §2.3).
  definition result.research_and_development_assets equals -$10,000.00
  definition result.available_reserves equals $0.00
  assertion result.available_reserves_required = -$10,000.00
  assertion result.distribution_permitted = true
```

## 3. Art. 275 — prorrata de la distribución

### 3.1 Sociedad de responsabilidad limitada: participación en el capital social

```catala

#[test]
declaration scope Test_Lsc_Dividend_Distribution_Sociedad_Limitada_Participacion_Cero:
  output result scope Lsc_dividend_distribution.LscDividendDistribution

scope Test_Lsc_Dividend_Distribution_Sociedad_Limitada_Participacion_Cero:
  # Participación del `0 %`: no hay dividendo aunque el capital desembolsado sea otro, porque en
  # la sociedad limitada manda la participación en el capital social (art. 275.1).
  definition result.distributed_amount equals $10,000.00
  definition result.is_limited_liability_company equals true
  definition result.partner_share_in_share_capital equals 0.0
  definition result.partner_paid_in_share equals 0.5
  assertion result.partner_dividend = $0.00

#[test]
declaration scope Test_Lsc_Dividend_Distribution_Sociedad_Limitada_Participacion_Un_Por_Ciento:
  output result scope Lsc_dividend_distribution.LscDividendDistribution

scope Test_Lsc_Dividend_Distribution_Sociedad_Limitada_Participacion_Un_Por_Ciento:
  definition result.distributed_amount equals $10,000.00
  definition result.is_limited_liability_company equals true
  definition result.partner_share_in_share_capital equals 0.01
  definition result.partner_paid_in_share equals 0.5
  assertion result.partner_dividend = $100.00

#[test]
declaration scope Test_Lsc_Dividend_Distribution_Sociedad_Limitada_Participacion_Total:
  output result scope Lsc_dividend_distribution.LscDividendDistribution

scope Test_Lsc_Dividend_Distribution_Sociedad_Limitada_Participacion_Total:
  # Socio único: el `100 %` del capital social se lleva el importe entero.
  definition result.distributed_amount equals $10,000.00
  definition result.is_limited_liability_company equals true
  definition result.partner_share_in_share_capital equals 1.0
  definition result.partner_paid_in_share equals 0.0
  assertion result.partner_dividend = $10,000.00

#[test]
declaration scope Test_Lsc_Dividend_Distribution_Sociedad_Limitada_Participacion_Noventa_Y_Nueve:
  output result scope Lsc_dividend_distribution.LscDividendDistribution

scope Test_Lsc_Dividend_Distribution_Sociedad_Limitada_Participacion_Noventa_Y_Nueve:
  definition result.distributed_amount equals $10,000.00
  definition result.is_limited_liability_company equals true
  definition result.partner_share_in_share_capital equals 0.99
  definition result.partner_paid_in_share equals 0.0
  assertion result.partner_dividend = $9,900.00

#[test]
declaration scope Test_Lsc_Dividend_Distribution_Participacion_Por_Encima_Del_Total:
  output result scope Lsc_dividend_distribution.LscDividendDistribution

scope Test_Lsc_Dividend_Distribution_Participacion_Por_Encima_Del_Total:
  # Una participación del `101 %` es un dato fuera de dominio: se acota en `1.0` (ADR 003 §3.e.2).
  definition result.distributed_amount equals $10,000.00
  definition result.is_limited_liability_company equals true
  definition result.partner_share_in_share_capital equals 1.01
  definition result.partner_paid_in_share equals 0.0
  assertion result.partner_dividend = $10,000.00

#[test]
declaration scope Test_Lsc_Dividend_Distribution_Participacion_Negativa:
  output result scope Lsc_dividend_distribution.LscDividendDistribution

scope Test_Lsc_Dividend_Distribution_Participacion_Negativa:
  # Una participación negativa se acota en `0.0`: el socio no recibe un dividendo de signo
  # contrario (ADR 003 §3.e.2).
  definition result.distributed_amount equals $10,000.00
  definition result.is_limited_liability_company equals true
  definition result.partner_share_in_share_capital equals -0.5
  definition result.partner_paid_in_share equals 0.5
  assertion result.partner_dividend = $0.00
```

### 3.2 Sociedad anónima: capital desembolsado

```catala

#[test]
declaration scope Test_Lsc_Dividend_Distribution_Sociedad_Anonima_Capital_Desembolsado:
  output result scope Lsc_dividend_distribution.LscDividendDistribution

scope Test_Lsc_Dividend_Distribution_Sociedad_Anonima_Capital_Desembolsado:
  # En la anónima manda el capital desembolsado (art. 275.2), no la participación en el capital
  # social: el `75 %` desembolsado reparte `$7,500.00` aunque la participación sea del `25 %`.
  definition result.distributed_amount equals $10,000.00
  definition result.is_limited_liability_company equals false
  definition result.partner_share_in_share_capital equals 0.25
  definition result.partner_paid_in_share equals 0.75
  assertion result.partner_dividend = $7,500.00

#[test]
declaration scope Test_Lsc_Dividend_Distribution_Sociedad_Anonima_Sin_Desembolso:
  output result scope Lsc_dividend_distribution.LscDividendDistribution

scope Test_Lsc_Dividend_Distribution_Sociedad_Anonima_Sin_Desembolso:
  definition result.distributed_amount equals $10,000.00
  definition result.is_limited_liability_company equals false
  definition result.partner_share_in_share_capital equals 0.5
  definition result.partner_paid_in_share equals 0.0
  assertion result.partner_dividend = $0.00

#[test]
declaration scope Test_Lsc_Dividend_Distribution_Sociedad_Anonima_Desembolso_Total:
  output result scope Lsc_dividend_distribution.LscDividendDistribution

scope Test_Lsc_Dividend_Distribution_Sociedad_Anonima_Desembolso_Total:
  definition result.distributed_amount equals $10,000.00
  definition result.is_limited_liability_company equals false
  definition result.partner_share_in_share_capital equals 0.0
  definition result.partner_paid_in_share equals 1.0
  assertion result.partner_dividend = $10,000.00
```

### 3.3 Un solo redondeo al céntimo

```catala

#[test]
declaration scope Test_Lsc_Dividend_Distribution_Redondeo_Medio_Centimo:
  output result scope Lsc_dividend_distribution.LscDividendDistribution

scope Test_Lsc_Dividend_Distribution_Redondeo_Medio_Centimo:
  # `$0.01 × 0.5 = $0.005`: un único producto y un solo redondeo al céntimo más próximo, que
  # sube (ADR 003 §3.d).
  definition result.distributed_amount equals $0.01
  definition result.is_limited_liability_company equals false
  definition result.partner_share_in_share_capital equals 0.0
  definition result.partner_paid_in_share equals 0.5
  assertion result.partner_dividend = $0.01

#[test]
declaration scope Test_Lsc_Dividend_Distribution_Redondeo_Quince_Milesimas:
  output result scope Lsc_dividend_distribution.LscDividendDistribution

scope Test_Lsc_Dividend_Distribution_Redondeo_Quince_Milesimas:
  # `$0.03 × 0.5 = $0.015`: también sube a `$0.02`.
  definition result.distributed_amount equals $0.03
  definition result.is_limited_liability_company equals false
  definition result.partner_share_in_share_capital equals 0.0
  definition result.partner_paid_in_share equals 0.5
  assertion result.partner_dividend = $0.02

#[test]
declaration scope Test_Lsc_Dividend_Distribution_Redondeo_Participacion_Tercera_Parte:
  output result scope Lsc_dividend_distribution.LscDividendDistribution

scope Test_Lsc_Dividend_Distribution_Redondeo_Participacion_Tercera_Parte:
  # `$1,000.00 × 0.3333 = $333.30` exacto: el coeficiente se arrastra en `decimal` y no se
  # redondea antes del producto.
  definition result.distributed_amount equals $1,000.00
  definition result.is_limited_liability_company equals true
  definition result.partner_share_in_share_capital equals 0.3333
  definition result.partner_paid_in_share equals 0.0
  assertion result.partner_dividend = $333.30
```

### 3.4 Reparto nulo y reparto negativo

```catala

#[test]
declaration scope Test_Lsc_Dividend_Distribution_Importe_Cero:
  output result scope Lsc_dividend_distribution.LscDividendDistribution

scope Test_Lsc_Dividend_Distribution_Importe_Cero:
  definition result.distributed_amount equals $0.00
  definition result.is_limited_liability_company equals true
  definition result.partner_share_in_share_capital equals 0.5
  definition result.partner_paid_in_share equals 0.0
  assertion result.partner_dividend = $0.00

#[test]
declaration scope Test_Lsc_Dividend_Distribution_Importe_Un_Centimo:
  output result scope Lsc_dividend_distribution.LscDividendDistribution

scope Test_Lsc_Dividend_Distribution_Importe_Un_Centimo:
  definition result.distributed_amount equals $0.01
  definition result.is_limited_liability_company equals true
  definition result.partner_share_in_share_capital equals 1.0
  definition result.partner_paid_in_share equals 0.0
  assertion result.partner_dividend = $0.01

#[test]
declaration scope Test_Lsc_Dividend_Distribution_Importe_Negativo:
  output result scope Lsc_dividend_distribution.LscDividendDistribution

scope Test_Lsc_Dividend_Distribution_Importe_Negativo:
  # El importe acordado conserva su signo: un acuerdo de reparto negativo se traslada al socio con
  # su signo y la prorrata no lo invierte (ADR 023 §2).
  definition result.distributed_amount equals -$1,000.00
  definition result.is_limited_liability_company equals false
  definition result.partner_share_in_share_capital equals 0.0
  definition result.partner_paid_in_share equals 0.25
  assertion result.partner_dividend = -$250.00
```
