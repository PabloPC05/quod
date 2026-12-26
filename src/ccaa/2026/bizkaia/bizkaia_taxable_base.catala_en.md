> Module Bizkaia_taxable_base
> Using Fiscal_types

# Norma Foral 13/2013 — Base liquidable general y del ahorro, compensación de bases negativas y pensiones compensatorias (arts. 67, 68 y 69)

```catala-metadata
declaration scope BizkaiaTaxableBase:
  input general_tax_base content money
  input savings_tax_base content money
  # Art. 69: pensiones compensatorias y anualidades por alimentos satisfechas por decisión
  # judicial, distintas de las fijadas en favor de los hijos.
  input compensatory_pension_and_alimony_payments content money
  input payer_and_recipient_live_together content boolean
  # Arts. 70 a 72: reducciones por sistemas de previsión social, ya acotadas por sus límites.
  input social_security_reduction content money
  input disabled_person_reduction content money
  # Art. 73: reducción por tributación conjunta.
  input joint_filing_reduction content money
  # Art. 68: bases liquidables generales negativas de los cuatro ejercicios siguientes.
  input prior_years_negative_general_taxable_base content money
  internal alimony_reduction_in_general_base content money
  internal alimony_reduction_remainder content money
  output general_taxable_base content money
  output savings_taxable_base content money
```

```catala
scope BizkaiaTaxableBase:
  # Art. 67.2: compensatory payments precede social-security and joint-filing reductions.
  definition alimony_reduction_in_general_base equals
    if payer_and_recipient_live_together then $0.00
    else Money.min of (Money.max of $0, compensatory_pension_and_alimony_payments),
      (Money.max of $0, general_tax_base)

  definition alimony_reduction_remainder equals
    if payer_and_recipient_live_together then $0.00
    else (Money.max of $0, compensatory_pension_and_alimony_payments) - alimony_reduction_in_general_base

  definition general_taxable_base equals
    (general_tax_base - alimony_reduction_in_general_base)
      - (Money.min of (Money.max of $0, (social_security_reduction + disabled_person_reduction)),
          Money.max of $0, (general_tax_base - alimony_reduction_in_general_base))
      - (Money.min of (Money.max of $0, joint_filing_reduction),
          Money.max of $0, ((general_tax_base - alimony_reduction_in_general_base)
            - (Money.min of (Money.max of $0, (social_security_reduction + disabled_person_reduction)),
                Money.max of $0, (general_tax_base - alimony_reduction_in_general_base))))
      - (Money.min of (Money.max of $0, prior_years_negative_general_taxable_base),
          Money.max of $0, ((general_tax_base - alimony_reduction_in_general_base)
            - (Money.min of (Money.max of $0, (social_security_reduction + disabled_person_reduction)),
                Money.max of $0, (general_tax_base - alimony_reduction_in_general_base))
            - (Money.min of (Money.max of $0, joint_filing_reduction),
                Money.max of $0, ((general_tax_base - alimony_reduction_in_general_base)
                  - (Money.min of (Money.max of $0, (social_security_reduction + disabled_person_reduction)),
                      Money.max of $0, (general_tax_base - alimony_reduction_in_general_base))))))

  definition savings_taxable_base equals
    Money.max of $0, (savings_tax_base - alimony_reduction_remainder)
```

## Texto legal literal

TÍTULO V BASE LIQUIDABLE Artículo 67. Base liquidable general y del ahorro.

1. La base liquidable estará formada por la suma de la base liquidable general y la base liquidable del ahorro.

2. La base liquidable general será el resultado de practicar en la base imponible general, exclusivamente y por este orden, las siguientes reducciones:

- Primero: Por abono de pensiones compensatorias y anualidades por alimentos.

- Segundo: Por aportaciones y contribuciones a sistemas de previsión social.

- Tercero: Por tributación conjunta.

La aplicación de las reducciones a que se refiere este apartado, no podrá dar lugar a la obtención de una base liquidable general negativa, ni al incremento de la misma.

3. La base liquidable del ahorro será el resultado de disminuir la base imponible del ahorro en el remanente, si lo hubiera, de la reducción prevista en el artículo 69, sin que pueda resultar negativa como consecuencia de tal disminución.

Artículo 68. Compensación de bases liquidables generales negativas.

Si la base liquidable general resultase negativa, su importe podrá ser compensado con los de las bases liquidables generales positivas que se obtengan en los cuatro años siguientes.

La compensación deberá efectuarse en la cuantía máxima que permita cada uno de los ejercicios siguientes y sin que pueda practicarse fuera del plazo a que se refiere el párrafo anterior mediante la acumulación a bases liquidables generales negativas de años posteriores.

El contribuyente deberá acreditar, en su caso, mediante la oportuna justificación documental, la procedencia y cuantía de las bases liquidables generales negativas cuya compensación pretenda cualquiera que sea el ejercicio en que se originaron.

Artículo 69. Reducciones por pensiones compensatorias y anualidades por alimentos.

La base imponible general y, en su caso, la base imponible del ahorro, será objeto de reducción, en los términos señalados en el artículo 67 de esta Norma Foral, en el importe de las cantidades satisfechas en concepto de pensiones compensatorias a favor del cónyuge o pareja de hecho, y anualidades por alimentos, con excepción de las fijadas en favor de los hijos del contribuyente, satisfechas ambas por decisión judicial.

Esta reducción no será de aplicación en el supuesto de que la persona pagadora de las pensiones compensatorias o anualidades por alimentos conviva con la persona perceptora de las mismas.
