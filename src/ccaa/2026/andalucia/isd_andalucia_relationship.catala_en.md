> Module Isd_andalucia_relationship
> Using Isd_state_tariff_and_tax

# W8-AN-01 · ISD 2026 · Andalucía · Equiparaciones

El expediente identifica la dirección del vínculo, la inscripción o constitución
válida y la edad cumplida al devengo. Las tres equiparaciones son excluyentes
para una misma pareja de personas.

Fuente literal de los artículos y remisiones del contrato (ADR 083 §3).
`sources/ccaa/2026/andalucia/BOE-A-2021-17915.md`

###### Artículo 26. Mejora de las reducciones de la base imponible, coeficientes multiplicadores y bonificaciones de la cuota mediante equiparaciones.

1\. A los efectos establecidos en el apartado 2 de este artículo, se establecen las siguientes equiparaciones:

a) Las parejas o uniones de hecho inscritas en el Registro de Parejas de Hecho de la Comunidad Autónoma de Andalucía o en registros análogos de otras administraciones públicas se equipararán a los cónyuges.

b) Las personas objeto de un acogimiento familiar permanente y guarda con fines de adopción se equipararán a los adoptados.

c) Las personas que realicen un acogimiento familiar permanente y guarda con fines de adopción se equipararán a los adoptantes.

Se entiende por acogimiento familiar permanente y guarda con fines de adopción los constituidos con arreglo a la Ley 1/1998, de 20 de abril, de los Derechos y la Atención al Menor o norma que la sustituya y las disposiciones del Código Civil.

2\. Las equiparaciones previstas en el presente artículo se aplicarán a:

a) Las reducciones en la base imponible, coeficientes multiplicadores y bonificaciones en la cuota previstas en el Capítulo III del Título I de la presente Ley.

b) Las reducciones en la base imponible previstas en el artículo 20 de la Ley 29/1987, de 18 de diciembre, del impuesto sobre sucesiones y donaciones.

## Interfaz

```catala-metadata
declaration scope IsdAndaluciaRelationship:
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input completed_age content integer
  input registered_partnership content boolean
  input foster_child_or_adoption_custody content boolean
  input foster_parent_or_guardian content boolean
  output effective_relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  output equivalent_spouse content boolean
  output equivalent_adopted_child content boolean
  output equivalent_adopter content boolean
```

## Cálculo

```catala
scope IsdAndaluciaRelationship:
  assertion completed_age >= 0
  assertion not (registered_partnership and (foster_child_or_adoption_custody or foster_parent_or_guardian))
  assertion not (foster_child_or_adoption_custody and foster_parent_or_guardian)

  definition equivalent_spouse equals registered_partnership
  definition equivalent_adopted_child equals foster_child_or_adoption_custody
  definition equivalent_adopter equals foster_parent_or_guardian

  label original_group
  definition effective_relationship_group equals relationship_group

  exception original_group
  definition effective_relationship_group
  under condition equivalent_spouse or equivalent_adopter or equivalent_adopted_child
  consequence equals
    if equivalent_adopted_child and completed_age < 21 then GroupI else GroupII
```
