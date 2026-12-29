> Module Isd_cataluna_inheritance_repeat
> Using Fiscal_types
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# W8-CT-17 — ISD 2026 · Cataluña · Sucesiones · sobreimposición decenal

## `sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md:853-869`

###### Artículo 631-29. Supuestos y régimen de aplicación.

1\. Si unos mismos bienes o derechos son objeto, en un período máximo de diez años, de dos o más transmisiones por causa de muerte a favor del cónyuge, de los descendientes o de los ascendientes, en la segunda y ulteriores transmisiones debe practicarse en la base imponible, con carácter alternativo, la reducción que resulte más favorable entre las dos reducciones siguientes:

a) Una reducción de cuantía equivalente al importe de las cuotas del impuesto sobre sucesiones y donaciones satisfechas por razón de las precedentes transmisiones por causa de muerte.

b) La reducción que resulte de la aplicación de la siguiente escala:

Primero. Una reducción del 50 % del valor real de los bienes y derechos, si la transmisión se produce en el año natural siguiente a la fecha de la anterior transmisión.

Segundo. Una reducción del 30 % del valor real de los bienes y derechos, si la transmisión se produce tras transcurrir un año natural y antes de transcurrir cinco años naturales desde la fecha de la anterior transmisión.

Tercero. Una reducción del 10 % del valor real de los bienes y derechos, si la transmisión se produce tras transcurrir cinco años naturales desde la fecha de la anterior transmisión.

2\. En caso de que las reducciones a que se refiere el apartado 1.b recaigan sobre bienes y derechos a los que les sea de aplicación alguna de les otras reducciones establecidas en esta sección, el porcentaje de reducción solo se aplica al remanente del valor del bien o derecho que no es objeto de las reducciones.

3\. La aplicación de las reducciones de este artículo queda condicionada al hecho de que, por razón de la primera adquisición por causa de muerte o la anterior, se haya producido una tributación efectiva en concepto del impuesto sobre sucesiones y donaciones, y se entiende sin perjuicio de las reducciones que procedan. En cualquier caso, se admite la subrogación de bienes o derechos siempre y cuando se acredite de modo fehaciente.

```catala-metadata
declaration scope CataloniaIsdInheritanceRepeat:
  input prior_paid_tax content money
  input real_value content money
  input other_asset_reductions content decimal
  input direct_relative_or_spouse content boolean
  input matching_or_subrogated content boolean
  input previous_transfer_date content date
  input accrual_date content date
  output repeat_reduction content money
  output repeat_reduction_exact content decimal
```

```catala
scope CataloniaIsdInheritanceRepeat:
  definition repeat_reduction_exact equals
    let remaining_value equals Decimal.max of 0.0,
      ((decimal of real_value) - (Decimal.max of 0.0, other_asset_reductions)) in
    let previous_year equals Date.get_year of previous_transfer_date in
    let current_year equals Date.get_year of accrual_date in
    let temporal_rate equals
      if current_year = previous_year + 1 then 50%
      else if accrual_date >= (Date.add_round_down of previous_transfer_date, 5 year) then 10%
      else if current_year > previous_year + 1 then 30% else 0% in
    if direct_relative_or_spouse and matching_or_subrogated and prior_paid_tax > $0
       and accrual_date > previous_transfer_date
       and accrual_date <= (Date.add_round_down of previous_transfer_date, 10 year)
    then Decimal.max of (decimal of prior_paid_tax), (remaining_value * temporal_rate)
    else 0.0
  definition repeat_reduction equals $1.00 * repeat_reduction_exact
```
