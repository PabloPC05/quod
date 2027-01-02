> Module Ip_castilla_la_mancha
> Using Fiscal_types
> Using Fiscal_math

# W7-IPC — Patrimonio autonómico 2026 · Castilla La Mancha

Fuente fijada: `sources/ccaa/2026/castilla_la_mancha/` y `sources/ip_19_1991/2026/BOE-A-1991-14392.md`.

### IP 28

###### Artículo 28. Base liquidable.

Uno. En el supuesto de obligación personal, la base imponible se reducirá, en concepto de mínimo exento, en el importe que haya sido aprobado por la Comunidad Autónoma.

Dos. Si la Comunidad Autónoma no hubiese regulado el mínimo exento a que se refiere el apartado anterior, la base imponible se reducirá en 700.000 euros.

Tres. El mínimo exento señalado en el apartado anterior será aplicable en el caso de sujetos pasivos no residentes que tributen por obligación personal de contribuir y a los sujetos pasivos sometidos a obligación real de contribuir.

### IP 30

###### Artículo 30. Cuota íntegra.

La base liquidable del Impuesto será gravada a los tipos de la siguiente escala:

1\. La base liquidable del impuesto será gravada a los tipos de la escala que haya sido aprobada por la Comunidad Autónoma.

2\. Si la Comunidad Autónoma no hubiese aprobado la escala a que se refiere el apartado anterior, la base liquidable del Impuesto será gravada a los tipos de la siguiente escala:

| Base liquidable – Hasta euros | Cuota – Euros | Resto Base liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0,00 167.129,45 334.252,88 668.499,75 1.336.999,51 2.673.999,01 5.347.998,03 10.695.996,06 | 0,00 334,26 835,63 2.506,86 8.523,36 25.904,35 71.362,33 183.670,29 | 167.129,45 167.123,43 334.246,87 668.499,76 1.336.999,50 2.673.999,02 5.347.998,03 En adelante | 0,2 0,3 0,5 0,9 1,3 1,7 2,1 3,5 |

3\. En el caso de obligación real de contribuir, la tarifa aplicable será la establecida en el apartado anterior. La misma tarifa será aplicable en el caso de sujetos pasivos no residentes que tributen por obligación personal de contribuir.

### IP 33.2

###### Artículo 33. Bonificación de la cuota en Ceuta y Melilla.

Uno. Si entre los bienes o derechos de contenido económico computados para la determinación de la base imponible figurase alguno situado o que debiera ejercitarse o cumplirse en Ceuta y Melilla y sus dependencias, se bonificará en el 75 por ciento la parte de la cuota que proporcionalmente corresponda a los mencionados bienes o derechos.

La anterior bonificación no será de aplicación a los no residentes en dichas ciudades, salvo por lo que se refiera a valores representativos del capital social de entidades jurídicas domiciliadas y con objeto social en las citadas ciudades o cuando se trate de establecimientos permanentes situados en las mismas.

Dos. La Comunidad Autónoma, de acuerdo con lo previsto en la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias, podrá establecer deducciones en este impuesto, que resultarán compatibles con las establecidas por el Estado sin que puedan suponer su modificación, aplicándose con posterioridad a las estatales.

```catala-metadata
declaration scope IpCastillaLaManchaParameters:
  output regional_minimum_approved content boolean
  output regional_minimum_amount content money
  output regional_scale_approved content boolean
  output regional_scale_brackets content list of Fiscal_math.ScaleBracket

declaration scope IpCastillaLaManchaStateRelief:
  input net_gross_tax content money
  input foreign_tax_deduction content money
  input ceuta_melilla_bonus content money
  output deductions_and_bonuses_amount content money
```

```catala
scope IpCastillaLaManchaParameters:
  definition regional_minimum_approved equals false
  definition regional_minimum_amount equals $0.00
  definition regional_scale_approved equals false
  definition regional_scale_brackets equals
    []
scope IpCastillaLaManchaStateRelief:
  definition deductions_and_bonuses_amount equals
    Money.min of (Money.max of $0, net_gross_tax),
      ((Money.max of $0, (Money.max of $0, foreign_tax_deduction)) + (Money.max of $0, ceuta_melilla_bonus))

```
