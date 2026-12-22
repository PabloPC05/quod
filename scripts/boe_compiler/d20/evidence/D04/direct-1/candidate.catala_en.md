###### Artículo 13 Bis. Deducción por aportaciones a proyectos de excepcional interés público regional.

De acuerdo con lo previsto en el artículo 47.1.c) de la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias, se establece una deducción en la cuota íntegra del impuesto del 100% del importe en dinero destinado durante el año posterior a la fecha de devengo a proyectos de excepcional interés público regional.

Esta deducción se aplicará con posterioridad a las deducciones y bonificaciones reguladas por la normativa del Estado.

El Consejo de Gobierno determinará los proyectos que serán considerados de excepcional interés público regional a los efectos de la presente deducción, así como la duración de los citados proyectos y las líneas básicas de las actuaciones que den derecho a la presente deducción.

Para la aplicación del beneficio fiscal se exigirá la acreditación de las aportaciones deducibles, que se justificarán mediante certificación expedida por la entidad beneficiaria.




```catala-metadata
declaration scope Benefit:
  input base_amount content money
  input completed_age content integer
  input net_wealth content money
  output benefit_amount content money
```

```catala
scope Benefit:
  definition benefit_amount equals $1.00 * (decimal of base_amount)

  # Article 13 Bis: deducció del 100% de l'import en diners destinat durant l'any posterior a la data de meritació a projectes d'excepcional interès públic regional.
  # Aquesta projecció pressuposa un beneficiari d'aquesta categoria. L'article no estableix una regla general per a altres categories.
  # Condicions no resolubles amb les entrades: aportació durant el període indicat, destinació a projecte designat pel Consell de Govern, durada del projecte i línies bàsiques de les actuacions, i acreditació mitjançant certificació de l'entitat beneficiària.
  # El benefici s'aplica després de les deduccions i bonificacions regulades per la normativa estatal; no es pot determinar l'ordre ni l'efecte d'aquestes amb les entrades disponibles.
  # Vigència temporal: el text no indica la data de vigència.
  # Remissió: «artículo 47.1.c) de la Ley 22/2009, de 18 de diciembre»; el contingut remès no està inclòs.
  # Afegit per l'article 57.3 de la Llei 1/2022, de 24 de gener (BOE-A-2022-4518).
```
