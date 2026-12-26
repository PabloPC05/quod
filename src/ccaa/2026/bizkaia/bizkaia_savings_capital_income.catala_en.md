> Module Bizkaia_savings_capital_income
> Using Fiscal_types

# W2-BI-08 — Capital mobiliario, arts. 38 y 39

Texto literal de `sources/ccaa/2026/bizkaia/NF-13-2013.md`, consolidada a 1 de enero de 2026.

```catala-metadata
declaration enumeration BizkaiaMovableCapitalIncomeKind:
  -- OrdinaryMovableCapitalIncome
  -- SubleaseIncome
  -- IrregularMovableCapitalIncome

declaration structure BizkaiaMovableCapitalIncomeItem:
  data kind content BizkaiaMovableCapitalIncomeKind
  data gross_amount content money
  # Art. 39.2: solo deducibles en los rendimientos del art. 37 a) a d).
  data necessary_expenses content money
  data deterioration content money
  # Art. 39.2, párrafo segundo: arrendamiento satisfecho por el subarrendador, en la parte
  # proporcional al elemento subarrendado.
  data head_lease_expense content money
  data generation_period_years content integer
  data notoriously_irregular content boolean
  data periodic_or_recurring content boolean

declaration scope BizkaiaMovableCapitalIncome:
  input movable_capital_items content list of BizkaiaMovableCapitalIncomeItem
  internal irregular_movable_capital_share content decimal
  # Art. 38 y 39: el único importe que llega a la base imponible es este, ya integrado —el neto de
  # los apartados 1 y 2 y, después, los porcentajes del apartado 3: el 60 por 100 si el período de
  # generación es superior a dos años y el rendimiento no se obtiene de forma periódica ni
  # recurrente, y el 50 por 100 si ese período es superior a cinco años o el rendimiento se califica
  # reglamentariamente como notoriamente irregular, en ambos casos dentro de la misma hipótesis—.
  # La cuantía integrada a porcentajes inferiores al 100 por 100 no supera 300.000 euros anuales, se
  # ordena por los porcentajes más reducidos y el exceso se integra al 100 por 100.
  output net_movable_capital_income content money
  # Art. 39.2, párrafo tercero: el 30 por 100 de la diferencia del subarrendamiento minora el
  # rendimiento neto y se publica también aparte.
  output movable_capital_bonification content money
```

## Artículo 38. Rendimientos íntegros del capital mobiliario.

El rendimiento íntegro del capital mobiliario estará constituido, con carácter general, por la totalidad de los rendimientos definidos en los artículos anteriores de esta Sección.

## Artículo 39. Rendimiento neto.

1. El rendimiento neto del capital mobiliario coincidirá con la suma de los rendimientos íntegros, excepto lo dispuesto en el apartado siguiente de este artículo.

2. Cuando se trate de rendimientos derivados de la prestación de asistencia técnica, del arrendamiento de bienes muebles, negocios o minas o de subarrendamientos, para la obtención del rendimiento neto serán deducibles de los rendimientos íntegros los gastos necesarios para su obtención y, en su caso, el importe del deterioro sufrido por los bienes o derechos de que los ingresos procedan.

En ningún caso, la suma de los gastos deducibles podrá dar lugar para cada rendimiento definido en el artículo 37 anterior, a un rendimiento neto negativo.

No obstante lo dispuesto en el primer párrafo de este apartado, cuando se trate de rendimientos procedentes del subarrendamiento sobre las viviendas a que se refiere el artículo 2 de la Ley 29/1994, de 24 de noviembre, de Arrendamientos Urbanos, para la obtención del rendimiento neto, exclusivamente, serán deducibles las cantidades satisfechas por el subarrendador en concepto de arrendamiento en la parte proporcional al elemento subarrendado y adicionalmente se aplicará una bonificación del 30 por 100 sobre la diferencia entre los rendimientos íntegros obtenidos por cada inmueble subarrendado y el importe computado como gasto deducible.

