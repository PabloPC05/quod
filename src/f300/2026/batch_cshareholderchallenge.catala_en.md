> Module Batch_cshareholderchallenge

# F300-114

`sources/lsc_1_2010/2026/BOE-A-2010-10544.md:2179-2194`

###### Artículo 206. Legitimación para impugnar.

1\. Para la impugnación de los acuerdos sociales están legitimados cualquiera de los administradores, los terceros que acrediten un interés legítimo y los socios que hubieran adquirido tal condición antes de la adopción del acuerdo, siempre que representen, individual o conjuntamente, al menos el uno por ciento del capital.

Los estatutos podrán reducir los porcentajes de capital indicados y, en todo caso, los socios que no los alcancen tendrán derecho al resarcimiento del daño que les haya ocasionado el acuerdo impugnable.

2\. Para la impugnación de los acuerdos que sean contrarios al orden público estará legitimado cualquier socio, aunque hubieran adquirido esa condición después del acuerdo, administrador o tercero.

3\. Las acciones de impugnación deberán dirigirse contra la sociedad. Cuando el actor tuviese la representación exclusiva de la sociedad y la junta no tuviese designado a nadie a tal efecto, el juez que conozca de la impugnación nombrará la persona que ha de representarla en el proceso, entre los socios que hubieren votado a favor del acuerdo impugnado.

4\. Los socios que hubieren votado a favor del acuerdo impugnado podrán intervenir a su costa en el proceso para mantener su validez.

5\. No podrá alegar defectos de forma en el proceso de adopción del acuerdo quien habiendo tenido ocasión de denunciarlos en el momento oportuno, no lo hubiera hecho.

    > <small>Se modifica por el art. único.9 de la Ley 31/2014, de 3 de diciembre. [Ref. BOE-A-2014-12589](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12589).</small>

```catala-metadata
declaration scope BatchCShareholderChallenge:
  input measure content decimal
  input conditions_met content boolean
  output meets_threshold content boolean

```

```catala
scope BatchCShareholderChallenge:
  label clause_result
  definition meets_threshold equals
    conditions_met and (measure >= 1.0000)
```
