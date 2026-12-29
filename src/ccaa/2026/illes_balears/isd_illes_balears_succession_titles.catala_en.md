> Module Isd_illes_balears_succession_titles

# W8-IB-01 · ISD 2026 · Illes Balears · Pactos sucesorios

El llamador identifica el título del pacto y acredita la competencia en el devengo.
`civil_section_applies` alimenta también las reglas de asignación y de parejas.

```catala-metadata
declaration scope BalearicIslandsIsdSuccessionTitles:
  input balearic_civil_law content boolean
  input regional_competence content boolean
  input title_two_agreement content boolean
  input title_three_agreement content boolean
  output succession_title content boolean
  output civil_section_applies content boolean
```

Fuente `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1971-1973`

###### Artículo 56. Ámbito de aplicación.

Las normas de esta sección han de aplicarse únicamente a las adquisiciones por causa de muerte y lucrativas entre vivos en las que el negocio jurídico que dé lugar al hecho imponible del impuesto sobre sucesiones y donaciones se rija por el Derecho Civil de las Illes Balears, y la Administración de la Comunidad Autónoma de las Illes Balears sea competente para la liquidación del impuesto.

Fuente `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1977-1979`

###### Artículo 57. Los pactos sucesorios aplicables en las islas de Mallorca y Menorca.

Los pactos sucesorios regulados en el título II de la Ley de sucesión voluntaria paccionada o contractual de las Illes Balears tendrán el carácter de título sucesorio a efectos del artículo 11.b) del Reglamento del impuesto sobre sucesiones y donaciones y, en consecuencia, disfrutarán de todos los beneficios fiscales inherentes a las adquisiciones sucesorias en la medida en que sean aplicables.

Fuente `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1987-1989`

###### Artículo 59. Pactos sucesorios aplicables en las islas de Eivissa y Formentera.

Los pactos sucesorios regulados en el título III de la Ley de sucesión voluntaria paccionada o contractual de las Illes Balears tendrán el carácter de título sucesorio a efectos del artículo 11.b) del Reglamento del impuesto sobre sucesiones y donaciones y, en consecuencia, disfrutarán de los beneficios fiscales inherentes a las adquisiciones sucesorias en la medida en que sean aplicables.

## Cálculo

```catala
scope BalearicIslandsIsdSuccessionTitles:
  definition civil_section_applies equals balearic_civil_law and regional_competence
  definition succession_title equals
    civil_section_applies and (title_two_agreement or title_three_agreement)
```
