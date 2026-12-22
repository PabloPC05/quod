> Module Asturias_waiver_rate

# AsturiasWaiverRate

## CCAA_ASTURIAS (BOE-A-2015-945)

###### Artículo 36. Tipo de gravamen aplicable a las escrituras que documenten transmisiones en las que se produzca renuncia a la exención del IVA.

Se aplicará el tipo del 1,5 por ciento a las escrituras que documenten transmisiones en las que se produzca la renuncia expresa de la exención del Impuesto sobre el Valor Añadido prevista en el apartado Dos del artículo 20 de la Ley 37/1992, de 28 de diciembre, del Impuesto sobre el Valor Añadido.

## Alcance técnico

deed indica escritura, transfer transmisión documentada y explicit_vat_waiver la renuncia expresa a la exención específica del art. 20.Dos IVA. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno. Devolver applicable y el importe o tipo previsto por este artículo. Si no aplica, devolver falso y cero, sin determinar otros regímenes.

```catala-metadata
declaration scope AsturiasWaiverRate:
  input deed content boolean
  input transfer content boolean
  input explicit_vat_waiver content boolean
  output applicable content boolean
  output applicable_rate content decimal
```

```catala
scope AsturiasWaiverRate:
  definition applicable equals deed and transfer and explicit_vat_waiver
  definition applicable_rate equals if applicable then 0.015 else 0.0
```
