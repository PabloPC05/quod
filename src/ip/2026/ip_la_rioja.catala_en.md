> Module Ip_la_rioja
> Using Fiscal_math

# W7-IPC-13 · Ip_la_rioja · 2026

`sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md`

###### Artículo 33. Mínimo exento.

De acuerdo con lo dispuesto en el artículo 28 de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio, el mínimo exento en dicho impuesto queda establecido en 700.000 euros.

###### Artículo 33 bis. Bonificación general.

Con posterioridad a las deducciones y bonificaciones reguladas por la normativa del Estado, se aplicará, sobre la cuota resultante, una bonificación autonómica del 100 % de dicha cuota si esta es positiva.

No se aplicará esta bonificación si la cuota resultante fuese nula.

###### Disposición adicional cuarta. Inaplicabilidad de bonificación en el impuesto sobre el patrimonio.

Mientras esté vigente el impuesto temporal de solidaridad de las grandes fortunas, no será aplicable la bonificación general del impuesto sobre el patrimonio establecida en el artículo 33 bis de esta ley.

En su lugar, el contribuyente podrá aplicar una bonificación autonómica determinada por la diferencia, si la hubiere, entre la total cuota íntegra del propio impuesto, una vez aplicado el límite conjunto establecido en el artículo 31 de la Ley 19/1991, de 6 de junio, y la total cuota íntegra correspondiente al impuesto temporal de solidaridad de las grandes fortunas, una vez aplicado el límite conjunto establecido en el artículo 3.Doce de la Ley 38/2022, de 27 de diciembre.

```catala-metadata
declaration scope IpLaRiojaParameters:
  output regional_minimum_approved content boolean
  output regional_minimum_amount content money
  output regional_scale_approved content boolean
  output regional_scale_brackets content list of Fiscal_math.ScaleBracket

declaration scope IpLaRiojaRelief:
  input net_gross_tax content money
  input foreign_tax_deduction content money
  input ceuta_melilla_bonus content money
  input itsgf_net_gross_tax content money
  input claims_difference_bonus content boolean
  output regional_bonus_amount content money
  output deductions_and_bonuses_amount content money
```

```catala
scope IpLaRiojaParameters:
  definition regional_minimum_approved equals true
  definition regional_minimum_amount equals $700,000.00
  definition regional_scale_approved equals false
  definition regional_scale_brackets equals []

declaration available_tax content money
  depends on gross content money, foreign_deduction content money, ceuta_bonus content money
  equals Money.positive of (gross - (Money.positive of foreign_deduction) - (Money.positive of ceuta_bonus))

scope IpLaRiojaRelief:
  label unclaimed_bonus
  definition regional_bonus_amount equals $0.00
  exception unclaimed_bonus
  definition regional_bonus_amount
    under condition claims_difference_bonus
    consequence equals
      let balance equals available_tax of net_gross_tax, foreign_tax_deduction, ceuta_melilla_bonus in
      Money.min of balance,
        (Money.positive of (net_gross_tax - (Money.positive of itsgf_net_gross_tax)))

  definition deductions_and_bonuses_amount equals
    let balance equals available_tax of net_gross_tax, foreign_tax_deduction, ceuta_melilla_bonus in
    (Money.positive of net_gross_tax) - balance + regional_bonus_amount
```
