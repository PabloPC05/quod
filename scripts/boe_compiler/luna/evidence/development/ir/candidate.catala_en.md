###### Artículo 37. Tarifa.

La cuota íntegra del impuesto regulada en el artículo 21.1 de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, se obtendrá aplicando sobre la base liquidable los tipos de gravamen que se indican en la siguiente escala:

| Base liquidable – Hasta euros | Cuota íntegra – Euros | Resto base liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 8.000 | 7 |
| 8.000 | 560 | 7.000 | 8 |
| 15.000 | 1.120 | 15.000 | 10 |
| 30.000 | 2.620 | 20.000 | 12 |
| 50.000 | 5.020 | 20.000 | 14 |
| 70.000 | 7.820 | 30.000 | 16 |
| 100.000 | 12.620 | 50.000 | 18 |
| 150.000 | 21.620 | 50.000 | 20 |
| 200.000 | 31.620 | 200.000 | 22 |
| 400.000 | 75.620 | 400.000 | 24 |
| 800.000 | 171.620 | En adelante | 26 |

#### Sección 4.ª Cuota tributaria


```catala-metadata
declaration scope ProgressiveScale:
  input base_amount content money
  output scale_gross_tax content money
```

```catala
scope ProgressiveScale:
  assertion base_amount >= $0
  label standard
  definition scale_gross_tax equals $1.00 * ((decimal of $0) + ((decimal of base_amount) - (decimal of $0)) * 0.07)
  exception standard
  definition scale_gross_tax
    under condition base_amount >= $8000 and base_amount < $15000
    consequence equals $1.00 * ((decimal of $560) + ((decimal of base_amount) - (decimal of $8000)) * 0.08)
  exception standard
  definition scale_gross_tax
    under condition base_amount >= $15000 and base_amount < $30000
    consequence equals $1.00 * ((decimal of $1120) + ((decimal of base_amount) - (decimal of $15000)) * 0.1)
  exception standard
  definition scale_gross_tax
    under condition base_amount >= $30000 and base_amount < $50000
    consequence equals $1.00 * ((decimal of $2620) + ((decimal of base_amount) - (decimal of $30000)) * 0.12)
  exception standard
  definition scale_gross_tax
    under condition base_amount >= $50000 and base_amount < $70000
    consequence equals $1.00 * ((decimal of $5020) + ((decimal of base_amount) - (decimal of $50000)) * 0.14)
  exception standard
  definition scale_gross_tax
    under condition base_amount >= $70000 and base_amount < $100000
    consequence equals $1.00 * ((decimal of $7820) + ((decimal of base_amount) - (decimal of $70000)) * 0.16)
  exception standard
  definition scale_gross_tax
    under condition base_amount >= $100000 and base_amount < $150000
    consequence equals $1.00 * ((decimal of $12620) + ((decimal of base_amount) - (decimal of $100000)) * 0.18)
  exception standard
  definition scale_gross_tax
    under condition base_amount >= $150000 and base_amount < $200000
    consequence equals $1.00 * ((decimal of $21620) + ((decimal of base_amount) - (decimal of $150000)) * 0.2)
  exception standard
  definition scale_gross_tax
    under condition base_amount >= $200000 and base_amount < $400000
    consequence equals $1.00 * ((decimal of $31620) + ((decimal of base_amount) - (decimal of $200000)) * 0.22)
  exception standard
  definition scale_gross_tax
    under condition base_amount >= $400000 and base_amount < $800000
    consequence equals $1.00 * ((decimal of $75620) + ((decimal of base_amount) - (decimal of $400000)) * 0.24)
  exception standard
  definition scale_gross_tax
    under condition base_amount >= $800000
    consequence equals $1.00 * ((decimal of $171620) + ((decimal of base_amount) - (decimal of $800000)) * 0.26)
```

