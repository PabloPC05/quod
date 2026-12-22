###### Artículo 13 bis. Escala autonómica del Impuesto sobre la Renta de las Personas Físicas.

La escala autonómica del Impuesto sobre la Renta de las Personas Físicas aplicable a la base liquidable general es la siguiente:

|  |  |  |  |
| --- | --- | --- | --- |
| Base liquidable – Hasta euros | Cuota íntegra – Euros | Resto base liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| 0 | 0 | 12.450,00 | 9,50 |
| 12.450,00 | 1.182,75 | 7.750,00 | 12,00 |
| 20.200,00 | 2.112,75 | 15.000,00 | 15,00 |
| 35.200,00 | 4.362,75 | 24.800,00 | 18,50 |
| 60.000,00 | 8.950,75 | En adelante | 22,50 |

> <small>Se añade por el art. 1 de la Ley 9/2014, de 4 de diciembre. [Ref. BOE-A-2015-1628](https://www.boe.es/buscar/doc.php?id=BOE-A-2015-1628).</small>




```catala-metadata
declaration scope ProgressiveScale:
  input base_amount content money
  output scale_gross_tax content money
```

```catala
scope ProgressiveScale:
  assertion base_amount >= $0
  label standard
  definition scale_gross_tax equals $1.00 * ((decimal of $0) + ((decimal of base_amount) - (decimal of $0)) * 0.095)
  exception standard
  definition scale_gross_tax
    under condition base_amount >= $12450.00 and base_amount < $20200.00
    consequence equals $1.00 * ((decimal of $1182.75) + ((decimal of base_amount) - (decimal of $12450.00)) * 0.12)
  exception standard
  definition scale_gross_tax
    under condition base_amount >= $20200.00 and base_amount < $35200.00
    consequence equals $1.00 * ((decimal of $2112.75) + ((decimal of base_amount) - (decimal of $20200.00)) * 0.15)
  exception standard
  definition scale_gross_tax
    under condition base_amount >= $35200.00 and base_amount < $60000.00
    consequence equals $1.00 * ((decimal of $4362.75) + ((decimal of base_amount) - (decimal of $35200.00)) * 0.185)
  exception standard
  definition scale_gross_tax
    under condition base_amount >= $60000.00
    consequence equals $1.00 * ((decimal of $8950.75) + ((decimal of base_amount) - (decimal of $60000.00)) * 0.225)
```

