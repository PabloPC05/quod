> Module Ip_shares_valuation

# W5-IP-10 — Valores representativos de la participación en fondos propios: cotizados y no cotizados, IIC y cooperativas

Fuente fijada: `sources/ip_19_1991/2026/BOE-A-1991-14392.md` (IP_19_1991, ejercicio 2026).

Uno. Las acciones y participaciones en el capital social o fondos propios de cualesquiera entidades jurídicas negociadas en mercados organizados, salvo las correspondientes a Instituciones de Inversión Colectiva, se computarán según su valor de negociación media del cuarto trimestre de cada año.

A estos efectos, por el Ministerio de Economía y Hacienda se publicará anualmente la relación de los valores que se negocien en mercados organizados, con su cotización media correspondiente al cuarto trimestre del año.

Dos. Cuando se trate de suscripción de nuevas acciones no admitidas todavía a cotización oficial, emitidas por entidades jurídicas que coticen en mercados organizados, se tomará como valor de estas acciones el de la última negociación de los títulos antiguos dentro del período de suscripción.

Tres. En los supuestos de ampliaciones de capital pendientes de desembolso, la valoración de las acciones se hará de acuerdo con las normas anteriores, como si estuviesen totalmente desembolsadas, incluyendo la parte pendiente de desembolso como deuda del sujeto pasivo.

Uno. Tratándose de acciones y participaciones distintas de aquellas a que se refiere el artículo anterior, la valoración de las mismas se realizará por el valor teórico resultante del último balance aprobado, siempre que éste, bien de manera obligatoria o voluntaria, haya sido sometido a revisión y verificación y el informe de auditoría resultara favorable.

En el caso de que el balance no haya sido auditado o el informe de auditoría no resultase favorable, la valoración se realizará por el mayor valor de los tres siguientes: el valor nominal, el valor teórico resultante del último balance aprobado o el que resulte de capitalizar al tipo del 20 por 100 el promedio de los beneficios de los tres ejercicios sociales cerrados con anterioridad a la fecha del devengo del Impuesto.

A este último efecto, se computarán como beneficios los dividendos distribuidos y las asignaciones a reservas, excluidas las de regularización o de actualización de balances.

Dos. Las acciones y participaciones en el capital social o en el fondo patrimonial de las Instituciones de Inversión Colectiva se computarán por el valor liquidativo en la fecha del devengo del impuesto, valorando los activos incluidos en balance de acuerdo con las normas que se recogen en su legislación específica y siendo deducibles las obligaciones con terceros.

Dos. Las acciones y participaciones en el capital social o en el fondo patrimonial de las Instituciones de Inversión Colectiva se computarán por el valor liquidativo en la fecha del devengo del impuesto, valorando los activos incluidos en balance de acuerdo con las normas que se recogen en su legislación específica y siendo deducibles las obligaciones con terceros.

Tres. La valoración de las participaciones de los socios o asociados, en el capital social de las cooperativas se determinará en función del importe total de las aportaciones sociales desembolsadas, obligatorias o voluntarias, resultante del último balance aprobado, con deducción, en su caso, de las pérdidas sociales no reintegradas.

Cuatro. A los efectos previstos en este artículo, las entidades deberán suministrar a los socios, asociados o partícipes certificados con las valoraciones correspondientes.

```catala-metadata
# Arts. 15 y 16 de la Ley 19/1991: valoración de los valores representativos de la participación en
# fondos propios de cualquier tipo de entidad, negociados en mercados organizados (art. 15) y no
# negociados (art. 16), con las reglas propias de las Instituciones de Inversión Colectiva y de las
# cooperativas.
declaration scope IpListedSharesValue:
  # Art. 15.1 LIP: «se computarán según su valor de negociación media del cuarto trimestre de cada
  # año».
  input fourth_quarter_average_market_price content money
  # Art. 15.2 LIP: «Cuando se trate de suscripción de nuevas acciones no admitidas todavía a
  # cotización oficial [...] se tomará como valor de estas acciones el de la última negociación de
  # los títulos antiguos dentro del período de suscripción».
  input new_shares_not_yet_listed content boolean
  input old_shares_last_trade_price content money
  # Art. 15.3 LIP: en las ampliaciones pendientes de desembolso «se incluirá la parte pendiente de
  # desembolso como deuda del sujeto pasivo».
  input part_pending_payment_value content money
  output listed_shares_value content money
  output pending_payment_debt_value content money

declaration scope IpUnlistedSharesValue:
  # Art. 16.uno, párr. 1 LIP: «por el valor teórico resultante del último balance aprobado, siempre
  # que éste [...] haya sido sometido a revisión y verificación y el informe de auditoría resultara
  # favorable».
  input theoretical_value_last_balance content money
  input balance_audited_with_favourable_report content boolean
  # Art. 16.uno, párr. 2 LIP: «la valoración se realizará por el mayor valor de los tres
  # siguientes: el valor nominal, el valor teórico resultante del último balance aprobado o el que
  # resulte de capitalizar al tipo del 20 por 100 el promedio de los beneficios de los tres
  # ejercicios sociales cerrados con anterioridad a la fecha del devengo».
  input nominal_value content money
  input three_year_average_profit content money
  # Art. 16.dos LIP: las Instituciones de Inversión Colectiva «se computarán por el valor
  # liquidativo en la fecha del devengo del impuesto».
  input entity_is_collective_investment_institution content boolean
  input liquidation_value_at_accrual content money
  # Art. 16.tres LIP: cooperativas, por las aportaciones desembolsadas del último balance con
  # deducción de las pérdidas sociales no reintegradas.
  input entity_is_cooperative content boolean
  input paid_in_cooperative_contributions_value content money
  input unpaid_losses_value content money
  output unlisted_shares_value content money
  output capitalized_value content money
```

```catala
scope IpListedSharesValue:
  label listed_shares_market_value_art_15
  definition listed_shares_value equals fourth_quarter_average_market_price
  exception listed_shares_market_value_art_15
  definition listed_shares_value
  under condition new_shares_not_yet_listed
  consequence equals old_shares_last_trade_price
  definition pending_payment_debt_value equals part_pending_payment_value

scope IpUnlistedSharesValue:
  definition capitalized_value equals money of ((decimal of three_year_average_profit) * 5.0)
  label unlisted_shares_standard_valuation_art_16
  definition unlisted_shares_value equals theoretical_value_last_balance
  exception unlisted_shares_standard_valuation_art_16
  definition unlisted_shares_value
  under condition true
  consequence equals
    if entity_is_cooperative
    then paid_in_cooperative_contributions_value - unpaid_losses_value
    else if entity_is_collective_investment_institution
    then liquidation_value_at_accrual
    else if balance_audited_with_favourable_report
    then theoretical_value_last_balance
    else Money.max of nominal_value, Money.max of theoretical_value_last_balance, capitalized_value
```
