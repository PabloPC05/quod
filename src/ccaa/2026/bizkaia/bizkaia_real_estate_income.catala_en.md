> Module Bizkaia_real_estate_income
> Using Fiscal_types

# W2-BI-07 — Capital inmobiliario, arts. 30, 31 y 32

Texto literal copiado de `sources/ccaa/2026/bizkaia/NF-13-2013.md`, norma fijada en
`sources/MANIFEST.json` (consolidada a 1 de enero de 2026). La estructura Catala que sigue
reproduce exactamente la congelación del Planner del ticket W2-BI-07.

```catala-metadata
declaration enumeration BizkaiaRealEstateUse:
  -- HousingNotInProgrammes
  -- HousingUnderUrbanLeaseAct
  -- HousingInPublicProgrammes
  -- HousingInTensionedMarketArea
  -- OtherRealEstate

declaration structure BizkaiaRealEstateItem:
  # Art. 30.1 y 30.2: rendimientos íntegros de cada inmueble; art. 32: gastos deducibles y
  # bonificación del apartado que corresponda. Las subvenciones exentas se restan de la base en los
  # apartados 1 a 5.
  data use content BizkaiaRealEstateUse
  data gross_income content money
  data financing_expenses content money
  data exempt_subsidies content money
  data credit_insurance_premiums content money
  data necessary_expenses content money
  data deterioration content money
  # Art. 30.3: hechos del rendimiento del apartado 6 del art. 32, ya computados por el llamador
  # —período de generación en años, con el fraccionamiento de su párrafo segundo, calificación
  # reglamentaria como notoriamente irregular, periodicidad o recurrencia, y constitución de
  # derechos reales de uso o disfrute—. En los apartados 1 a 5 del art. 32 no operan.
  data generation_period_years content integer
  data notoriously_irregular content boolean
  data periodic_or_recurring content boolean
  data real_right_of_use content boolean

declaration scope BizkaiaRealEstateIncome:
  # Art. 30.3: el rendimiento íntegro de los inmuebles del apartado 6 del art. 32 se obtiene
  # aplicando el 60 por 100 si su período de generación es superior a dos años y no se obtiene de
  # forma periódica o recurrente, y el 50 por 100 si ese período es superior a cinco años o el
  # rendimiento se califica reglamentariamente como notoriamente irregular, en ambos casos dentro
  # de la misma hipótesis; el resto y los rendimientos de la constitución de derechos reales de uso
  # o disfrute se computan al 100 por 100. La cuantía sobre la que se aplican los porcentajes no
  # supera 300.000 euros anuales, se ordena por los porcentajes más reducidos y el exceso se
  # integra al 100 por 100. Arts. 31 y 32: el neto de cada inmueble resta la bonificación y los
  # gastos del apartado y no puede ser negativo.
  input real_estate_items content list of BizkaiaRealEstateItem
  # Art. 30.3, párrafos tercero y cuarto: cuantía de los íntegros del apartado 6 del art. 32 sobre
  # la que se aplican los porcentajes de integración, acotada a 300.000 euros anuales empezando por
  # los porcentajes más reducidos.
  internal irregular_integration_base content decimal
  output net_real_estate_income content money
  output real_estate_bonification content money
```

## Artículo 30. Concepto de rendimientos íntegros del capital inmobiliario.

1. Tendrán la consideración de rendimientos íntegros del capital inmobiliario los procedentes de la cesión de bienes inmuebles rústicos y urbanos o de derechos reales que recaigan sobre los mismos, y comprenderán todos los que se deriven del arrendamiento, subarrendamiento o de la constitución o cesión de derechos o facultades de uso o disfrute sobre los mismos, cualquiera que sea su denominación o naturaleza.

2. Se computará como rendimiento íntegro el importe que por todos los conceptos se reciba del arrendatario, subarrendatario, cesionario o beneficiario de la constitución del derecho o facultad de uso o disfrute, incluido en su caso, el correspondiente a todos aquellos bienes cedidos con el inmueble y excluido el Impuesto sobre el Valor Añadido.

