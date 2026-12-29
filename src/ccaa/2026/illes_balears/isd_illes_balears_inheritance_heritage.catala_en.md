> Module Isd_illes_balears_inheritance_heritage

# W8-IB-08 · ISD 2026 · Illes Balears · Sucesiones · patrimonio histórico

Se califica una porción por llamada. La conservación del derecho y la de su
valor se acreditan separadamente para el mismo quinquenio.

```catala-metadata
declaration scope BalearicIslandsIsdInheritanceHeritage:
  input heritage_value content money
  input balearic_heritage content boolean
  input other_exempt_heritage content boolean
  input spouse_or_descendant content boolean
  input retained_or_death content boolean
  input value_preserved content boolean
  output historical_heritage_reduction content money
  output historical_heritage_reduction_exact content decimal
```

Fuente `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1445-1447`

###### Artículo 29. Reducción por adquisición de bienes integrantes del patrimonio histórico o cultural de las Illes Balears.

Cuando en la base imponible correspondiente a una adquisición por causa de muerte del cónyuge o de los descendientes del causante se incluyan bienes comprendidos en el patrimonio histórico o cultural de las Illes Balears, se aplicará sobre estos bienes una reducción del 99 % de su valor, con los mismos requisitos de permanencia que señala el artículo 27 de este texto refundido.

Fuente `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1451-1453`

###### Artículo 30. Reducción por adquisición de bienes integrantes del patrimonio histórico español o del patrimonio histórico o cultural de otras comunidades autónomas.

Cuando en la base imponible correspondiente a una adquisición por causa de muerte del cónyuge o de los descendientes del causante se incluyan bienes comprendidos en los apartados uno, dos o tres del artículo 4 de la Ley del impuesto sobre el patrimonio, como integrantes del patrimonio histórico español o del patrimonio histórico o cultural de otras comunidades autónomas, se aplicará sobre estos bienes una reducción del 95 % de su valor, con los mismos requisitos de permanencia que señala el artículo 27 de este texto refundido.

Fuente `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1347-1353`

###### Artículo 27. Regla de mantenimiento de la adquisición.

1\. El disfrute definitivo de las reducciones que establecen los artículos 25 y 26 anteriores queda condicionado al mantenimiento de la adquisición durante los cinco años siguientes a la adquisición, excepto que el adquiriente muera durante este plazo.

2\. Asimismo, y durante el mismo plazo de cinco años, los beneficiarios de estas reducciones no podrán realizar actos de disposición ni operaciones societarias que, directa o indirectamente, puedan dar lugar a una minoración sustancial del valor de la adquisición.

3\. De no cumplirse los requisitos anteriores, deberá pagarse la parte del impuesto que se haya dejado de ingresar como consecuencia de la reducción practicada y los intereses de demora, mediante una autoliquidación complementaria que deberá presentarse en el plazo de un mes que se contará desde la fecha en que se produzca el incumplimiento.

## Cálculo

```catala
scope BalearicIslandsIsdInheritanceHeritage:
  label unprotected
  definition historical_heritage_reduction_exact equals 0.0

  exception unprotected
  definition historical_heritage_reduction_exact
  under condition spouse_or_descendant and retained_or_death and value_preserved and balearic_heritage
  consequence equals (Decimal.max of 0.0, (decimal of heritage_value)) * 99%

  exception unprotected
  definition historical_heritage_reduction_exact
  under condition spouse_or_descendant and retained_or_death and value_preserved and other_exempt_heritage
  consequence equals (Decimal.max of 0.0, (decimal of heritage_value)) * 95%

  definition historical_heritage_reduction equals money of historical_heritage_reduction_exact
```
