> Module Lsc_minimum_capital
> Using Fiscal_types

# W4-LSC-01 — Capital social mínimo y reglas del capital inferior a tres mil euros

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/lsc.json`, ticket `W4-LSC-01`; artículos: LSC 4, LSC 5). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `06a25c1a88a3ebca39ec4f8edcca1e21ae57bcf6f42531242ded142df49c8079`) al implementar el bloque `catala`.

```catala-metadata
declaration scope LscMinimumShareCapital:
  # Art. 4.1 y 4.2: el capital social no podrá ser inferior a un euro en la sociedad de
  # responsabilidad limitada ni a sesenta mil euros en la sociedad anónima.
  input is_limited_liability_company content boolean
  output minimum_share_capital content money

declaration scope LscCapitalBelowLegalMinimum:
  # Art. 5: no se autorizan escrituras de constitución ni de modificación del capital que lo
  # dejen por debajo del mínimo legal, salvo que sea consecuencia del cumplimiento de una ley.
  input subscribed_capital content money
  input minimum_share_capital content money
  input consequence_of_legal_compliance content boolean
  output capital_below_legal_minimum content boolean

declaration scope LscSubMinimumCapitalRules:
  # Art. 4.1, párrafo segundo y letras: reglas aplicables mientras el capital de la sociedad de
  # responsabilidad limitada no alcance la cifra de tres mil euros (reserva del veinte por
  # ciento del beneficio hasta que reserva y capital sumen tres mil euros, y responsabilidad
  # solidaria de los socios por la diferencia en caso de liquidación).
  input is_limited_liability_company content boolean
  input share_capital content money
  input profit_of_the_year content money
  input legal_reserve_balance content money
  input equity_insufficient_to_meet_social_obligations content boolean
  internal sub_minimum_capital_threshold content money
  internal rules_apply content boolean
  internal reserve_amount_missing_from_threshold content money
  output sub_minimum_capital_rules_apply content boolean
  output mandatory_reserve_endowment content money
  output partners_solidary_liability_amount content money
```
