> Module Isd_asturias_relationship
> Using Isd_state_tariff_and_tax

```catala-metadata
declaration scope IsdAsturiasRelationship:
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input completed_age content integer
  input stable_partner content boolean
  input foster_child content boolean
  input foster_parent content boolean
  output effective_relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  output equivalent_spouse content boolean
  output equivalent_adopted_child content boolean
  output equivalent_adopter content boolean
```

###### Artículo 24. Régimen de equiparaciones.

1\. A los efectos de las reducciones en la base imponible previstas en el artículo 20 de la Ley del Impuesto sobre Sucesiones y Donaciones, se establecen las siguientes equiparaciones:

a) Las parejas estables definidas en los términos de la Ley del Principado de Asturias 4/2002, de 23 de mayo, de Parejas Estables, se equipararán a los cónyuges.

b) Las personas objeto de un acogimiento familiar permanente o preadoptivo se equipararán a los adoptados.

c) Las personas que realicen un acogimiento familiar permanente o preadoptivo se equipararán a los adoptantes.

2\. Se entiende por acogimiento familiar permanente o preadoptivo el constituido con arreglo a la Ley 1/1995, de 27 de enero, de Protección del Menor, y a las disposiciones del Código Civil.

3\. Las mencionadas equiparaciones regirán también para la aplicación de los coeficientes multiplicadores a que se refiere el artículo 22 de la citada Ley del Impuesto sobre Sucesiones y Donaciones.

```catala
scope IsdAsturiasRelationship:
  assertion completed_age >= 0
  assertion relationship_group != GroupI or completed_age < 21
  assertion not (stable_partner and (foster_child or foster_parent))
  assertion not (foster_child and foster_parent)

  definition equivalent_spouse equals stable_partner
  definition equivalent_adopted_child equals foster_child
  definition equivalent_adopter equals foster_parent

  # El llamador conserva el grupo de origen para el art. 21.
  label original_group
  definition effective_relationship_group equals relationship_group

  exception original_group
  definition effective_relationship_group
  under condition equivalent_spouse or equivalent_adopter or equivalent_adopted_child
  consequence equals
    if equivalent_adopted_child and completed_age < 21 then GroupI else GroupII
```
