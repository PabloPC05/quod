> Module Isd_cantabria_multiplier
> Using Isd_state_tariff_and_tax

# W8-CB-05 · ISD 2026 · Cantabria · patrimonio preexistente y cuota corregida

## `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md:759-787`

###### Artículo 7. Cuantías y coeficientes del patrimonio preexistente.

1\. De acuerdo con lo previsto en el 48.1.c) de la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias, y en orden a la aplicación de lo dispuesto en el artículo 22.1 de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, las cuantías y coeficientes del patrimonio preexistente se regirán por lo dispuesto en este artículo.

2\. La cuota tributaria se obtendrá aplicando a la cuota íntegra el siguiente coeficiente multiplicador, en función de la cuantía del patrimonio preexistente y del grupo de parentesco establecido en el artículo 4.1 de la presente Ley.

### Patrimonio preexistente

|  |  |  |  |
| --- | --- | --- | --- |
| Euros | Grupos I y II | Grupo III | Grupo IV |
| De 0 a 403.000 | 1,0000 | 1,5882 | 2,0000 |
| De 403.000,01 a 2.007.000 | 1,0500 | 1,6676 | 2,1000 |
| De 2.007.000,01 a 4.020.000 | 1,1000 | 1,7471 | 2,2000 |
| Más de 4.020.000 | 1,2000 | 1,9059 | 2,4000 |

Cuando la diferencia entre la cuota tributaria obtenida por la aplicación del coeficiente multiplicador que corresponda y la que resultaría de aplicar a la misma cuota íntegra el coeficiente multiplicador inmediato inferior sea mayor que la que existe entre el importe del patrimonio preexistente tenido en cuenta para la liquidación y el importe máximo del tramo de patrimonio preexistente que motivaría la aplicación del citado coeficiente multiplicador inferior, aquella se reducirá en el importe del exceso. En los casos de seguros sobre la vida se aplicará el coeficiente que corresponde al patrimonio preexistente del beneficiario y al grupo en que por su parentesco con el contratante estuviese encuadrado. En los seguros colectivos contratados por las empresas a favor de sus empleados se estará al coeficiente que corresponda al patrimonio preexistente del beneficiario y al grado de parentesco entre este y el asegurado. Si no fuesen conocidos los causahabientes en una sucesión, se aplicará el coeficiente establecido para los colaterales de cuarto grado y extraños cuando el patrimonio preexistente exceda de 4.020.000 euros, sin perjuicio de la devolución que proceda una vez que aquellos fuesen conocidos.

3\. En la valoración del patrimonio preexistente del contribuyente se aplicarán las siguientes reglas:

a) La valoración se realizará conforme a las reglas del Impuesto sobre el Patrimonio.

b) Cuando se trate de adquisiciones «mortis causa», se excluirá el valor de los bienes y derechos por cuya adquisición se haya satisfecho el impuesto como consecuencia de una donación anterior realizada por el causante. La misma regla se aplicará en el caso de acumulación de donaciones.

c) En el patrimonio preexistente se incluirá el valor de los bienes y derechos que el cónyuge que hereda perciba como consecuencia de la disolución de la sociedad conyugal.

4\. En el caso de obligación real de contribuir, el coeficiente multiplicador será el establecido en el apartado 2 anterior. El mismo coeficiente multiplicador será aplicable en el supuesto de obligación personal de contribuir, en los casos de donación de bienes inmuebles situados en el extranjero o cuando el sujeto pasivo o el causante fuesen no residentes en territorio español.

5\. A efectos de la aplicación de las cuantías y los coeficientes del patrimonio preexistente regulados en este artículo, se asimilarán a los descendientes incluidos en el Grupo II a aquellas personas llamadas a la herencia y pertenecientes a los Grupos III y IV, vinculadas al causante con discapacidad como tutor o curador o guardador de hecho judicialmente declarados, o, en este último caso, reconocido administrativamente, protocolizada dicha figura a instancia del causante o que acredite la convivencia con el causante al menos los dos años inmediatamente anteriores a su fallecimiento.

```catala-metadata
declaration scope IsdCantabriaMultiplier:
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input preexisting_wealth content money
  input unknown_heirs content boolean
  input reduced_taxable_base content money
  input theoretical_taxable_base content money
  input gross_tax content money
  output multiplier_coefficient content decimal
  output tax_with_multiplier content money
  output excess_reduction content money
  output theoretical_tax_liability content money
  output tax_liability content money
```

```catala
declaration positive content decimal
  depends on amount content money
  equals Decimal.max of 0.0, (decimal of amount)

declaration coefficient content decimal
  depends on kinship content Isd_state_tariff_and_tax.IsdRelationshipGroup, wealth content money
  equals
    if wealth <= $403,000 then
      (if kinship = GroupIV then 2.0000 else if kinship = GroupIII then 1.5882 else 1.0000)
    else if wealth <= $2,007,000 then
      (if kinship = GroupIV then 2.1000 else if kinship = GroupIII then 1.6676 else 1.0500)
    else if wealth <= $4,020,000 then
      (if kinship = GroupIV then 2.2000 else if kinship = GroupIII then 1.7471 else 1.1000)
    else
      (if kinship = GroupIV then 2.4000 else if kinship = GroupIII then 1.9059 else 1.2000)

declaration excess content decimal
  depends on kinship content Isd_state_tariff_and_tax.IsdRelationshipGroup, wealth content money,
    provisional content boolean, gross content money, rate content decimal
  equals
    if provisional or wealth <= $403,000 then 0.0
    else
      let ceiling equals
        if wealth <= $2,007,000 then $403,000
        else if wealth <= $4,020,000 then $2,007,000
        else $4,020,000
      in
      let increase equals (positive of gross) * (rate - (coefficient of kinship, ceiling)) in
      Decimal.max of 0.0, (increase - ((decimal of wealth) - (decimal of ceiling)))

declaration corrected_tax content decimal
  depends on kinship content Isd_state_tariff_and_tax.IsdRelationshipGroup, wealth content money,
    provisional content boolean, gross content money, rate content decimal
  equals (positive of gross) * rate - (excess of kinship, wealth, provisional, gross, rate)

scope IsdCantabriaMultiplier:
  label identified_heirs
  definition multiplier_coefficient equals
    coefficient of relationship_group, preexisting_wealth

  exception identified_heirs
  definition multiplier_coefficient under condition unknown_heirs
  consequence equals 2.4000

  definition tax_with_multiplier equals
    money of ((positive of gross_tax) * multiplier_coefficient)

  definition excess_reduction equals
    money of (excess of relationship_group, preexisting_wealth, unknown_heirs, gross_tax,
      multiplier_coefficient)

  definition theoretical_tax_liability equals
    money of (corrected_tax of relationship_group, preexisting_wealth, unknown_heirs,
      gross_tax, multiplier_coefficient)

  definition tax_liability equals
    if theoretical_taxable_base <= $0 then $0
    else money of ((corrected_tax of relationship_group, preexisting_wealth, unknown_heirs,
      gross_tax, multiplier_coefficient) * (positive of reduced_taxable_base)
      / (decimal of theoretical_taxable_base))
```
