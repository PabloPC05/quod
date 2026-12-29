> Module Isd_illes_balears_inheritance_personal
> Using Isd_state_tariff_and_tax
> Using Fiscal_types

# W8-IB-04 · ISD 2026 · Illes Balears · Sucesiones · parentesco y discapacidad

El grupo y el grado de discapacidad llegan acreditados. La edad se obtiene con
`Fiscal_types.CompletedAge` al devengo. W8-IB-12 consume los importes exactos.

```catala-metadata
declaration scope BalearicIslandsIsdInheritancePersonal:
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input equivalent_spouse content boolean
  input completed_age content integer
  input personal_obligation content boolean
  input taxpayer_disability_level content Fiscal_types.DisabilityLevel
  input mental_disability content boolean
  output relationship_reduction content money
  output relationship_reduction_exact content decimal
  output disability_reduction content money
  output disability_reduction_exact content decimal
```

Fuente `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1253-1263`

###### Artículo 21. Reducción por parentesco.

Por razón del parentesco con el causante, se aplicará la reducción que corresponda de las siguientes:

a) Grupo I. Adquisiciones por descendientes menores de 21 años: 25.000 euros, más 6.250 euros por cada año menor de 21 que tenga el causahabiente. La reducción, sin embargo, no puede exceder de 50.000 euros.

b) Grupo II. Adquisiciones por descendientes de 21 o más años, cónyuges y ascendientes: 25.000 euros.

c) Grupo III. Adquisiciones por colaterales de segundo y tercer grado, ascendientes y descendientes por afinidad: 8.000 euros.

d) Grupo IV. Adquisiciones por colaterales de cuarto grado, grados más distantes y extraños: 1.000 euros.

Fuente `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1265-1273`

###### Artículo 22. Reducción por discapacidad.

Junto con las reducciones que puedan corresponder en función del grado de parentesco con el causante, relacionadas en el artículo 21 del presente texto refundido, los sujetos pasivos por obligación personal de contribuir que tengan la consideración legal de persona con discapacidad física, psíquica o sensorial se aplicarán también las siguientes reducciones, según la naturaleza y el grado de la minusvalía:

a) Minusvalía física o sensorial de grado igual o superior al 33 % e inferior al 65 %: 48.000 euros.

b) Minusvalía física o sensorial de grado igual o superior al 65 %: 300.000 euros.

c) Minusvalía psíquica de grado igual o superior al 33 %: 300.000 euros.

## Cálculo

```catala
scope BalearicIslandsIsdInheritancePersonal:
  label kinship
  definition relationship_reduction_exact equals
    match relationship_group with pattern
    -- GroupI: Decimal.min of 50000.0,
         (25000.0 + 6250.0 * (decimal of (Integer.max of 0, (21 - completed_age))))
    -- GroupII: 25000.0
    -- GroupIII: 8000.0
    -- GroupIV: 1000.0

  exception kinship
  definition relationship_reduction_exact
  under condition equivalent_spouse
  consequence equals 25000.0

  definition disability_reduction_exact equals
    if personal_obligation then
      (match taxpayer_disability_level with pattern
       -- None: 0.0
       -- Between33And65: (if mental_disability then 300000.0 else 48000.0)
       -- AtLeast65: 300000.0)
    else 0.0

  definition relationship_reduction equals money of relationship_reduction_exact
  definition disability_reduction equals money of disability_reduction_exact
```
