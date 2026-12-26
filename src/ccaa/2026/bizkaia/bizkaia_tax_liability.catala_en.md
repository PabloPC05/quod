> Module Bizkaia_tax_liability
> Using Fiscal_types

```catala-metadata
declaration scope BizkaiaTaxLiability:
  # Art. 77: minoración de 1.615 euros por declaración. Art. 78: cuota líquida nunca negativa.
  input gross_tax content money
  input general_scale_gross_tax content money
  input total_deductions content money
  internal general_scale_after_reduction content money
  output gross_tax_after_reduction content money
  output net_tax content money
```

## Artículos 77 y 78. Minoración de cuota y cuota líquida

Los y las contribuyentes aplicarán una minoración de cuota de 1.615 euros por cada declaración, conforme a lo previsto en el artículo 74 de esta Norma Foral.

1. Se entenderá por cuota líquida la cantidad resultante de minorar la cuota íntegra en el importe de las deducciones que procedan de las previstas en este Título, así como las que expresamente se indiquen en Norma Foral.

2. En ningún caso la cuota líquida podrá ser negativa.

## Implementación

```catala
scope BizkaiaTaxLiability:
  definition general_scale_after_reduction equals
    Money.max of $0, (general_scale_gross_tax - $1,615.00)
  definition gross_tax_after_reduction equals
    gross_tax - general_scale_gross_tax + general_scale_after_reduction
  label net_tax_rule_art_78_1
  definition net_tax equals
    $1.00 * ((decimal of gross_tax_after_reduction)
      - (decimal of (Money.max of $0, total_deductions)))
  label non_negative_net_tax_rule_art_78_2
  exception net_tax_rule_art_78_1
  definition net_tax
  under condition (gross_tax_after_reduction - total_deductions) < $0
  consequence equals $0
```
