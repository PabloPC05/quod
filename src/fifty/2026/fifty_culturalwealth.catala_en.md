> Module Fifty_culturalwealth

# F50-36

`sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:916-925`

###### Artículo 9 bis. Bonificación para los bienes de consumo cultural.

Se establece una bonificación autonómica del 90 % de la parte proporcional de la cuota que corresponda a la titularidad de pleno dominio de los bienes de consumo cultural a los cuales hace referencia al artículo 5 de la Ley 3/2015, de 23 de marzo, por la que la que se regula el consumo cultural y el mecenazgo cultural, científico y de desarrollo tecnológico, y se establecen medidas tributarias.

    > <small>Se añade por la disposición final 2.2 de la Ley 3/2015, de 23 de marzo. [Ref. BOE-A-2015-4331#dfsegunda-2](https://www.boe.es/buscar/doc.php?id=BOE-A-2015-4331).</small>

### CAPÍTULO III. Impuesto sobre transmisiones patrimoniales y actos jurídicos documentados

#### Sección 1.ª Transmisiones patrimoniales onerosas

```catala-metadata
declaration scope FiftyCulturalWealth:
  input gross_tax content money
  input full_ownership content boolean
  input qualifying_cultural_goods content boolean
  output relief_amount content money

```

```catala
scope FiftyCulturalWealth:
  label article_amount
  definition relief_amount equals
    if (gross_tax > $0) and (full_ownership and qualifying_cultural_goods)
    then $1.00 * ((decimal of gross_tax) * 0.90000) else $0
```