3. No obstante, cuando los rendimientos a que se refiere el apartado 6 del artículo 32 de esta Norma Foral, tengan un período de generación superior a dos años y no se obtengan de forma periódica o recurrente, el rendimiento íntegro se obtendrá por la aplicación del porcentaje de integración del 60 por 100; este porcentaje será del 50 por 100 en el supuesto de que el período de generación sea superior a cinco años o se califiquen reglamentariamente como obtenidos de forma notoriamente irregular en el tiempo.

El cómputo del período de generación, en el caso de que estos rendimientos se cobren de forma fraccionada, deberá tener en cuenta el número de años de fraccionamiento en los términos que reglamentariamente se establezcan.

La cuantía de los rendimientos a que se refiere este apartado, sobre la que se aplicarán los porcentajes de integración, no podrá superar el importe de 300.000 euros anuales. El exceso sobre el citado importe se integrará al 100 por 100.

Cuando se hayan percibido rendimientos a los que sean de aplicación distintos porcentajes de integración inferiores al 100 por 100, a los efectos de computar el límite de 300.000 euros previsto en el párrafo anterior, se considerarán en primer lugar aquéllos a los que correspondan los porcentajes de integración más reducidos.

Los rendimientos derivados de la constitución de derechos reales de uso o disfrute sobre bienes inmuebles se computarán, en todo caso, en el 100 por 100 de su importe.

## Artículo 31. Rendimiento neto.

El rendimiento neto del capital inmobiliario será el resultado de minorar los rendimientos íntegros en los conceptos a que se refiere el artículo siguiente.

## Artículo 32. Gastos deducibles y bonificación.

1. En el supuesto de rendimientos del capital inmobiliario procedentes de viviendas distintas de las referidas en los apartados 2, 3, 4 y 5 siguientes, y siempre que no se ejerza una actividad económica en dichos inmuebles, se aplicará una bonificación del 20 por 100 sobre los rendimientos íntegros obtenidos por cada inmueble.

Asimismo, será deducible, exclusivamente, el importe de los intereses de los capitales ajenos invertidos en la adquisición, rehabilitación o mejora de los bienes, derechos o facultades de uso o disfrute de los que procedan los rendimientos, y demás gastos de financiación. A estos efectos, de las cantidades satisfechas se restará el importe de las subvenciones que el o la contribuyente hubiera, en su caso, recibido para hacer frente al pago de los conceptos mencionados, siempre que resulten exentas en aplicación de la normativa reguladora de este impuesto.

La suma de la bonificación y del gasto deducible no podrá dar lugar, para cada inmueble, a un rendimiento neto negativo.

2. En el supuesto de rendimientos del capital inmobiliario procedentes del arrendamiento de vivienda en los términos del artículo 2 de la Ley 29/1994, de 24 de noviembre, de Arrendamientos Urbanos, se aplicará una bonificación del 30 por 100 sobre los rendimientos íntegros obtenidos por cada inmueble.

Asimismo, será deducible, exclusivamente:

a) El importe de los intereses de los capitales ajenos invertidos en la adquisición, rehabilitación o mejora de los bienes, derechos o facultades de uso o disfrute de los que procedan los rendimientos, y demás gastos de financiación. A estos efectos, de las cantidades satisfechas se restará el importe de las subvenciones que el o la contribuyente hubiera, en su caso, recibido para hacer frente al pago de los conceptos mencionados, siempre que resulten exentas en aplicación de la normativa reguladora de este impuesto.

b) El importe de las primas de seguros de crédito que cubran total o parcialmente el impago de las rentas a las que el o la contribuyente tenga derecho por razón del arrendamiento, con el límite de 300 euros.

La suma de la bonificación y los gastos deducibles no podrá dar lugar, para cada inmueble, a un rendimiento neto negativo.

