> Module Isd_cataluna_kinship
> Using Fiscal_types
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# W8-CT-01 — ISD 2026 · Cataluña · Pareja, hijos y acogimiento

## `sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md:1491-1495`

###### Artículo 634-1. Tratamiento fiscal de las parejas estables.

1\. Los miembros de las parejas estables quedan asimilados a los cónyuges, a efectos del impuesto sobre sucesiones y donaciones.

2\. Para poder disfrutar de la asimilación que establece el apartado 1, el sujeto pasivo ha de acreditar la convivencia en pareja estable, de acuerdo con los requisitos que se establezcan a tal efecto por la normativa reguladora de dichas uniones.

## `sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md:1497-1499`

###### Artículo 634-2. Relaciones entre un cónyuge o un conviviente en pareja estable y los hijos de su cónyuge o del otro miembro de la pareja.

Las relaciones entre un cónyuge o un conviviente en pareja estable y los hijos de su cónyuge o del otro miembro de la pareja quedan asimiladas, a efectos del impuesto sobre sucesiones y donaciones, a las relaciones entre ascendientes e hijos.

## `sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md:1501-1505`

###### Artículo 634-3. Acogimiento.

1\. Las relaciones entre una persona que esté o haya estado en acogimiento y la persona o personas acogedoras, quedan asimiladas a las relaciones entre hijos y ascendientes, a efectos del impuesto sobre sucesiones y donaciones.

2\. Para poder disfrutar de los beneficios que comporta la asimilación que establece el apartado 1, el acogimiento debe haberse acordado de conformidad con lo que establece la Ley 14/2010, de 27 de mayo, de los derechos y las oportunidades en la infancia y la adolescencia.

## `sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md:1507-1509`

###### Artículo 634-4. Tratamiento del género en las denominaciones referidas a personas.

Se entiende que las denominaciones en género masculino referidas a personas incluyen mujeres y hombres, salvo que el contexto indique lo contrario.

## `sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md:1511-1513`

###### Artículo 634-5. Alcance de los conceptos de ascendientes y descendientes.

Las referencias a los conceptos de ascendientes y descendientes se aplican indistintamente, y con los mismos efectos, a los que lo son por naturaleza y a los que lo son por adopción.

```catala-metadata
declaration scope CataloniaIsdKinship:
  input stable_partnership_proven content boolean
  input partner_child_link content boolean
  input current_or_former_lawful_foster_care content boolean
  input child_by_adoption content boolean
  input natural_child content boolean
  output equivalent_spouse content boolean
  output parent_child_equivalence content boolean
  output child_link content boolean
```

```catala
scope CataloniaIsdKinship:
  definition equivalent_spouse equals stable_partnership_proven
  definition parent_child_equivalence equals
    partner_child_link or current_or_former_lawful_foster_care
  definition child_link equals
    natural_child or child_by_adoption or parent_child_equivalence
```
