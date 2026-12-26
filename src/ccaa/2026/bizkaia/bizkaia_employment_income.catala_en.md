> Module Bizkaia_employment_income
> Using Fiscal_types

# W2-BI-03 — Rendimientos del trabajo: rendimiento íntegro, rentas irregulares y opciones sobre acciones (arts. 19 y 20)

Texto legal aplicable copiado literalmente de `sources/ccaa/2026/bizkaia/NF-13-2013.md`; las notas de consolidación y los apartados ajenos a la interfaz congelada no se incorporan.

```catala-metadata
declaration enumeration BizkaiaEmploymentIncomeKind:
  -- IrregularEmploymentIncome
  -- CapitalFormBenefit
  -- CollectiveInsuranceCapitalForm
  -- StockOptionExercise

declaration structure BizkaiaEmploymentIncomeItem:
  data kind content BizkaiaEmploymentIncomeKind
  data gross_amount content money
  # Art. 19.2.a): período de generación en años, y calificación reglamentaria de irregularidad.
  data generation_period_years content integer
  data notoriously_irregular content boolean
  data periodic_or_recurring content boolean
  data stock_option_exercise content boolean

declaration scope BizkaiaEmploymentGrossIncome:
  # Art. 19.2.b) y 19.2.c): prestaciones en forma de capital. El art. 19.2.b) integra al 70 % la
  # primera prestación de cada contingencia cuando han transcurrido más de dos años desde la
  # primera aportación; el 19.2.c) integra al 60 % si las primas tienen más de dos años.
  input taxpayer_age content integer
  input first_contribution_more_than_two_years_ago content boolean
  input premiums_more_than_two_years_ago content boolean
  input premiums_more_than_five_years_ago content boolean
  input more_than_eight_years_since_first_premium content boolean
  input disability_degree_qualifies content boolean
  # Art. 20.1.b): límite por año de generación de las opciones sobre acciones.
  input regulatory_limit_per_generation_year content money
  input employment_income_items content list of BizkaiaEmploymentIncomeItem
  internal irregular_share content decimal
  output integrating_amount content decimal
  output gross_employment_income content money
  output reduced_integration_excess content money
```

## Artículos 19 y 20 — texto literal relevante

1. El rendimiento íntegro del trabajo estará constituido, con carácter general, por la totalidad de los rendimientos definidos en los artículos anteriores de este Capítulo.

2. No obstante, en los supuestos que se relacionan en este apartado, el rendimiento íntegro del trabajo se obtendrá por la aplicación de los siguientes porcentajes al importe total de los rendimientos definidos en los artículos anteriores de este Capítulo:

a) Cuando los rendimientos de trabajo tengan un período de generación superior a dos años y no se obtengan de forma periódica o recurrente, el 60 por 100; este porcentaje será del 50 por 100 en el supuesto de que el período de generación sea superior a cinco años o se califiquen reglamentariamente como obtenidos de forma notoriamente irregular en el tiempo.

La cuantía de los rendimientos sobre los que se aplicará el conjunto de porcentajes de integración inferiores al 100 por 100 a los que se refiere este apartado no podrá superar el importe de 300.000 euros anuales. El exceso sobre el citado importe se integrará al 100 por 100.

Cuando se hayan percibido rendimientos a los que sean de aplicación distintos porcentajes de integración inferiores al 100 por 100, a los efectos de computar el límite de 300.000 euros previsto en el párrafo anterior, se considerarán en primer lugar aquéllos a los que correspondan los porcentajes de integración más reducidos.

b) En el caso de las prestaciones contempladas en la letra a) del artículo 18 de esta Norma Foral, excluidas las previstas en el número 6.º, que se perciban en forma de capital, la integración de la cantidad percibida se realizará al 100 por 100.

No obstante lo previsto en el párrafo anterior, la cantidad percibida en forma de capital que no se corresponda con los rendimientos previstos en el artículo 37.e) de esta Norma Foral se integrará al 70 por 100 en el supuesto de primera prestación que se perciba por cada una de las diferentes contingencias, siempre que hayan transcurrido más de dos años desde la primera aportación. El plazo de dos años no resultará exigible en el caso de prestaciones por invalidez o dependencia.

c) En el caso de rendimientos derivados de prestaciones percibidas en forma de capital de los contratos de seguros colectivos a los que se refiere el número 6.º de la letra a) del artículo 18 de esta Norma Foral cuando las aportaciones efectuadas por los empresarios hayan sido imputadas a las personas a quienes se vinculen las prestaciones:

a') En el caso de prestaciones por jubilación:

- El 60 por 100, cuando correspondan a primas satisfechas con más dos años de antelación a la fecha en que se perciban.

