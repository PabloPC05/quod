> Module Isd_extremadura_special_relationship
> Using Fiscal_types
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# W8-EX-02 — ISD 2026 · Extremadura · Sucesiones · especial vinculación

```catala-metadata
declaration scope ExtremaduraIsdSpecialRelationship:
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input partner_descendant content boolean
  input ancestor_partner content boolean
  input nephew_or_niece content boolean
  input direct_descendants content boolean
  input cohabitation_years content integer
  input domestic_service_link content boolean
  input registered content boolean
  input application_effective content boolean
  input accrual_date content date
  output special_relationship content boolean
  output version_applicable content boolean
```

## Texto legal

<!-- sources/ccaa/2026/extremadura/BOE-A-2018-8159.md:900-904 -->

###### Artículo 20 bis. Registro Autonómico de Personas con Especial Vinculación.

1\. Se crea el Registro Autonómico de personas con especial vinculación que se integrará en la Dirección General con competencias en la aplicación de los tributos.

2\. La organización y funcionamiento de este Registro se regulará en los términos que se establezcan reglamentariamente.

<!-- sources/ccaa/2026/extremadura/BOE-A-2018-8159.md:912-924 -->

###### Artículo 20 ter. Personas con especial vinculación.

1\. Tendrán la consideración de personas con especial vinculación:

a) Los descendientes de la persona con la que el causante mantenía o hubiera mantenido un vínculo matrimonial o de pareja de hecho.

b) Las personas que mantengan o hubieran mantenido un vínculo matrimonial o de pareja de hecho con un ascendiente del causante.

c) Los sobrinos del causante que carezca de descendientes directos.

d) Las personas que acrediten convivencia efectiva durante los tres últimos años de vida del causante y siempre que entre ellas no exista o haya existido un vínculo laboral o de prestación de servicios relacionado con las tareas domésticas en el ámbito del hogar o de ayuda, cuidado o asistencia en el entorno familiar. En este caso, el número de convivientes no podrá exceder de cuatro.

2\. No tendrán la consideración de personas con especial vinculación aquellas personas cuya relación de parentesco se incluya en el grupo I o II previsto en el artículo 20.2.a de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones.

<!-- sources/ccaa/2026/extremadura/BOE-A-2018-8159.md:934-938 -->

###### Artículo 20 quater. Beneficios fiscales en las adquisiciones por causa de muerte para los causahabientes incluidos en el Registro Autonómico de Personas con Especial Vinculación.

1\. Se extienden los beneficios fiscales que se encuentren vigentes en la normativa autonómica para los grupos I y II de parentesco, a los que se refiere el artículo 20.2.a) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, incluidas las cantidades percibidas por las beneficiarias de seguros sobre la vida, a los causahabientes con especial vinculación.

2\. El disfrute de estos beneficios fiscales requiere que los obligados tributarios figuren inscritos en el Registro Autonómico al que se refiere el artículo anterior. No obstante, desde la entrada en vigor de este precepto, surtirán efecto las solicitudes de inscripción en el Registro Autonómico de personas con Especial vinculación sin perjuicio de la posterior comprobación administrativa. Se habilita a la Consejería competente en materia de hacienda para que apruebe, por resolución, el modelo de solicitud referido anteriormente.

## Cálculo · ADR 084 §§1 y 3

```catala
# cohabitation_years cuenta los últimos años efectivos acreditados en un hogar
# admisible (hasta cuatro convivientes). El grupo estatal queda inalterado.
scope ExtremaduraIsdSpecialRelationship:
  definition version_applicable equals accrual_date >= |2026-08-05|

  label qualifying_links
  definition special_relationship equals
    version_applicable and (registered or application_effective)
    and (partner_descendant or ancestor_partner
         or (nephew_or_niece and not direct_descendants)
         or (cohabitation_years >= 3 and not domestic_service_link))

  exception qualifying_links
  definition special_relationship
  under condition relationship_group = GroupI or relationship_group = GroupII
  consequence equals false
```
