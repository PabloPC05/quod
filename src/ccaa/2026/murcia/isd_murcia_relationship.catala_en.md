> Module Isd_murcia_relationship
> Using Isd_state_tariff_and_tax

# W8-MU-01 · ISD 2026 · Región de Murcia · equiparación a cónyuge

## `sources/ccaa/2026/murcia/BOE-A-2011-10542.md:819-829`

Seis. Equiparación de las parejas de hecho a los cónyuges.

Las parejas de hecho acreditadas de acuerdo con lo establecido en la normativa autonómica que las regula se equiparan a los cónyuges, siéndoles de aplicación los siguientes elementos del impuesto, en la modalidad de sucesiones:

a) Las reducciones en la base imponible y bonificaciones en la cuota previstas en el presente artículo.

Asimismo, en las reducciones autonómicas la equiparación será también aplicable a efectos de la determinación de la participación del causante en el capital de la entidad de forma conjunta con el grupo de parentesco, con independencia del miembro de dicho grupo que resulte beneficiario de la reducción.

b) Las reducciones en la base imponible previstas en el artículo 20 de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones

c) Los coeficientes multiplicadores regulados en el artículo 22 de dicha Ley.

## `sources/ccaa/2026/murcia/BOE-A-2011-10542.md:981-991`

Nueve. Equiparación de las parejas de hecho a los cónyuges.

Las parejas de hecho acreditadas de acuerdo con lo establecido en la normativa autonómica que las regula, así como las inscritas en registros de otras Administraciones públicas de Estados miembros de la Unión Europea o de Estados integrantes del Espacio Económico Europeo, se equiparan a los cónyuges, siéndoles de aplicación los siguientes elementos del impuesto, en la modalidad de donaciones:

a) Las reducciones en la base imponible y bonificaciones en la cuota previstas en el presente artículo.

Asimismo, en las reducciones autonómicas la equiparación será también aplicable a efectos de la determinación de la participación del causante en el capital de la entidad de forma conjunta con el grupo de parentesco, con independencia del miembro de dicho grupo que resulte beneficiario de la reducción.

b) Las reducciones en la base imponible previstas en el artículo 20 de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones.

c) Los coeficientes multiplicadores regulados en el artículo 22 de dicha Ley.

```catala-metadata
declaration scope IsdMurciaRelationship:
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input is_inheritance content boolean
  input regional_partner content boolean
  input eu_or_eea_registration content boolean
  output effective_relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  output treated_as_spouse content boolean
```

```catala
scope IsdMurciaRelationship:
  definition treated_as_spouse equals
    regional_partner or ((not is_inheritance) and eu_or_eea_registration)

  label civil_group
  definition effective_relationship_group equals relationship_group

  exception civil_group
  definition effective_relationship_group
  under condition treated_as_spouse
  consequence equals GroupII
```