- El 25 por 100, cuando correspondan a primas satisfechas con más de cinco años de antelación a la fecha en que se perciban. Este mismo porcentaje resultará de aplicación al rendimiento total derivado de prestaciones de estos contratos cuando hayan transcurrido más de ocho años desde el pago de la primera prima, siempre que las primas satisfechas a lo largo de la duración del contrato guarden una periodicidad y regularidad suficientes, en los términos que reglamentariamente se establezcan.

b') En el caso de prestaciones por invalidez:

- El 25 por 100, cuando la invalidez tenga lugar en los términos y grados que se fijen reglamentariamente o las prestaciones deriven de contratos de seguros concertados con más de ocho años de antigüedad, siempre que las primas satisfechas a lo largo de la duración del contrato guarden una periodicidad y regularidad suficientes en los términos que reglamentariamente se establezcan;

- El 60 por 100, cuando no se cumplan los requisitos anteriores.

En el caso de prestaciones percibidas en forma de capital de los contratos de seguros colectivos a los que se refiere el número 6.º de la letra a) del artículo 18 de esta Norma Foral cuando las aportaciones efectuadas por los empresarios no hayan sido imputadas a las personas a quienes se vinculen las prestaciones, el 60 por 100:

- Cuando se trate de prestaciones de invalidez.

- Cuando correspondan a primas satisfechas con más de dos años de antelación a la fecha en que se perciban.

La cuantía de los rendimientos a que se refieren las letras b) y c) de este apartado sobre los que se aplicarán los porcentajes de integración inferiores al 100 por 100 no podrá superar el importe de 300.000 euros anuales. El exceso sobre el citado importe se integrará al 100 por 100.

Artículo 20. Opciones sobre acciones.

1. En los supuestos de rendimientos del trabajo que se pongan de manifiesto con ocasión del ejercicio de opciones sobre acciones de la entidad en la que se presten servicios, de cualquiera del grupo de sociedades o de cualquier otra entidad con la que exista vinculación, se tendrán en cuenta las siguientes especificidades para la determinación del rendimiento íntegro del trabajo:

b) La cuantía del rendimiento sobre la que se aplicarán los porcentajes de integración a que se refiere la letra a) del apartado 2 del artículo anterior, no podrá superar el importe que resulte de multiplicar la cantidad que reglamentariamente se determine por el número de años de generación del rendimiento.

## Implementación

