> Module Alava_taxable_base

```catala-metadata
declaration scope AlavaTaxableBase:
  # Art. 67. Liquidación individual sin reducción por tributación conjunta.
  input general_tax_base content money
  input savings_tax_base content money
  input judicial_spousal_pension_paid content money
  input judicial_non_child_alimony_paid content money
  input social_security_reduction content money
  input disabled_person_reduction content money
  input prior_years_negative_general_taxable_base content money
  output general_pension_reduction content money
  output savings_pension_reduction content money
  output compensatory_pension_and_alimony_reduction content money
  output applied_social_security_reduction content money
  output general_taxable_base_before_offset content money
  output general_taxable_base content money
  output savings_taxable_base content money
  output unused_negative_general_taxable_base content money
```

## NF-33-2013 · 2123-2151

Artículo 67. Base liquidable general y del ahorro.

1. La base liquidable estará formada por la suma de la base liquidable general y la base liquidable del ahorro.

2. La base liquidable general será el resultado de practicar en la base imponible general, exclusivamente y por este orden, las siguientes reducciones:

Primero. Por abono de pensiones compensatorias y anualidades por alimentos.

Segundo. Por aportaciones y contribuciones a sistemas de previsión social.

Tercero. Por tributación conjunta.

La aplicación de las reducciones a que se refiere este apartado, no podrá dar lugar a la obtención de una base liquidable general negativa, ni al incremento de la misma.

3. La base liquidable del ahorro será el resultado de disminuir la base imponible del ahorro en el remanente, si lo hubiera, de la reducción prevista en el artículo 69, sin que pueda resultar negativa como consecuencia de tal disminución.

Artículo 68. Compensación de bases liquidables generales negativas.

Si la base liquidable general resultase negativa, su importe podrá ser compensado con los de las bases liquidables generales positivas que se obtengan en los cuatro años siguientes.

La compensación deberá efectuarse en la cuantía máxima que permita cada uno de los ejercicios siguientes y sin que pueda practicarse fuera del plazo a que se refiere el párrafo anterior mediante la acumulación a bases liquidables generales negativas de años posteriores.

El contribuyente deberá acreditar, en su caso, mediante la oportuna justificación documental, la procedencia y cuantía de las bases liquidables generales negativas cuya compensación pretenda cualquiera que sea el ejercicio en que se originaron.

Artículo 69. Reducciones por pensiones compensatorias y anualidades por alimentos.

La base imponible general y, en su caso, la base imponible del ahorro, será objeto de reducción, en los términos señalados en el artículo 67 de esta Norma Foral, en el importe de las cantidades satisfechas en concepto de pensiones compensatorias a favor del cónyuge o pareja de hecho, y anualidades por alimentos, con excepción de las fijadas en favor de los hijos del contribuyente, satisfechas ambas por decisión judicial.

Esta reducción no será de aplicación en el supuesto de que la persona pagadora de las pensiones compensatorias o anualidades por alimentos conviva con la persona perceptora de las mismas.

## W2-VI-07 · Reducciones y compensación de bases liquidables

```catala
declaration positive content decimal
  depends on amount content money
  equals Decimal.max of 0.0, (decimal of amount)

scope AlavaTaxableBase:
  definition general_pension_reduction equals
    $1 * (Decimal.min of (positive of general_tax_base),
      ((positive of judicial_spousal_pension_paid) + (positive of judicial_non_child_alimony_paid)))
  definition savings_pension_reduction equals
    let remainder equals (positive of judicial_spousal_pension_paid)
      + (positive of judicial_non_child_alimony_paid) - (decimal of general_pension_reduction) in
    $1 * (Decimal.min of (positive of savings_tax_base), remainder)
  definition compensatory_pension_and_alimony_reduction equals
    general_pension_reduction + savings_pension_reduction
  definition applied_social_security_reduction equals
    $1 * (Decimal.min of ((positive of general_tax_base) - (decimal of general_pension_reduction)),
      ((positive of social_security_reduction) + (positive of disabled_person_reduction)))
  definition general_taxable_base_before_offset equals
    general_tax_base - general_pension_reduction - applied_social_security_reduction

  label offset
  definition general_taxable_base equals
    $1 * (Decimal.max of 0.0, ((decimal of general_taxable_base_before_offset)
      - (positive of prior_years_negative_general_taxable_base)))
  exception offset
  definition general_taxable_base
  under condition general_taxable_base_before_offset < $0
  consequence equals general_taxable_base_before_offset

  definition savings_taxable_base equals
    (Money.max of $0, savings_tax_base) - savings_pension_reduction
  definition unused_negative_general_taxable_base equals
    $1 * (Decimal.max of 0.0, ((positive of prior_years_negative_general_taxable_base)
      - (decimal of general_taxable_base_before_offset)))
```
