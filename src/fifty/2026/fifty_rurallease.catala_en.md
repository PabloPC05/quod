> Module Fifty_rurallease

# F50-26

`sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md:880-887`

###### Artículo 27 bis. Bonificación en la cuota por arrendamiento de fincas rústicas.

Se establece una bonificación en la cuota del impuesto del 100 por 100 aplicable en la modalidad de transmisiones patrimoniales onerosas a los arrendamientos de fincas rústicas, siempre que el arrendatario tenga la condición de agricultor, en situación de alta en la Seguridad Social por su actividad agraria, en el Régimen Especial de Trabajadores Autónomos (RETA) o en el Sistema Especial para Trabajadores por Cuenta Propia Agraria (SETA), y sea titular de una explotación agraria a la que queden afectos los elementos arrendados.

    > <small>Se modifica por el art. 1.6 de la Ley 4/2024, de 9 de mayo. [Ref. BOE-A-2024-14546](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-14546)</small>

    > <small>Se añade por el art. 1.6 de la Ley 2/2022, de 1 de diciembre. [Ref. BOE-A-2022-21578](https://www.boe.es/buscar/doc.php?id=BOE-A-2022-21578)</small>

```catala-metadata
declaration scope FiftyRuralLease:
  input gross_tax content money
  input rural_lease content boolean
  input farmer content boolean
  input agricultural_registration content boolean
  input farm_assignment content boolean
  output relief_amount content money

```

```catala
scope FiftyRuralLease:
  label article_amount
  definition relief_amount equals
    if (gross_tax > $0) and (rural_lease and farmer and agricultural_registration and farm_assignment)
    then $1.00 * ((decimal of gross_tax) * 1.00000) else $0
```
