> Module Fifty_professionallease

# F50-40

`sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md:1227-1234`

###### Artículo 47 bis. Bonificación en la cuota por arrendamiento de fincas rústicas.

Se establece una bonificación en la cuota del impuesto del 100 % aplicable en la modalidad de transmisiones patrimoniales onerosas a los contratos amparados por la Ley 49/2003, de 26 de noviembre, de Arrendamientos Rústicos, siempre que el arrendatario tenga la condición de agricultor profesional con domicilio fiscal en La Rioja y sea titular de una explotación agraria a la que queden afectos los elementos arrendados.

    > <small>Se añade por el art. único.8 de la Ley 5/2025, de 21 de julio. [Ref. BOE-A-2025-16834](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-16834)</small>

#### Sección 2.ª Modalidad de actos jurídicos documentados

```catala-metadata
declaration scope FiftyProfessionalLease:
  input gross_tax content money
  input qualifying_rural_lease content boolean
  input professional_farmer content boolean
  input local_tax_residence content boolean
  input farm_assignment content boolean
  output relief_amount content money

```

```catala
scope FiftyProfessionalLease:
  label article_amount
  definition relief_amount equals
    if (gross_tax > $0) and (qualifying_rural_lease and professional_farmer and local_tax_residence and farm_assignment)
    then $1.00 * ((decimal of gross_tax) * 1.00000) else $0
```