```catala
scope BizkaiaEmploymentGrossIncome:
  # El límite de 300.000 euros se aplica primero a los porcentajes menores de integración.
  # Los bloques b) y c) conservan topes separados del de la letra a) (backlog D-10).
  definition irregular_share equals
    let irregular_50_base equals
      Money.sum of (map each item among employment_income_items to
        if item.kind = IrregularEmploymentIncome
          and (item.generation_period_years > 2)
          and (item.periodic_or_recurring = false)
          and ((item.generation_period_years > 5) or item.notoriously_irregular)
        then Money.max of $0, item.gross_amount
        else $0) in
    let irregular_60_base equals
      Money.sum of (map each item among employment_income_items to
        if item.kind = IrregularEmploymentIncome
          and (item.generation_period_years > 2)
          and (item.periodic_or_recurring = false)
          and (item.generation_period_years <= 5)
          and (item.notoriously_irregular = false)
        then Money.max of $0, item.gross_amount
        else $0) in
    if irregular_50_base > $300,000.00 then 0.0
    else if (irregular_50_base + irregular_60_base) > $300,000.00
      then (300000.0 - (decimal of irregular_50_base)) / (decimal of irregular_60_base)
    else 1.0

  definition integrating_amount equals
    let irregular_50_base equals
      Money.sum of (map each item among employment_income_items to
        if item.kind = IrregularEmploymentIncome
          and (item.generation_period_years > 2)
          and (item.periodic_or_recurring = false)
          and ((item.generation_period_years > 5) or item.notoriously_irregular)
        then Money.max of $0, item.gross_amount
        else $0) in
    let irregular_60_base equals
      Money.sum of (map each item among employment_income_items to
        if item.kind = IrregularEmploymentIncome
          and (item.generation_period_years > 2)
          and (item.periodic_or_recurring = false)
          and (item.generation_period_years <= 5)
          and (item.notoriously_irregular = false)
        then Money.max of $0, item.gross_amount
        else $0) in
    let capital_70_base equals
      if first_contribution_more_than_two_years_ago or disability_degree_qualifies
      then Money.sum of (map each item among employment_income_items to
        if item.kind = CapitalFormBenefit then Money.max of $0, item.gross_amount else $0)
      else $0 in
    let collective_25_base equals
      if premiums_more_than_five_years_ago or more_than_eight_years_since_first_premium
        or disability_degree_qualifies
      then Money.sum of (map each item among employment_income_items to
        if item.kind = CollectiveInsuranceCapitalForm then Money.max of $0, item.gross_amount else $0)
      else $0 in
    let collective_60_base equals
      if (premiums_more_than_two_years_ago or disability_degree_qualifies)
        and (premiums_more_than_five_years_ago = false)
        and (more_than_eight_years_since_first_premium = false)
      then Money.sum of (map each item among employment_income_items to
        if item.kind = CollectiveInsuranceCapitalForm then Money.max of $0, item.gross_amount else $0)
      else $0 in
    let collective_60_cap equals
      Money.max of $0,
        ($300,000.00 - collective_25_base
          - (Money.min of capital_70_base,
               (Money.max of $0, ($300,000.00 - collective_25_base)))) in
    (decimal of (Money.min of irregular_50_base, $300,000.00) * 50%)
    + (decimal of (Money.max of $0, (irregular_50_base - $300,000.00)))
    + (decimal of irregular_60_base * 60% * irregular_share)
    + (decimal of irregular_60_base * (1.0 - irregular_share))
    + (decimal of (Money.min of capital_70_base, $300,000.00) * 70%)
    + (decimal of (Money.max of $0, (capital_70_base - $300,000.00)))
    + (decimal of (Money.min of collective_25_base, $300,000.00) * 25%)
    + (decimal of (Money.max of $0, (collective_25_base - $300,000.00)))
    + (decimal of (Money.min of collective_60_base, collective_60_cap) * 60%)
    + (decimal of (Money.max of $0, (collective_60_base - collective_60_cap)))
    + (Decimal.sum of (map each item among employment_income_items to
        if item.kind = IrregularEmploymentIncome
          and (item.generation_period_years > 2)
          and (item.periodic_or_recurring = false)
        then 0.0
        else if item.kind = CapitalFormBenefit and capital_70_base > $0 then 0.0
        else if item.kind = CollectiveInsuranceCapitalForm
          and (collective_25_base > $0 or collective_60_base > $0) then 0.0
        else if item.kind = StockOptionExercise or item.stock_option_exercise
          then
            let option_amount equals decimal of (Money.max of $0, item.gross_amount) in
            let reduced_basis equals Decimal.min of option_amount,
              ((decimal of regulatory_limit_per_generation_year) * (decimal of item.generation_period_years)) in
            (reduced_basis
              * (if item.generation_period_years > 5 then 50%
                 else if item.generation_period_years > 2 then 60% else 100%))
              + (option_amount - reduced_basis)
        else decimal of (Money.max of $0, item.gross_amount)))

  definition gross_employment_income equals $1.00 * integrating_amount

  definition reduced_integration_excess equals
    let irregular_50_base equals
      Money.sum of (map each item among employment_income_items to
        if item.kind = IrregularEmploymentIncome
          and (item.generation_period_years > 2)
          and (item.periodic_or_recurring = false)
          and ((item.generation_period_years > 5) or item.notoriously_irregular)
        then Money.max of $0, item.gross_amount
        else $0) in
    let irregular_60_base equals
      Money.sum of (map each item among employment_income_items to
        if item.kind = IrregularEmploymentIncome
          and (item.generation_period_years > 2)
          and (item.periodic_or_recurring = false)
          and (item.generation_period_years <= 5)
          and (item.notoriously_irregular = false)
        then Money.max of $0, item.gross_amount
        else $0) in
    let capital_70_base equals
      if first_contribution_more_than_two_years_ago or disability_degree_qualifies
      then Money.sum of (map each item among employment_income_items to
        if item.kind = CapitalFormBenefit then Money.max of $0, item.gross_amount else $0)
      else $0 in
    let collective_25_base equals
      if premiums_more_than_five_years_ago or more_than_eight_years_since_first_premium
        or disability_degree_qualifies
      then Money.sum of (map each item among employment_income_items to
        if item.kind = CollectiveInsuranceCapitalForm then Money.max of $0, item.gross_amount else $0)
      else $0 in
    let collective_60_base equals
      if (premiums_more_than_two_years_ago or disability_degree_qualifies)
        and (premiums_more_than_five_years_ago = false)
        and (more_than_eight_years_since_first_premium = false)
      then Money.sum of (map each item among employment_income_items to
        if item.kind = CollectiveInsuranceCapitalForm then Money.max of $0, item.gross_amount else $0)
      else $0 in
    let capital_70_cap equals
      Money.min of capital_70_base, (Money.max of $0, ($300,000.00 - collective_25_base)) in
    let collective_60_cap equals
      Money.max of $0, ($300,000.00 - collective_25_base - capital_70_cap) in
    (Money.max of $0, (irregular_50_base - $300,000.00))
    + (Money.max of $0,
        (irregular_60_base - (Money.max of $0, ($300,000.00 - irregular_50_base))))
    + (Money.max of $0, (collective_25_base - $300,000.00))
    + (Money.max of $0, (capital_70_base - capital_70_cap))
    + (Money.max of $0, (collective_60_base - collective_60_cap))
```
