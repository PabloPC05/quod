> Module Lsc_dividend_distribution
> Using Fiscal_types

# W4-LSC-03 — Límites al reparto de dividendos y prorrata de la distribución

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/lsc.json`, ticket `W4-LSC-03`; artículos: LSC 273, LSC 275). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `ba3a5afc3f09a85cf92c7152e963611119da286ebd4806ba451f3a307099d5d1`) al implementar el bloque `catala`.

```catala-metadata
declaration scope LscDividendDistributionLimit:
  # Art. 273.2: sólo podrán repartirse dividendos con cargo al beneficio del ejercicio o a
  # reservas de libre disposición si el valor del patrimonio neto no es, ni resulta ser a
  # consecuencia del reparto, inferior al capital social; los beneficios imputados directamente
  # al patrimonio neto no son distribuibles y las pérdidas de ejercicios anteriores se
  # compensan con cargo al beneficio. El art. 274.1 entra en «las atenciones previstas por la
  # ley» que hay que cubrir antes de repartir. Cada sumando de la base —beneficio del ejercicio y
  # reservas de libre disposición— conserva su signo y el suelo `$0` recae sobre el total y sobre
  # la salida; la holgura del patrimonio neto es el menor de `patrimonio neto − capital` y
  # `patrimonio neto − beneficios imputados − capital` (ADR 030 §2.2 y §2.4).
  input profit_of_the_year content money
  input freely_disposable_reserves content money
  input legal_reserve_endowment content money
  input net_assets content money
  input share_capital content money
  input prior_years_losses content money
  input profit_directly_recognised_in_net_assets content money
  internal profit_after_legal_reserve content money
  internal distributable_reserves_and_profit content money
  internal net_assets_room_for_distribution content money
  output distributable_profit content money
  output profit_applied_to_prior_years_losses content money
  output net_assets_after_distribution content money

declaration scope LscResearchAndDevelopmentDistributionLimit:
  # Art. 273.3: se prohíbe toda distribución de beneficios a menos que el importe de las
  # reservas disponibles sea, como mínimo, igual al importe de los gastos de investigación y
  # desarrollo que figuren en el activo del balance. `available_reserves_required` es el importe
  # que las reservas deben alcanzar —ese saldo, con su signo—, no el déficit (ADR 030 §2.3).
  input research_and_development_assets content money
  input available_reserves content money
  output available_reserves_required content money
  output distribution_permitted content boolean

declaration scope LscDividendDistribution:
  # Art. 275.1 y 275.2: en la sociedad de responsabilidad limitada la distribución se hace en
  # proporción a la participación en el capital social y en la anónima en proporción al capital
  # desembolsado.
  input distributed_amount content money
  input is_limited_liability_company content boolean
  input partner_share_in_share_capital content decimal
  input partner_paid_in_share content decimal
  internal partner_share content decimal
  output partner_dividend content money
```
