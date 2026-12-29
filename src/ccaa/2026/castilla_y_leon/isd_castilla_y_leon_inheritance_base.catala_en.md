> Module Isd_castilla_y_leon_inheritance_base
> Using Fiscal_types
> Using Isd_state_tariff_and_tax

# W8-CL-04 · ISD 2026 · Castilla y León · Sucesiones · reducciones personales y complemento

## `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md:544-548`

###### Artículo 12. Reducción por discapacidad.

1\. En las adquisiciones por personas con discapacidad física, psíquica o sensorial, con un grado de discapacidad igual o superior al 33 por 100 e inferior al 65 por 100 se aplicará una reducción de 125.000 euros. La reducción será de 225.000 euros para aquellas personas que acrediten un grado de discapacidad igual o superior al 65 por 100.

2\. Esta reducción se aplicará además de las que pudieran corresponder en función del grado de parentesco con el causante.

## `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md:550-566`

###### Artículo 13. Reducción en las adquisiciones «mortis causa» de descendientes y adoptados, cónyuges, ascendientes y adoptantes.

1\. En las adquisiciones «mortis causa», los descendientes y adoptados, cónyuges, ascendientes y adoptantes podrán aplicarse las siguientes reducciones:

a) En el caso de descendientes y adoptados de veintiún o más años, cónyuges, ascendientes y adoptantes, 60.000 euros.

b) En el caso de descendientes y adoptados menores de veintiún años, 60.000 euros, más 6.000 euros por cada año menos de veintiuno que tenga el contribuyente.

c) Una reducción variable calculada como la diferencia entre 400.000 euros y la suma de las siguientes cantidades:

Las reducciones que les pudieran corresponder por aplicación de la normativa estatal.

La reducción que les corresponda por aplicación de las letras a) y b) de este apartado.

Las reducciones que les pudieran corresponder por aplicación de los artículos 12, 14, 15, 16 y 17 de este texto refundido.

2\. En el caso en que la diferencia a la que se refiere la letra c) del apartado anterior sea de signo negativo, el importe de la reducción regulada en esta letra será de cero.

## Contrato de cálculo · ADR 083

La edad cumplida y la discapacidad se acreditan al devengo. En los grupos I y II la sustitución del parentesco precede al cálculo del saldo. Se excluyen del agregado estatal los conceptos sustituidos y los ya desglosados. Una opción inválida impide liquidar.

Remisiones de entrada del expediente · `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md:730-732`, `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md:734-758`.

```catala-metadata
declaration scope IsdCastillaYLeonInheritanceBase:
  input taxable_base content money
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input taxpayer_disability_level content Fiscal_types.DisabilityLevel
  input completed_age content integer
  input state_relationship_reduction content money
  input life_insurance_reduction content money
  input remaining_state_reductions content money
  input cultural_reduction content money
  input compensation_reduction content money
  input victim_reduction content money
  input selected_farm_or_business_reduction content money
  input selection_valid content boolean
  output disability_reduction content money
  output relationship_reduction content money
  output variable_reduction content money
  output reduced_taxable_base content money
```

```catala
scope IsdCastillaYLeonInheritanceBase:
  assertion selection_valid
  assertion completed_age >= 0 and (relationship_group != GroupI or completed_age < 21)
  assertion state_relationship_reduction >= $0 and life_insurance_reduction >= $0
  assertion remaining_state_reductions >= $0 and cultural_reduction >= $0
  assertion compensation_reduction >= $0 and victim_reduction >= $0
  assertion selected_farm_or_business_reduction >= $0

  definition disability_reduction equals
    match taxpayer_disability_level with pattern
    -- None: $0
    -- Between33And65: $125,000
    -- AtLeast65: $225,000

  label state_relationship
  definition relationship_reduction equals state_relationship_reduction
  exception state_relationship
  definition relationship_reduction under condition relationship_group = GroupII
  consequence equals $60,000
  exception state_relationship
  definition relationship_reduction under condition relationship_group = GroupI
  consequence equals money of (60000.0 + 6000.0 * (decimal of (21 - completed_age)))

  definition variable_reduction equals
    if relationship_group = GroupI or relationship_group = GroupII then
      money of (Decimal.max of 0.0,
        (400000.0 - (decimal of relationship_reduction) - (decimal of disability_reduction)
         - (decimal of life_insurance_reduction) - (decimal of remaining_state_reductions)
         - (decimal of cultural_reduction) - (decimal of compensation_reduction)
         - (decimal of victim_reduction) - (decimal of selected_farm_or_business_reduction)))
    else $0

  definition reduced_taxable_base equals
    money of (Decimal.max of 0.0,
      ((decimal of taxable_base) - (decimal of variable_reduction)
       - (decimal of relationship_reduction) - (decimal of disability_reduction)
       - (decimal of life_insurance_reduction) - (decimal of remaining_state_reductions)
       - (decimal of cultural_reduction) - (decimal of compensation_reduction)
       - (decimal of victim_reduction) - (decimal of selected_farm_or_business_reduction)))
```
