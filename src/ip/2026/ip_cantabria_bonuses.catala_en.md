> Module Ip_cantabria_bonuses

# W7-IPC-16 · Ip_cantabria_bonuses · 2026

`sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md`

###### Artículo 4 bis. Bonificación general.

Con posterioridad a las deducciones y bonificaciones reguladas por la normativa del Estado se aplicará, sobre la cuota resultante, una bonificación autonómica del 100 por 100 de dicha cuota.

###### Disposición adicional tercera. Bonificación en el Impuesto sobre el Patrimonio.

La bonificación prevista en el artículo 4 bis no será de aplicación cuando el patrimonio neto del sujeto pasivo sea superior a 3.000.000 de euros una vez descontado el mínimo exento de 700.000 euros, mientras esté vigente el Impuesto Temporal de Solidaridad de Grandes Fortunas.

En su lugar, el contribuyente podrá aplicar una bonificación autonómica determinada por la diferencia, si la hubiere, entre la total cuota íntegra del propio impuesto, una vez aplicado el límite conjunto establecido en el artículo 31 de la Ley 19/1991, de 6 de junio, y la total cuota íntegra correspondiente al Impuesto Temporal de Solidaridad de las Grandes Fortunas, una vez aplicado el límite conjunto establecido en el artículo 3. Doce de la Ley 38/2022, de 27 de diciembre.

```catala-metadata
declaration scope IpCantabriaRelief:
  input net_gross_tax content money
  input foreign_tax_deduction content money
  input ceuta_melilla_bonus content money
  input itsgf_net_gross_tax content money
  input claims_difference_bonus content boolean
  input liquidable_base content money
  output regional_bonus_amount content money
  output deductions_and_bonuses_amount content money
```

```catala
declaration available_tax content money
  depends on gross content money, foreign_deduction content money, ceuta_bonus content money
  equals Money.positive of (gross - (Money.positive of foreign_deduction) - (Money.positive of ceuta_bonus))

scope IpCantabriaRelief:
  label general_bonus
  definition regional_bonus_amount equals
    available_tax of net_gross_tax, foreign_tax_deduction, ceuta_melilla_bonus
  exception general_bonus
  definition regional_bonus_amount
    under condition liquidable_base > $3,000,000.00
    consequence equals
      if claims_difference_bonus then
        Money.min of (available_tax of net_gross_tax, foreign_tax_deduction, ceuta_melilla_bonus),
          (Money.positive of (net_gross_tax - (Money.positive of itsgf_net_gross_tax)))
      else $0.00

  definition deductions_and_bonuses_amount equals
    let balance equals available_tax of net_gross_tax, foreign_tax_deduction, ceuta_melilla_bonus in
    (Money.positive of net_gross_tax) - balance + regional_bonus_amount
```
