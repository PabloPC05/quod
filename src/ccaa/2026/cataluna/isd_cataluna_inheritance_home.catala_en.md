> Module Isd_cataluna_inheritance_home
> Using Fiscal_types
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# W8-CT-12 — ISD 2026 · Cataluña · Sucesiones · vivienda habitual

## `sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md:715-717`

###### Artículo 631-17. Supuesto de aplicación.

En las adquisiciones por causa de muerte que correspondan al cónyuge, a los descendientes, a los ascendientes o a los colaterales del causante, puede aplicarse en la base imponible una reducción del 95 % del valor de la vivienda habitual del causante, con un límite de 500.000 euros por el valor conjunto de la vivienda, que debe prorratearse entre los sujetos pasivos en proporción a su participación; en todo caso, el límite individual resultante del prorrateo entre los sujetos pasivos no puede ser menor de 180.000 euros.

## `sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md:719-725`

###### Artículo 631-18. Requisitos.

1\. A efectos de la aplicación de la reducción establecida en esta subsección, tiene la consideración de vivienda habitual la vivienda que cumple los requisitos y se ajusta a la definición establecidos en la normativa reguladora del impuesto sobre la renta de las personas físicas, sin perjuicio de que puedan considerarse como vivienda habitual, conjuntamente con esta vivienda, un trastero y hasta dos plazas de aparcamiento, pese a no haber sido adquiridos simultáneamente en unidad de acto, si están ubicados en el mismo edificio o complejo urbanístico y si en la fecha de la muerte del causante se hallaban a su disposición, sin haberse cedido a terceras personas.

2\. Los parientes colaterales del causante, para poder disfrutar de la reducción establecida en el apartado 1, deben ser mayores de sesenta y cinco años y deben haber convivido con el causante como mínimo los dos años anteriores a su muerte.

3\. Si el causante, en la fecha de su muerte, tenía la residencia efectiva en un domicilio del que no era titular, tiene la consideración de vivienda habitual, en los términos establecidos en el apartado 1, la vivienda que tenía esta consideración hasta cualquier día de los diez años anteriores a la fecha de la muerte, no aplicándose dicha limitación de diez años si el causante ha tenido el último domicilio en un centro residencial o sociosanitario. En el supuesto que regula el presente apartado, no rige la prohibición de cesión a terceras personas establecida en el apartado 1.

## `sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md:727-731`

###### Artículo 631-19. Regla de mantenimiento.

1\. El disfrute definitivo de la reducción establecida en esta subsección queda condicionado al mantenimiento de la vivienda, o de la vivienda subrogada de valor equivalente que pase a ser vivienda habitual del causahabiente, en el patrimonio del adquirente durante los cinco años siguientes a la muerte del causante, salvo que el adquirente fallezca en este plazo.

2\. El supuesto de subrogación a que se refiere el apartado 1 se aplica tanto si el importe resultante de la transmisión de la vivienda habitual del causante se ha destinado a adquirir la vivienda habitual del causahabiente como si se ha destinado a amortizar el préstamo o crédito hipotecario concedido al causahabiente para la adquisición de su vivienda habitual. La subrogación debe producirse, en ambos casos, en el plazo de seis meses desde la fecha de transmisión de la vivienda habitual del causante.

```catala-metadata
declaration scope CataloniaIsdInheritanceHome:
  input reduction_base content decimal
  input ownership_fraction content decimal
  input home_direct_relative_or_spouse content boolean
  input mutual_support_equivalence content boolean
  input collateral_relative content boolean
  input completed_age content integer
  input cohabitation_years content integer
  input parking_spaces content integer
  input dwelling_qualified content boolean
  input years_since_move content integer
  input last_residence_in_care content boolean
  input retained_or_death content boolean
  input equivalent_reinvestment content boolean
  input sale_date content optional of date
  input reinvestment_date content optional of date
  input residence_in_unowned_home content boolean
  output habitual_home_reduction content money
  output habitual_home_reduction_exact content decimal
```

```catala
scope CataloniaIsdInheritanceHome:
  definition habitual_home_reduction_exact equals
    let eligible_acquirer equals
      home_direct_relative_or_spouse or mutual_support_equivalence or
      (collateral_relative and completed_age > 65 and cohabitation_years >= 2) in
    let eligible_home equals dwelling_qualified and parking_spaces <= 2 and
      (years_since_move = 0 or last_residence_in_care or
       (residence_in_unowned_home and years_since_move <= 10)) in
    let timely_substitution equals
      match sale_date with pattern
      -- Absent: false
      -- Present content sold_on:
        (match reinvestment_date with pattern
         -- Absent: false
         -- Present content invested_on:
           invested_on >= sold_on and invested_on <= (Date.add_round_down of sold_on, 6 month)) in
    let individual_limit equals Decimal.max of 180000.0, (500000.0 * (Decimal.min of 1.0, ownership_fraction)) in
    if eligible_acquirer and eligible_home and ownership_fraction > 0.0 and
       (retained_or_death or (equivalent_reinvestment and timely_substitution))
    then Decimal.min of individual_limit, ((Decimal.max of 0.0, reduction_base) * 95%)
    else 0.0
  definition habitual_home_reduction equals $1.00 * habitual_home_reduction_exact
```