3. En el supuesto de rendimientos del capital inmobiliario procedentes de los programas del Gobierno Vasco en el marco del Programa de Vivienda Vacía «Bizigune», regulado por el Decreto del Gobierno Vasco 466/2013, de 23 de diciembre, del Programa de Intermediación en el Mercado de Alquiler de Vivienda Libre «ASAP», regulado por el Decreto del Gobierno Vasco 144/2019, de 17 de septiembre, o de otros planes y programas de vivienda autonómicos, forales o municipales similares, se aplicará una bonificación del 70 por ciento sobre los rendimientos íntegros obtenidos por cada inmueble por el arrendamiento o cesión de la vivienda a los citados programas.

Asimismo, será deducible, exclusivamente, el importe de los intereses de los capitales ajenos invertidos en la adquisición, rehabilitación o mejora de los bienes, derechos o facultades de uso o disfrute de los que procedan los rendimientos, y demás gastos de financiación. A estos efectos, de las cantidades satisfechas se restará el importe de las subvenciones que el o la contribuyente hubiera, en su caso, recibido para hacer frente al pago de los conceptos mencionados, siempre que resulten exentas en aplicación de la normativa reguladora de este impuesto.

La suma de la bonificación y los gastos deducibles no podrá dar lugar, para cada inmueble, a un rendimiento neto negativo.

4. En el supuesto de rendimientos de capital inmobiliario procedentes del arrendamiento de vivienda en los términos del artículo 2 de la Ley 29/1994, de 24 de noviembre, de Arrendamientos Urbanos, situada en una zona declarada de mercado residencial tensionado y la renta de alquiler se limite a los importes que se correspondan con los índices de referencia, se aplicará una bonificación del 70 por 100 sobre los rendimientos íntegros obtenidos por cada inmueble.

Asimismo, será deducible, exclusivamente:

a) El importe de los intereses de los capitales ajenos invertidos en la adquisición, rehabilitación o mejora de los bienes, derechos o facultades de uso o disfrute de los que procedan los rendimientos, y demás gastos de financiación. A estos efectos, de las cantidades satisfechas se restará el importe de las subvenciones que el o la contribuyente hubiera, en su caso, recibido para hacer frente al pago de los conceptos mencionados, siempre que resulten exentas en aplicación de la normativa reguladora de este impuesto.

b) El importe de las primas de seguros de crédito que cubran total o parcialmente el impago de las rentas a las que el o la contribuyente tenga derecho por razón del arrendamiento, con el límite de 300 euros.

La suma de la bonificación y del gasto deducible no podrá dar lugar, para cada inmueble, a rendimiento neto negativo.

5. Lo dispuesto en los apartados 3 y 4 anteriores será también de aplicación cuando la persona arrendadora haya limitado la renta de alquiler a los importes que se correspondan con los índices de referencia o precios de intermediación pública.

6. En los rendimientos del capital inmobiliario no incluidos en los apartados anteriores, el rendimiento íntegro se minorará en el importe de los gastos deducibles que se detallan a continuación:

a) Los gastos necesarios para la obtención de los rendimientos, incluido el importe de los intereses de los capitales ajenos invertidos en la adquisición, rehabilitación o mejora de los bienes, derechos o facultades de uso o disfrute de los que procedan los rendimientos, y demás gastos de financiación.

b) El importe del deterioro sufrido por el uso o por el transcurso del tiempo en los bienes de los que procedan los rendimientos, en las condiciones que reglamentariamente se determinen.

En el supuesto de rendimientos derivados de la titularidad de derechos o facultades de uso o disfrute, será deducible en concepto de depreciación, la parte proporcional de los correspondientes valores de adquisición satisfechos, en las condiciones que reglamentariamente se determinen.

La suma de los gastos deducibles no podrá dar lugar, para cada inmueble, a un rendimiento neto negativo.

