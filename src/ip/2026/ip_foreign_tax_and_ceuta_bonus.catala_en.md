> Module Ip_foreign_tax_and_ceuta_bonus
> Using Fiscal_types
> Using Fiscal_math

# W5-IP-18 — Deducción por impuestos satisfechos en el extranjero y bonificación de la cuota en Ceuta y Melilla

```catala-metadata
# Arts. 32 y 33 de la Ley 19/1991: deducción por impuestos satisfechos en el extranjero, con el tipo
# medio efectivo del apartado 2, y bonificación del 75 por ciento de la parte de la cuota que
# proporcionalmente corresponda a bienes situados en Ceuta y Melilla.
declaration scope IpForeignTaxDeduction:
  # Art. 32.1.a) LIP: «El importe efectivo de lo satisfecho en el extranjero, por razón de gravamen
  # de carácter personal que afecte a los elementos patrimoniales computados en el Impuesto».
  input foreign_tax_paid content money
  # Art. 32.2 LIP: «el resultado de multiplicar por 100 el cociente obtenido de dividir la cuota
  # íntegra resultante de la aplicación de la escala por la base liquidable».
  input gross_tax content money
  input liquidable_base content money
  # Art. 32.1.b) LIP: «El resultado de aplicar el tipo medio efectivo del Impuesto a la parte de base
  # liquidable gravada en el extranjero».
  input foreign_taxed_liquidable_base content money
  # Art. 32.1 LIP: «sin perjuicio de lo que se disponga en los Tratados o Convenios Internacionales».
  input international_treaty_provides_otherwise content boolean
  # El resultado cuantificado conforme al tratado aplicable entra del llamador porque el texto de
  # la LIP no fija esa regla. Se usa solo cuando el indicador anterior es true.
  input treaty_deduction_amount content money
  output effective_average_rate content decimal
  output deduction_amount content money

declaration scope IpCeutaMelillaBonus:
  # Art. 33.uno LIP: bienes «situado o que debiera ejercitarse o cumplirse en Ceuta y Melilla y sus
  # dependencias», y el total computado para la parte proporcional de la cuota.
  input ceuta_melilla_assets_value content money
  input total_computable_assets_value content money
  input gross_tax content money
  # Art. 33.uno, párr. 2 LIP: «La anterior bonificación no será de aplicación a los no residentes en
  # dichas ciudades, salvo por lo que se refiera a valores representativos del capital social de
  # entidades jurídicas domiciliadas y con objeto social en las citadas ciudades o cuando se trate
  # de establecimientos permanentes situados en las mismas».
  input taxpayer_resides_in_city content boolean
  input shares_or_permanent_establishment_in_city content boolean
  output asset_share content decimal
  output bonus_amount content money
```

###### Artículo 32. Impuestos satisfechos en el extranjero.

1\. En el caso de obligación personal de contribuir y sin perjuicio de lo que se disponga en los Tratados o Convenios Internacionales, de la cuota de este Impuesto se deducirá, por razón de bienes que radiquen y derechos que pudieran ejercitarse o hubieran de cumplirse fuera de España, la cantidad menor de las dos siguientes:

a) El importe efectivo de lo satisfecho en el extranjero, por razón de gravamen de carácter personal que afecte a los elementos patrimoniales computados en el Impuesto.

b) El resultado de aplicar el tipo medio efectivo del Impuesto a la parte de base liquidable gravada en el extranjero.

2\. Se entenderá por tipo medio efectivo de gravamen, el resultado de multiplicar por 100 el cociente obtenido de dividir la cuota íntegra resultante de la aplicación de la escala por la base liquidable. El tipo medio efectivo de gravamen se expresará con dos decimales.

3\. La Comunidad Autónoma, de acuerdo con lo previsto en la Ley 21/2001, de 27 de diciembre, por la que se regulan las medidas fiscales y administrativas del nuevo sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, podrá establecer deducciones en este impuesto, que resultarán compatibles con las establecidas por el Estado sin que puedan suponer su modificación, aplicándose con posterioridad a las estatales.

###### Artículo 33. Bonificación de la cuota en Ceuta y Melilla.

Uno. Si entre los bienes o derechos de contenido económico computados para la determinación de la base imponible figurase alguno situado o que debiera ejercitarse o cumplirse en Ceuta y Melilla y sus dependencias, se bonificará en el 75 por ciento la parte de la cuota que proporcionalmente corresponda a los mencionados bienes o derechos.

La anterior bonificación no será de aplicación a los no residentes en dichas ciudades, salvo por lo que se refiera a valores representativos del capital social de entidades jurídicas domiciliadas y con objeto social en las citadas ciudades o cuando se trate de establecimientos permanentes situados en las mismas.

Dos. La Comunidad Autónoma, de acuerdo con lo previsto en la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias, podrá establecer deducciones en este impuesto, que resultarán compatibles con las establecidas por el Estado sin que puedan suponer su modificación, aplicándose con posterioridad a las estatales.

```catala
scope IpForeignTaxDeduction:
  definition effective_average_rate equals
    if liquidable_base <= $0 then 0.0
    else
      Decimal.round_to_decimal of
        (100.0 * ((decimal of (Money.max of $0, gross_tax)) / (decimal of liquidable_base))), 2

  # Art. 32.1 LIP: «sin perjuicio de lo que se disponga en los Tratados o Convenios Internacionales».
  # Art. 32.1 LIP: aplicar el resultado del convenio cuando exista una regla distinta; en otro caso,
  # aplicar el límite doméstico de las letras a) y b).
  definition deduction_amount equals
    if international_treaty_provides_otherwise then Money.max of $0, treaty_deduction_amount
    else
      money of
        (Decimal.min of
          (decimal of (Money.max of $0, foreign_tax_paid)),
          ((decimal of (Money.max of $0, foreign_taxed_liquidable_base))
            * effective_average_rate / 100.0))

scope IpCeutaMelillaBonus:
  definition asset_share equals
    if total_computable_assets_value <= $0 then 0.0
    else
      (decimal of (Money.max of $0, ceuta_melilla_assets_value))
        / (decimal of total_computable_assets_value)

  label ceuta_melilla_bonus_resident_rule_art_33_1
  definition bonus_amount equals $0
  exception ceuta_melilla_bonus_resident_rule_art_33_1
  definition bonus_amount
  under condition taxpayer_resides_in_city
  consequence equals
    money of
      ((decimal of (Money.max of $0, gross_tax)) * asset_share * 75%)

  label ceuta_melilla_bonus_qualifying_nonresident_exception_art_33_1
  exception ceuta_melilla_bonus_resident_rule_art_33_1
  definition bonus_amount
  under condition shares_or_permanent_establishment_in_city
  consequence equals
    money of
      ((decimal of (Money.max of $0, gross_tax)) * asset_share * 75%)
```