3. No obstante, cuando el rendimiento neto procedente de los rendimientos previstos en las letras a), b), c) y d) del artículo 37, de esta Norma Foral tenga un período de generación superior a dos años y no se obtenga de forma periódica o recurrente, se integrará en un 60 por 100. Este porcentaje de integración será del 50 por 100 en el supuesto de que el período de generación sea superior a cinco años, así como cuando se califiquen reglamentariamente como obtenidos de forma notoriamente irregular en el tiempo.

El cómputo del período de generación en el caso de que estos rendimientos se cobren de forma fraccionada, deberá tener en cuenta el número de años de fraccionamiento, en los términos que reglamentariamente se establezcan.

La cuantía de los rendimientos a que se refiere este apartado, sobre la que se aplicarán los porcentajes de integración, no podrá superar el importe de 300.000 euros anuales. El exceso sobre el citado importe se integrará al 100 por 100.

Cuando se hayan percibido rendimientos a los que sean de aplicación distintos porcentajes de integración inferiores al 100 por 100, a los efectos de computar el límite de 300.000 euros previsto en el párrafo anterior, se considerarán en primer lugar aquéllos a los que correspondan los porcentajes de integración más reducidos.

```catala
scope BizkaiaMovableCapitalIncome:
  definition irregular_movable_capital_share equals
    Decimal.min of 300000.00,
      (Decimal.sum of (map each item among movable_capital_items to
        if item.kind = IrregularMovableCapitalIncome
           and item.generation_period_years > 2
           and item.periodic_or_recurring = false
        then decimal of (Money.max of $0,
          (item.gross_amount - item.necessary_expenses - item.deterioration))
        else 0.00))

  definition movable_capital_bonification equals
    Money.sum of (map each item among movable_capital_items to
      if item.kind = SubleaseIncome
      then 30% * (Money.max of $0, (item.gross_amount - item.head_lease_expense))
      else $0)

  definition net_movable_capital_income equals
    Money.sum of (map each item among movable_capital_items to
      let net_base equals match item.kind with pattern
        -- OrdinaryMovableCapitalIncome: item.gross_amount
        -- IrregularMovableCapitalIncome: Money.max of $0,
          (item.gross_amount - item.necessary_expenses - item.deterioration)
        -- SubleaseIncome: Money.max of $0,
          (item.gross_amount - item.head_lease_expense -
            (30% * (Money.max of $0, (item.gross_amount - item.head_lease_expense)))) in
      if item.kind = IrregularMovableCapitalIncome
         and item.generation_period_years > 2
         and item.periodic_or_recurring = false
      then
        let qualifies_50 equals item.generation_period_years > 5 or item.notoriously_irregular in
        let total_50 equals Decimal.sum of (map each candidate among movable_capital_items to
          if candidate.kind = IrregularMovableCapitalIncome
             and candidate.generation_period_years > 2 and candidate.periodic_or_recurring = false
             and (candidate.generation_period_years > 5 or candidate.notoriously_irregular)
          then decimal of (Money.max of $0,
            (candidate.gross_amount - candidate.necessary_expenses - candidate.deterioration))
          else 0.00) in
        let total_60 equals Decimal.sum of (map each candidate among movable_capital_items to
          if candidate.kind = IrregularMovableCapitalIncome
             and candidate.generation_period_years > 2 and candidate.generation_period_years <= 5
             and candidate.notoriously_irregular = false and candidate.periodic_or_recurring = false
          then decimal of (Money.max of $0,
            (candidate.gross_amount - candidate.necessary_expenses - candidate.deterioration))
          else 0.00) in
        let share_50 equals if total_50 > 0.00
          then Decimal.min of 1.0, (300000.00 / total_50) else 0.0 in
        let remaining_60 equals Decimal.max of 0.00,
          (irregular_movable_capital_share - (Decimal.min of total_50, irregular_movable_capital_share)) in
        let share_60 equals if total_60 > 0.00
          then Decimal.min of 1.0, (remaining_60 / total_60) else 0.0 in
        let base equals (decimal of net_base) * (if qualifies_50 then share_50 else share_60) in
        let share equals if qualifies_50 then 50% else 60% in
        ($1.00 * ((decimal of net_base) - (base * (100% - share))))
      else net_base)
```