```catala
scope BizkaiaRealEstateIncome:
  definition irregular_integration_base equals
    Decimal.min of 300000.00,
      (Decimal.sum of
        (map each item among real_estate_items to
          if item.use = OtherRealEstate
             and item.real_right_of_use = false
             and item.generation_period_years > 2
             and item.periodic_or_recurring = false
          then decimal of item.gross_income
          else 0.00))

  # Bonificación e importe neto se calculan inmueble a inmueble. El 30.3 limita primero la base
  # del 50 %, después la del 60 % con el remanente; todo importe excedente se integra al 100 %.
  definition real_estate_bonification equals
    Money.sum of (map each item among real_estate_items to
      match item.use with pattern
      -- HousingNotInProgrammes: 20% * item.gross_income
      -- HousingUnderUrbanLeaseAct: 30% * item.gross_income
      -- HousingInPublicProgrammes: 70% * item.gross_income
      -- HousingInTensionedMarketArea: 70% * item.gross_income
      -- OtherRealEstate: $0)

  definition net_real_estate_income equals
    Money.sum of (map each item among real_estate_items to
      let finance equals Money.max of $0, (item.financing_expenses - item.exempt_subsidies) in
      let insurance equals match item.use with pattern
        -- HousingUnderUrbanLeaseAct: Money.min of item.credit_insurance_premiums, $300.00
        -- HousingInTensionedMarketArea: Money.min of item.credit_insurance_premiums, $300.00
        -- OtherRealEstate: $0
        -- HousingNotInProgrammes: $0
        -- HousingInPublicProgrammes: $0 in
      let bonus equals match item.use with pattern
        -- HousingNotInProgrammes: 20% * item.gross_income
        -- HousingUnderUrbanLeaseAct: 30% * item.gross_income
        -- HousingInPublicProgrammes: 70% * item.gross_income
        -- HousingInTensionedMarketArea: 70% * item.gross_income
        -- OtherRealEstate: $0 in
      let regular_gross equals
        if item.use = OtherRealEstate
           and item.real_right_of_use = false
           and item.generation_period_years > 2
           and item.periodic_or_recurring = false
        then
          let eligible_50 equals item.generation_period_years > 5 or item.notoriously_irregular in
          let total_50 equals Decimal.sum of
            (map each candidate among real_estate_items to
              if candidate.use = OtherRealEstate and candidate.real_right_of_use = false
                 and candidate.generation_period_years > 2 and candidate.periodic_or_recurring = false
                 and (candidate.generation_period_years > 5 or candidate.notoriously_irregular)
              then decimal of candidate.gross_income else 0.00) in
          let total_60 equals Decimal.sum of
            (map each candidate among real_estate_items to
              if candidate.use = OtherRealEstate and candidate.real_right_of_use = false
                 and candidate.generation_period_years > 2 and candidate.periodic_or_recurring = false
                 and candidate.generation_period_years <= 5 and candidate.notoriously_irregular = false
              then decimal of candidate.gross_income else 0.00) in
          let allowed_50_share equals if total_50 > 0.00
            then Decimal.min of 1.0, (300000.00 / total_50) else 0.0 in
          let remaining_60 equals Decimal.max of 0.00,
            (irregular_integration_base - (Decimal.min of total_50, irregular_integration_base)) in
          let allowed_60_share equals if total_60 > 0.00
            then Decimal.min of 1.0, (remaining_60 / total_60) else 0.0 in
          let reduced_base equals if eligible_50
            then (decimal of item.gross_income) * allowed_50_share
            else (decimal of item.gross_income) * allowed_60_share in
          ($1.00 * ((decimal of item.gross_income) - (reduced_base *
            (if eligible_50 then 50% else 40%))))
        else item.gross_income in
      let net_before_floor equals regular_gross - bonus - finance - insurance -
        (if item.use = OtherRealEstate then item.necessary_expenses + item.deterioration else $0) in
      Money.max of $0, net_before_floor)
```
