> Module Ip_andalucia
> Using Fiscal_types
> Using Fiscal_math

# W7-IPC — Patrimonio autonómico 2026 · Andalucia

Fuente fijada: `sources/ccaa/2026/andalucia/` y `sources/ip_19_1991/2026/BOE-A-1991-14392.md`.

### CCAA_ANDALUCIA 24

###### Artículo 24. Mínimo exento para los contribuyentes con discapacidad.

Cuando el contribuyente tenga la consideración de persona con discapacidad, el mínimo exento en el impuesto sobre el patrimonio se fija en:

a) 1.250.000 euros, si el grado de discapacidad fuera igual o superior al 33% e inferior al 65%.

b) 1.500.000 euros, si el grado de discapacidad fuera igual o superior al 65%.

### CCAA_ANDALUCIA DT 5

###### Disposición transitoria quinta. Régimen aplicable al impuesto sobre el patrimonio durante la vigencia del impuesto temporal de solidaridad de las grandes fortunas.

Mientras esté vigente el impuesto temporal de solidaridad de las grandes fortunas, creado por la Ley 38/2022, de 27 de diciembre, para el establecimiento de gravámenes temporales energético y de entidades de crédito y establecimientos financieros de crédito y por la que se crea el impuesto temporal de solidaridad de las grandes fortunas, y se modifican determinadas normas tributarias, el régimen aplicable al impuesto sobre el patrimonio queda modificado en los siguientes aspectos:

1\. Queda sin efecto la escala de gravamen establecida en el artículo 25 de esta ley.

2\. No será aplicable la bonificación general establecida en el artículo 25 bis de esta ley. En su lugar, el contribuyente podrá aplicar en la cuota resultante del impuesto sobre el patrimonio una bonificación determinada por la diferencia, si la hubiere, entre la total cuota íntegra del propio impuesto, una vez aplicado el límite conjunto establecido en el artículo 31 de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio, y, en su caso, la total cuota íntegra que correspondería al impuesto temporal de solidaridad de las grandes fortunas, una vez aplicado el límite conjunto establecido en el artículo 3. Doce de la Ley 38/2022, de 27 de diciembre.

```catala-metadata
declaration scope IpAndaluciaParameters:
  input disability_level content Fiscal_types.DisabilityLevel
  output regional_minimum_approved content boolean
  output regional_minimum_amount content money
  output regional_scale_approved content boolean
  output regional_scale_brackets content list of Fiscal_math.ScaleBracket

declaration scope IpAndaluciaRelief:
  input net_gross_tax content money
  input foreign_tax_deduction content money
  input ceuta_melilla_bonus content money
  input itsgf_net_gross_tax content money
  input claims_difference_bonus content boolean
  output regional_bonus_amount content money
  output deductions_and_bonuses_amount content money
```

```catala
scope IpAndaluciaParameters:
  definition regional_minimum_approved equals disability_level != None
  definition regional_minimum_amount equals
    if disability_level = AtLeast65 then $1,500,000.00
    else if disability_level = Between33And65 then $1,250,000.00
    else $0.00
  definition regional_scale_approved equals false
  definition regional_scale_brackets equals []
scope IpAndaluciaRelief:
  definition deductions_and_bonuses_amount equals
    Money.min of (Money.max of $0, net_gross_tax),
      ((Money.max of $0, foreign_tax_deduction) + (Money.max of $0, ceuta_melilla_bonus)
        + regional_bonus_amount)
  definition regional_bonus_amount equals
    if claims_difference_bonus
    then Money.min of
      (Money.max of $0, ((Money.max of $0, net_gross_tax)
        - (Money.min of (Money.max of $0, net_gross_tax),
            ((Money.max of $0, foreign_tax_deduction) + (Money.max of $0, ceuta_melilla_bonus))))),
      (Money.max of $0, ((Money.max of $0, net_gross_tax) - (Money.max of $0, itsgf_net_gross_tax)))
    else $0.00
```
