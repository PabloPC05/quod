> Module Bizkaia_tax_liability
> Using Fiscal_types

Artículo 77. Minoración de cuota.

Los y las contribuyentes aplicarán una minoración de cuota de 1.615 euros por cada declaración, conforme a lo previsto en el artículo 74 de esta Norma Foral.

TÍTULO VII CUOTA LÍQUIDA Y DEDUCCIONES CAPÍTULO I CUOTA LÍQUIDA

Artículo 78. Concepto de cuota líquida.

1. Se entenderá por cuota líquida la cantidad resultante de minorar la cuota íntegra en el importe de las deducciones que procedan de las previstas en este Título, así como las que expresamente se indiquen en Norma Foral.

2. En ningún caso la cuota líquida podrá ser negativa.

CAPÍTULO II DEDUCCIONES FAMILIARES Y PERSONALES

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

```catala
scope BizkaiaTaxLiability:
  internal general_scale_after_reduction content money equals Money.max of ($0, money of (decimal of general_scale_gross_tax - 1615.0))
  output gross_tax_after_reduction content money equals money of (decimal of gross_tax - decimal of general_scale_gross_tax + decimal of general_scale_after_reduction)
  output net_tax content money equals Money.max of ($0, money of (decimal of gross_tax_after_reduction - decimal of total_deductions))
```
