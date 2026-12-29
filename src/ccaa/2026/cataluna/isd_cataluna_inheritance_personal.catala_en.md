> Module Isd_cataluna_inheritance_personal
> Using Fiscal_types
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# W8-CT-05 — ISD 2026 · Cataluña · Sucesiones · reducciones personales

## `sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md:561-579`

###### Artículo 631-2. Reducción por parentesco.

En las adquisiciones por causa de muerte, se aplica la reducción que corresponda, entre las siguientes, por razón del grado de parentesco entre el adquirente y el causante:

a) Grupo I (adquisiciones por descendientes menores de veintiún años): 100.000, más 12.000 euros por cada año de menos de veintiuno que tenga el causahabiente, hasta un límite de 196.000 euros.

b) Grupo II (adquisiciones por descendientes de veintiún años o más, cónyuges y ascendientes):

– Cónyuge: 100.000 euros.

– Hijo o hija: 100.000 euros.

– Resto de descendientes: 50.000 euros.

– Ascendientes: 30.000 euros.

c) Grupo III (adquisiciones por colaterales de segundo y tercer grado y por ascendientes y descendientes por afinidad): 8.000 euros.

d) Grupo IV (adquisiciones por colaterales de cuarto grado o de grados más distantes y por extraños): no se aplica ninguna reducción por razón de parentesco.

## `sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md:581-583`

###### Artículo 631-3. Reducción por discapacidad.

Junto con las reducciones que puedan corresponder en función del grado de parentesco entre el adquirente y el causante, en las adquisiciones por causa de muerte por parte de personas con discapacidad física, psíquica o sensorial con un grado de discapacidad igual o superior al 33 % se aplica una reducción de 275.000 euros. Si el grado de discapacidad es igual o superior al 65 %, la reducción es de 650.000 euros. A tales efectos, los grados de discapacidad son los que se establezcan de acuerdo con el baremo a que se refiere la normativa estatal que establece el procedimiento para el reconocimiento, declaración y calificación del grado de discapacidad.

## `sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md:585-589`

###### Artículo 631-4. Reducción para personas mayores.

1\. En les adquisiciones por causa de muerte por personas del grupo II de setenta y cinco años o más se aplica una reducción de 275.000 euros.

2\. Esta reducción es incompatible con la reducción por discapacidad que establece el artículo 631-3.

```catala-metadata
declaration scope CataloniaIsdInheritancePersonal:
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input completed_age content integer
  input spouse_or_child content boolean
  input equivalent_spouse content boolean
  input parent_child_equivalence content boolean
  input ascending_link content boolean
  input mutual_support_equivalence content boolean
  input taxpayer_disability_level content Fiscal_types.DisabilityLevel
  input senior_option content boolean
  output relationship_reduction content money
  output relationship_reduction_exact content decimal
  output disability_reduction content money
  output disability_reduction_exact content decimal
  output senior_reduction content money
  output senior_reduction_exact content decimal
```

```catala
scope CataloniaIsdInheritancePersonal:
  # El sentido del vínculo asimilado lo da ascending_link.
  definition relationship_reduction_exact equals
    let group_one_amount equals
      Decimal.min of 196000.0, (100000.0 + 12000.0 * (decimal of (21 - completed_age))) in
    if equivalent_spouse then 100000.0
    else if parent_child_equivalence then
      (if ascending_link then 30000.0 else if completed_age < 21 then group_one_amount else 100000.0)
    else if mutual_support_equivalence then 50000.0
    else match relationship_group with pattern
      -- GroupI: group_one_amount
      -- GroupII: (if spouse_or_child then 100000.0 else if ascending_link then 30000.0 else 50000.0)
      -- GroupIII: 8000.0
      -- GroupIV: 0.0

  definition senior_reduction_exact equals
    if senior_option and completed_age >= 75 and
       (relationship_group = GroupII or equivalent_spouse or parent_child_equivalence or mutual_support_equivalence)
    then 275000.0 else 0.0

  label disability
  definition disability_reduction_exact equals
    match taxpayer_disability_level with pattern
    -- None: 0.0
    -- Between33And65: 275000.0
    -- AtLeast65: 650000.0

  exception disability
  definition disability_reduction_exact
  under condition senior_reduction_exact > 0.0
  consequence equals 0.0
  definition relationship_reduction equals $1.00 * relationship_reduction_exact
  definition disability_reduction equals $1.00 * disability_reduction_exact
  definition senior_reduction equals $1.00 * senior_reduction_exact
```
