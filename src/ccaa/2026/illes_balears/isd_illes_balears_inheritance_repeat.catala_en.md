> Module Isd_illes_balears_inheritance_repeat

# W8-IB-09 · ISD 2026 · Illes Balears · Sucesiones · transmisiones consecutivas

Una llamada por transmisión previa acreditada en la cadena de descendientes.
`prior_paid_tax` contiene solo lo ingresado por la porción identificada.
La fecha de esa transmisión ancla el plazo (ADR 003 §2).

```catala-metadata
declaration scope BalearicIslandsIsdInheritanceRepeat:
  input prior_paid_tax content money
  input descendant content boolean
  input matching_or_replaced_assets content boolean
  input prior_transfer_date content date
  input accrual_date content date
  output repeat_reduction content money
  output repeat_reduction_exact content decimal
```

Fuente `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1457-1461`

###### Artículo 31. Reducción por transmisión consecutiva de bienes.

1\. Si unos mismos bienes en un período máximo de doce años son objeto de dos o más transmisiones por causa de muerte a favor de descendientes, en la segunda y las ulteriores se deducirá de la base imponible, además, el importe de lo satisfecho por el impuesto en las transmisiones precedentes.

2\. Esta reducción también será aplicable en caso de que los bienes transmitidos por primera vez hayan sido sustituidos por otros del mismo valor que integren el caudal hereditario de la siguiente transmisión o las ulteriores, siempre que esta circunstancia se acredite fehacientemente.

## Cálculo

```catala
scope BalearicIslandsIsdInheritanceRepeat:
  definition repeat_reduction_exact equals
    if descendant and matching_or_replaced_assets and prior_transfer_date <= accrual_date
       and accrual_date <= (Date.add_round_down of prior_transfer_date, 12 year)
    then Decimal.max of 0.0, (decimal of prior_paid_tax)
    else 0.0
  definition repeat_reduction equals money of repeat_reduction_exact
```
