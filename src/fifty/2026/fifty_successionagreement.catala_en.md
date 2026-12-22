> Module Fifty_successionagreement

# F50-19

`sources/ccaa/2026/aragon/BOA-d-2005-90006.md:979-986`

###### Artículo 122-11. Bonificación en la cuota aplicable a los pactos sucesorios para después de los días.

Las primeras copias de escrituras de pacto sucesorio para después de los días tendrán una bonificación del 75 por 100 de la cuota tributaria del subconcepto “Documentos Notariales” prevista en el artículo 31.2 del Texto Refundido de la Ley del Impuesto sobre Transmisiones Patrimoniales y Actos Jurídicos Documentados, aprobado por Real Decreto Legislativo 1/1993, de 24 de septiembre.

    > <small>Se añade por el art. único.1 de la Ley 3/2025, de 27 de junio de 2025. [Ref. BOE-A-2025-14790](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-14790)</small>

#### Sección 3.ª Procedimientos tributarios

```catala-metadata
declaration scope FiftySuccessionAgreement:
  input gross_tax content money
  input first_copy content boolean
  input post_death_succession_agreement content boolean
  output relief_amount content money

```

```catala
scope FiftySuccessionAgreement:
  label article_amount
  definition relief_amount equals
    if (gross_tax > $0) and (first_copy and post_death_succession_agreement)
    then $1.00 * ((decimal of gross_tax) * 0.75000) else $0
```
