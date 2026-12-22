> Module Batch_acreditaragonart13110

# F300-040

`sources/ccaa/2026/aragon/BOA-d-2005-90006.md:1249-1260`

###### Artículo 131-10. Bonificación por la adquisición mortis causa de la vivienda habitual de la persona fallecida.

1\. El cónyuge, los ascendientes y los descendientes del fallecido podrán aplicar una bonificación del 65 por 100 en la cuota tributaria derivada de la adquisición de la vivienda habitual del causante.

2\. Para aplicar esta bonificación, el valor de la vivienda deberá ser igual o inferior a 300.000 euros.

3\. El porcentaje de bonificación se aplicará sobre la cuota que corresponde al valor neto de la vivienda integrado en la base liquidable de la adquisición hereditaria.

4\. La bonificación está condicionada al mantenimiento de la vivienda adquirida durante los cinco años siguientes al fallecimiento del causante, salvo que el adquirente falleciese durante ese plazo.

    > <small>Se añade por el art. único.8 de la Ley 10/2018, de 6 de septiembre. [Ref. BOE-A-2018-14114](https://www.boe.es/buscar/doc.php?id=BOE-A-2018-14114)</small>

```catala-metadata
declaration scope BatchACreditAragonArt13110:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchACreditAragonArt13110:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 0.65000000)) else $0
```
