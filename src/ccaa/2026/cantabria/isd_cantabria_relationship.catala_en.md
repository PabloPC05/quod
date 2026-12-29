> Module Isd_cantabria_relationship
> Using Isd_state_tariff_and_tax

# W8-CB-01 · ISD 2026 · Cantabria · equiparaciones

## `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md:607-621`

1\. Mejora reducción por parentesco. En las adquisiciones "mortis causa", incluidas las de los beneficiarios de pólizas de seguros de vida, la base liquidable se obtendrá aplicando en la base imponible la reducción que corresponda de las incluidas en los grupos siguientes:

a) Grupo I (adquisiciones por descendientes y adoptados menores de veintiún años): 50.000 euros, más 5.000 euros por cada año de menos de veintiuno que tenga el causahabiente.

b) Grupo II (adquisiciones por descendientes y adoptados de veintiún años o más, cónyuges y ascendientes y adoptantes): 50.000 euros.

c) Grupo III (adquisiciones por colaterales de segundo y tercer grado y por ascendientes y descendientes por afinidad):

– Colaterales de segundo grado por consanguinidad: 25.000 euros.

– Resto de grupo III: 8.000 euros.

d) Grupo IV (adquisiciones por colaterales de cuarto grado o de grados más distantes y por extraños): No se aplica ninguna reducción por razón de parentesco.

A efectos de la aplicación de las reducciones de la base imponible reguladas en este artículo, se asimilarán a los descendientes incluidos en el Grupo II a aquellas personas llamadas a la herencia y pertenecientes a los grupos III y IV, vinculadas al causante con discapacidad como tutor o curador o guardador de hecho judicialmente declarados, o, en este último caso, reconocido administrativamente, protocolizada dicha figura a instancia del causante o que acredite la convivencia con el causante al menos los dos años inmediatamente anteriores a su fallecimiento.

## `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md:733-733`

4\. A efectos de la aplicación de los tipos de gravamen regulados en este artículo, se asimilarán a los descendientes incluidos en el Grupo II a aquellas personas llamadas a la herencia y pertenecientes a los Grupos III y IV, vinculadas al causante con discapacidad como tutor o curador o guardador de hecho judicialmente declarados o, en este último caso, reconocido administrativamente, protocolizada dicha figura a instancia del causante o que acredite la convivencia con el causante al menos los dos años inmediatamente anteriores a su fallecimiento.

## `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md:787-787`

5\. A efectos de la aplicación de las cuantías y los coeficientes del patrimonio preexistente regulados en este artículo, se asimilarán a los descendientes incluidos en el Grupo II a aquellas personas llamadas a la herencia y pertenecientes a los Grupos III y IV, vinculadas al causante con discapacidad como tutor o curador o guardador de hecho judicialmente declarados, o, en este último caso, reconocido administrativamente, protocolizada dicha figura a instancia del causante o que acredite la convivencia con el causante al menos los dos años inmediatamente anteriores a su fallecimiento.

```catala-metadata
declaration scope IsdCantabriaRelationship:
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input is_inheritance content boolean
  input registered_partner_meeting_law content boolean
  input deceased_disabled content boolean
  input judicial_support_role content boolean
  input de_facto_guardian content boolean
  input administrative_recognition content boolean
  input deed_at_deceased_request content boolean
  input cohabitation_years content integer
  output effective_relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  output treated_as_descendant content boolean
  output treated_as_spouse content boolean
```

```catala
scope IsdCantabriaRelationship:
  assertion cohabitation_years >= 0
  definition treated_as_spouse equals registered_partner_meeting_law

  label support
  definition treated_as_descendant equals
    is_inheritance and deceased_disabled and
    (relationship_group = GroupIII or relationship_group = GroupIV) and
    (judicial_support_role or
      (de_facto_guardian and
        (administrative_recognition or deed_at_deceased_request or cohabitation_years >= 2)))

  exception support
  definition treated_as_descendant under condition treated_as_spouse
  consequence equals false

  label civil_group
  definition effective_relationship_group equals relationship_group

  exception civil_group
  definition effective_relationship_group
  under condition treated_as_spouse or treated_as_descendant
  consequence equals GroupII
```
