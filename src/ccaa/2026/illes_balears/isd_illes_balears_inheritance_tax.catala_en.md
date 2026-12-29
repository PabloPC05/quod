> Module Isd_illes_balears_inheritance_tax
> Using Fiscal_types
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# W8-IB-16 · ISD 2026 · Illes Balears · Sucesiones · líquida e ingreso

## `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1601-1603`

###### Artículo 37. Cuota líquida.

En las adquisiciones por causa de muerte, la cuota líquida será el resultado de aplicar sobre la cuota bonificada las deducciones estatales que procedan y, posteriormente, las establecidas en esta subsección.

## `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1611-1613`

###### Artículo 39. Cuota a ingresar.

La cuota a ingresar en las adquisiciones por causa de muerte estará constituida por la cuota líquida minorada, en su caso, por el importe de las liquidaciones parciales reguladas en el artículo 35 de la Ley del Impuesto sobre Sucesiones y Donaciones y por otros ingresos a cuenta que se hayan practicado de acuerdo con la normativa del impuesto.

```catala-metadata
declaration scope BalearicIslandsIsdInheritanceTax:
  input tax_after_bonuses content money
  input state_deductions content money
  input partial_assessments content money
  input payments_on_account content money
  output net_tax content money
  output tax_payable content money
```

```catala
scope BalearicIslandsIsdInheritanceTax:
  definition net_tax equals
    money of (Decimal.max of 0.0, ((decimal of tax_after_bonuses) - (decimal of state_deductions)))

  definition tax_payable equals
    money of ((decimal of net_tax) - (decimal of partial_assessments) - (decimal of payments_on_account))
```
