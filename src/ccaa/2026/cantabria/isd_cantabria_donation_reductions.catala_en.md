> Module Isd_cantabria_donation_reductions

# W8-CB-03 · ISD 2026 · Cantabria · donaciones · mejoras y patrimonio protegido

## `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md:641-659`

B) Adquisiciones “inter vivos”.

1\. Mejora reducción por adquisición de empresa, negocio o participaciones: Las adquisiciones de participaciones ínter vivos, a favor de familiares hasta el cuarto grado, de una empresa individual, de un negocio profesional, incluidos los relacionados con la producción y comercialización en el sector ganadero, agrario o pesquero, o de participaciones en entidades del donante a los que sea de aplicación la exención regulada en el apartado octavo del artículo 4 de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio, se aplicará una reducción en la base imponible para determinar la liquidable del 99 por ciento del valor de adquisición. Requisitos:

a) Que el donante tuviese sesenta y cinco o más años o se encontrase en situación de incapacidad permanente, en grado de absoluta o gran invalidez.

b) En cuanto al donatario, deberá mantener lo adquirido y tener derecho a la exención en el Impuesto sobre el Patrimonio durante los cinco años siguientes a la fecha de la escritura pública de donación, salvo que falleciera dentro de este plazo. Asimismo, el donatario no podrá realizar actos de disposición y operaciones societarias que, directa o indirectamente, puedan dar lugar a una minoración sustancial del valor de la adquisición.

En estos mismos supuestos de adquisición “inter vivos” de una empresa o negocio profesional señalados en este artículo, cuando no existan familiares adquirentes hasta el cuarto grado, y con los mismos requisitos recogidos en el precepto anterior, tendrán derecho a la reducción del 99 por ciento en la base imponible los donatarios extraños.

En el caso de no cumplirse los requisitos a que se refiere el presente apartado, deberá pagarse la parte del impuesto que se hubiere dejado de ingresar como consecuencia de la reducción practicada y los intereses de demora.

2\. Mejora en la reducción por adquisición de bienes del patrimonio histórico español o del patrimonio histórico o cultural de las CC.AA: Las donaciones a favor del cónyuge, descendientes o adoptados, de los bienes comprendidos en los apartados uno, dos y tres del artículo 4.º de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio, en cuanto integrantes del Patrimonio Histórico Español o del Patrimonio Histórico o Cultural de las Comunidades Autónomas, gozarán de una reducción en la base imponible de un 95 por ciento, siempre que se cumplan los requisitos señalados en el apartado anterior.

El incumplimiento de los requisitos exigidos llevará consigo el pago del impuesto dejado de ingresar y los correspondientes intereses de demora.

3\. Reducción propia por aportaciones realizadas al patrimonio protegido de las personas con discapacidad: En las aportaciones realizadas al patrimonio protegido de las personas con discapacidad regulado en la Ley 41/2003, de 18 de noviembre, de Protección Patrimonial de las Personas con Discapacidad y de Modificación del Código Civil, de la Ley de Enjuiciamiento Civil y de la Normativa Tributaria, se aplicará una reducción del 100 por ciento de la base imponible, a la parte que, por exceder del importe máximo fijado por la ley para tener la consideración de rendimientos del trabajo personal para el contribuyente con discapacidad, quede sujeta al Impuesto sobre Sucesiones y Donaciones. El importe de la base imponible sujeta a reducción no excederá de 100.000 euros.

La aplicación de la presente reducción queda condicionada a que las aportaciones cumplan los requisitos y formalidades establecidos por la citada Ley 41/2003, de 18 de noviembre.

```catala-metadata
declaration scope IsdCantabriaDonationReductions:
  input taxable_base content money
  input donor_completed_age content integer
  input donor_permanent_absolute_or_greater_disability content boolean
  input exempt_business_value content money
  input relative_through_fourth_degree content boolean
  input no_family_acquirers content boolean
  input unrelated_donee content boolean
  input is_shareholding content boolean
  input business_retention_met content boolean
  input historical_heritage_value content money
  input spouse_descendant_or_adopted content boolean
  input heritage_retention_met content boolean
  input protected_contribution_subject_to_isd content money
  input protected_assets_formalities_met content boolean
  input accumulated_previous_taxable_bases content money
  output family_business_reduction content money
  output historical_heritage_reduction content money
  output protected_assets_reduction content money
  output reduced_taxable_base content money
  output theoretical_taxable_base content money
```

```catala
declaration positive content decimal
  depends on amount content money
  equals Decimal.max of 0.0, (decimal of amount)

declaration family_business_reduction_exact content decimal
  depends on donor_completed_age content integer,
    donor_permanent_absolute_or_greater_disability content boolean,
    exempt_business_value content money,
    relative_through_fourth_degree content boolean,
    no_family_acquirers content boolean,
    unrelated_donee content boolean,
    is_shareholding content boolean,
    business_retention_met content boolean
  equals
    if (donor_completed_age >= 65 or donor_permanent_absolute_or_greater_disability) and
       business_retention_met and
       (relative_through_fourth_degree or
        (no_family_acquirers and unrelated_donee and (not is_shareholding)))
    then (positive of exempt_business_value) * 99%
    else 0.0

declaration historical_heritage_reduction_exact content decimal
  depends on donor_completed_age content integer,
    donor_permanent_absolute_or_greater_disability content boolean,
    historical_heritage_value content money,
    spouse_descendant_or_adopted content boolean,
    heritage_retention_met content boolean
  equals
    if (donor_completed_age >= 65 or donor_permanent_absolute_or_greater_disability) and
       spouse_descendant_or_adopted and heritage_retention_met
    then (positive of historical_heritage_value) * 95%
    else 0.0

scope IsdCantabriaDonationReductions:
  assertion donor_completed_age >= 0
  assertion not (unrelated_donee and (relative_through_fourth_degree or spouse_descendant_or_adopted))

  definition protected_assets_reduction equals
    if protected_assets_formalities_met
    then Money.min of $100,000, (Money.positive of protected_contribution_subject_to_isd)
    else $0

  definition family_business_reduction equals
    money of (family_business_reduction_exact of donor_completed_age,
        donor_permanent_absolute_or_greater_disability, exempt_business_value,
        relative_through_fourth_degree, no_family_acquirers, unrelated_donee,
        is_shareholding, business_retention_met)

  definition historical_heritage_reduction equals
    money of (historical_heritage_reduction_exact of donor_completed_age,
        donor_permanent_absolute_or_greater_disability, historical_heritage_value,
        spouse_descendant_or_adopted, heritage_retention_met)

  # Los desgloses monetarios son salidas de presentación (ADR 003 §3.d).
  definition reduced_taxable_base equals
    money of (Decimal.max of 0.0,
      ((decimal of taxable_base) - (decimal of protected_assets_reduction)
       - (family_business_reduction_exact of donor_completed_age,
        donor_permanent_absolute_or_greater_disability, exempt_business_value,
        relative_through_fourth_degree, no_family_acquirers, unrelated_donee,
        is_shareholding, business_retention_met)
       - (historical_heritage_reduction_exact of donor_completed_age,
        donor_permanent_absolute_or_greater_disability, historical_heritage_value,
        spouse_descendant_or_adopted, heritage_retention_met)))

  definition theoretical_taxable_base equals
    money of ((decimal of reduced_taxable_base) + (positive of accumulated_previous_taxable_bases))
```
