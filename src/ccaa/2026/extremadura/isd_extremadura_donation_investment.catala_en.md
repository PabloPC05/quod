> Module Isd_extremadura_donation_investment
> Using Fiscal_types
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# W8-EX-09 — ISD 2026 · Extremadura · Donaciones · inversión de colaterales

```catala-metadata
declaration scope ExtremaduraIsdDonationInvestment:
  input collateral_degree content integer
  input adult_or_emancipated content boolean
  input gift_amount content money
  input prior_qualifying_gifts content money
  input disabled content boolean
  input invested_in_full content boolean
  input active_local_business content boolean
  input purpose_recorded content boolean
  input public_deed content boolean
  input shares_acquired content boolean
  input eligible_company content boolean
  input share_fraction content decimal
  input director content boolean
  input donation_date content date
  input creation_date content date
  input retained_or_death content boolean
  input option_valid content boolean
  input payment_valid content boolean
  input accrual_date content date
  input entire_investment_declared content boolean
  input public_deed_date content optional of date
  output investment_reduction content money
  output investment_reduction_exact content decimal
  output version_applicable content boolean
```

## Texto legal

<!-- sources/ccaa/2026/extremadura/BOE-A-2018-8159.md:1050-1080 -->

###### Artículo 24. Reducción por donación de dinero a parientes colaterales hasta el tercer grado para la constitución o ampliación de una empresa individual, negocio profesional o para adquirir participaciones en entidades.

1\. Los donatarios que perciban dinero de sus colaterales hasta el tercer grado por consanguinidad o afinidad, para la constitución o ampliación de una empresa individual o de un negocio profesional o para adquirir participaciones en entidades, se podrán aplicar una reducción propia de la Comunidad Autónoma del 99 % del importe de la base imponible del impuesto, siempre que concurran los siguientes requisitos:

a) Que el importe íntegro de la donación se destine a la constitución o ampliación de una empresa individual o de un negocio profesional o a la adquisición de participaciones sociales en entidades que cumplan los requisitos previstos en este artículo.

b) Que la empresa individual o el negocio profesional tengan su domicilio social o fiscal en el territorio de la Comunidad Autónoma de Extremadura.

c) Que la constitución o ampliación de la empresa individual o del negocio profesional se produzca en el plazo máximo de seis meses desde la fecha de formalización de la donación.

d) Que la donación, siempre que la cantidad donada supere los 10.000 euros, se formalice en escritura pública.

En todo caso, deberá hacerse constar de manera expresa en el documento en que se formalice la donación, público o privado, que el dinero donado se destina por parte del donatario exclusivamente a la constitución o ampliación de una empresa individual o negocio profesional que cumpla los requisitos que se prevén en este artículo.

e) Que la empresa individual o negocio profesional no tengan por actividad principal la gestión de un patrimonio mobiliario o inmobiliario, de acuerdo con lo establecido en el artículo 4.Ocho.Dos.a) de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio.

f) Que la empresa individual o negocio profesional, constituidos o ampliados como consecuencia de la donación de dinero o las participaciones sociales adquiridas como consecuencia de la donación, se mantengan durante los cinco años siguientes a la fecha de la escritura pública de donación, salvo que el donatario falleciera dentro de este plazo.

g) El donatario debe ser mayor de edad o menor emancipado en la fecha de formalización de la donación.

h) En el caso de adquisición de las participaciones de una entidad, deberán cumplirse además los siguientes requisitos:

1.º Debe tratarse de participaciones en entidades que, con forma de sociedad anónima o limitada, realicen una actividad empresarial o profesional prevista en su objeto social.

2.º Las participaciones adquiridas por el donatario tienen que representar, como mínimo, el 50 % del capital social de la entidad.

3.º El donatario tiene que ejercer efectivamente funciones de dirección en la entidad.

2\. Sin perjuicio de lo establecido en el artículo 30 de esta ley, la base máxima de la reducción será de 300.000 euros, con carácter general. No obstante, cuando el donatario tenga la consideración legal de persona con discapacidad, la base máxima de la reducción no podrá exceder de 450.000 euros.

En el caso de dos o más donaciones, provenientes del mismo o de diferentes donantes relacionados en el apartado 1 de este artículo, la base de la reducción será el resultado de sumar el importe de todas ellas, sin que pueda exceder de los límites anteriormente señalados.

## Cálculo · ADR 084 §§1 y 3

```catala
# El límite incluye a todos los donantes habilitados. La escritura se comprueba
# por donación. La permanencia acreditada comprende los cinco años desde la
# escritura. El plazo del art. 24.1.c corresponde a la constitución o ampliación.
scope ExtremaduraIsdDonationInvestment:
  definition version_applicable equals accrual_date >= |2026-08-05|

  definition investment_reduction_exact equals
    let document_valid equals
      (gift_amount <= $10,000.00 or (public_deed and public_deed_date != Absent))
      and purpose_recorded and entire_investment_declared in
    let investment_valid equals
      if shares_acquired then eligible_company and share_fraction >= 50% and director
      else creation_date >= donation_date
           and creation_date <= (Date.add_round_down of donation_date, 6 month) in
    let limit_amount equals if disabled then 450000.0 else 300000.0 in
    let remaining equals Decimal.max of 0.0,
      (limit_amount - (Decimal.max of 0.0, (decimal of prior_qualifying_gifts))) in
    if version_applicable and collateral_degree >= 2 and collateral_degree <= 3
       and adult_or_emancipated and invested_in_full and active_local_business
       and document_valid and investment_valid and retained_or_death
       and option_valid and payment_valid then
      99% * (Decimal.min of remaining, (Decimal.max of 0.0, (decimal of gift_amount)))
    else 0.0

  definition investment_reduction equals $1.00 * investment_reduction_exact
```
