> Module Ip_aragon
> Using Fiscal_types
> Using Fiscal_math

# W7-IPC — Patrimonio autonómico 2026 · Aragon

Fuente fijada: `sources/ccaa/2026/aragon/` y `sources/ip_19_1991/2026/BOE-A-1991-14392.md`.

### CCAA_ARAGON 150-1

###### Artículo 150-1. Bonificación de los patrimonios especialmente protegidos de contribuyentes con discapacidad.

Los contribuyentes de este impuesto que sean titulares del patrimonio protegido regulado en la Ley 41/2003, de 18 de noviembre, de protección patrimonial de las personas con discapacidad y de modificación del Código Civil, de la Ley de Enjuiciamiento Civil y de la Normativa Tributaria con esta finalidad, podrán aplicarse una bonificación del 99 por 100 en la parte de la cuota que proporcionalmente corresponda a los bienes o derechos incluidos en dicho patrimonio con un límite de 300.000 euros; para el resto del patrimonio, no cabrá bonificación alguna.

### CCAA_ARAGON 150-2

###### Artículo 150-2. Mínimo exento.

En el supuesto de obligación personal por el Impuesto sobre el Patrimonio, la base imponible se reducirá, en concepto de mínimo exento, en 700.000 euros.

```catala-metadata
declaration scope IpAragonParameters:
  output regional_minimum_approved content boolean
  output regional_minimum_amount content money
  output regional_scale_approved content boolean
  output regional_scale_brackets content list of Fiscal_math.ScaleBracket

declaration scope IpAragonRelief:
  input net_gross_tax content money
  input foreign_tax_deduction content money
  input ceuta_melilla_bonus content money
  input net_wealth content money
  input protected_assets_value content money
  output regional_bonus_amount content money
  output deductions_and_bonuses_amount content money
```

```catala
scope IpAragonParameters:
  definition regional_minimum_approved equals true
  definition regional_minimum_amount equals $700,000.00
  definition regional_scale_approved equals false
  definition regional_scale_brackets equals
    []
scope IpAragonRelief:
  definition regional_bonus_amount equals
    money of
      (((decimal of (Money.max of $0, net_gross_tax))
        - (decimal of (Money.min of (Money.max of $0, net_gross_tax),
            ((Money.max of $0, foreign_tax_deduction) + (Money.max of $0, ceuta_melilla_bonus)))))
        * (if net_wealth <= $0 then 0.0
          else if (decimal of (Money.min of $300,000.00, Money.max of $0, protected_assets_value)) >= (decimal of net_wealth) then 1.0
          else (decimal of (Money.min of $300,000.00, Money.max of $0, protected_assets_value)) / (decimal of net_wealth))
        * 99%)
  definition deductions_and_bonuses_amount equals
    Money.min of (Money.max of $0, net_gross_tax),
      ((Money.max of $0, foreign_tax_deduction) + (Money.max of $0, ceuta_melilla_bonus)
        + regional_bonus_amount)
```
