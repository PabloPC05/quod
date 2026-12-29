> Module Isd_illes_balears_donation_heritage
> Using Fiscal_types
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# W8-IB-21 · ISD 2026 · Illes Balears · Donaciones · patrimonio histórico

## `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1763-1765`

###### Artículo 46. Reducción por adquisición de bienes integrantes del patrimonio histórico o cultural de las Illes Balears.

Cuando en la base imponible correspondiente a una adquisición lucrativa entre vivos del cónyuge o de los descendientes se incluyan bienes comprendidos en el patrimonio histórico o cultural de las Illes Balears, se aplicará sobre dichos bienes una reducción del 99 % de su valor, con los mismos requisitos de permanencia señalados en el artículo 44 de este texto refundido, salvo que los bienes sean donados a una administración pública territorial o institucional en los términos previstos en el segundo párrafo del artículo 20.7 de la Ley del Impuesto sobre Sucesiones y Donaciones.

## `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1767-1769`

###### Artículo 47. Reducción por adquisición de bienes integrantes del patrimonio histórico español o del patrimonio histórico o cultural de otras comunidades autónomas.

Cuando en la base imponible correspondiente a una adquisición lucrativa entre vivos del cónyuge o de los descendientes, se incluyan bienes comprendidos en los apartados uno, dos y tres del artículo 4 de la Ley del Impuesto sobre el Patrimonio, como integrantes del patrimonio histórico español o del patrimonio histórico o cultural de otras comunidades autónomas, se aplicará sobre dichos bienes una reducción del 95 % de su valor, con los mismos requisitos de permanencia que los señalados en el artículo 44 de este texto refundido, salvo que los bienes sean donados a una administración pública territorial o institucional en los términos previstos en el segundo párrafo del artículo 20.7 de la Ley del Impuesto sobre Sucesiones y Donaciones.

## `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1653-1665`

###### Artículo 44. Regla de mantenimiento de la adquisición.

1\. El disfrute definitivo de las reducciones establecidas en los artículos 41 y 42 anteriores quedará condicionado al cumplimiento de los siguientes requisitos:

a) Que el donante tenga 60 o más años o se encuentre en situación de incapacidad permanente, en grado de absoluta o gran invalidez.

b) Que, si el donante ejerce funciones de dirección en la empresa, negocio o entidad, deje de ejercerlas y de percibir remuneraciones por dicho ejercicio desde el momento de la transmisión. A tales efectos, no se entenderá comprendida entre las funciones de dirección la mera pertenencia al consejo de administración de la sociedad.

c) Que el donatario mantenga lo adquirido y tenga derecho a la exención citada en el impuesto sobre el patrimonio durante los cinco años siguientes a la fecha de la escritura pública de donación, salvo que fallezca dentro de este plazo.

2\. Asimismo, el donatario no podrá realizar actos de disposición ni operaciones societarias que, directa o indirectamente, puedan dar lugar a una minoración sustancial del valor de la adquisición.

3\. En caso de que no se cumplan los requisitos anteriores, deberá pagarse la parte del impuesto que se haya dejado de ingresar como consecuencia de la reducción practicada y los intereses de demora, mediante una autoliquidación complementaria que deberá presentarse en el plazo de un mes que se contará desde la fecha en que se produzca el incumplimiento.

```catala-metadata
declaration scope BalearicIslandsIsdDonationHeritage:
  input heritage_value content money
  input balearic_heritage content boolean
  input other_exempt_heritage content boolean
  input spouse_or_descendant content boolean
  input permanence_met content boolean
  input qualifying_public_donation content boolean
  output historical_heritage_reduction content money
  output historical_heritage_reduction_exact content decimal
```

```catala
scope BalearicIslandsIsdDonationHeritage:
  label protected_heritage
  definition historical_heritage_reduction_exact equals
    if other_exempt_heritage and spouse_or_descendant and (permanence_met or qualifying_public_donation)
    then (Decimal.max of 0.0, (decimal of heritage_value)) * 95% else 0.0

  exception protected_heritage
  definition historical_heritage_reduction_exact
  under condition balearic_heritage
  consequence equals
    if spouse_or_descendant and (permanence_met or qualifying_public_donation)
    then (Decimal.max of 0.0, (decimal of heritage_value)) * 99% else 0.0

  definition historical_heritage_reduction equals money of historical_heritage_reduction_exact
```
