> Module Balears_vat_waiver_rate

# BalearsVatWaiverRate

## CCAA_ILLES_BALEARS (BOE-A-2014-6925)

###### Artículo 19. Tipo de gravamen incrementado aplicable a los documentos notariales en los que los sujetos pasivos se acojan a la exención prevista en los números 20.º, 21.º y 22.º del apartado uno del artículo 20 de la Ley del Impuesto sobre el Valor Añadido.

El tipo de gravamen aplicable a los documentos notariales en los que se haya renunciado a la exención a que se refiere el apartado dos del artículo 20 de la Ley 37/1992, de 28 de diciembre, del impuesto sobre el valor añadido, es del 2,5%.

## Alcance técnico

notarial_document acredita documento notarial y vat_waiver_under_20_two la renuncia a la exención del artículo 20.Dos IVA. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno. Devolver applicable y el importe o tipo previsto por este artículo. Si no aplica, devolver falso y cero, sin determinar otros regímenes.

```catala-metadata
declaration scope BalearsVatWaiverRate:
  input notarial_document content boolean
  input vat_waiver_under_20_two content boolean
  output applicable content boolean
  output applicable_rate content decimal
```

```catala
scope BalearsVatWaiverRate:
  definition applicable equals notarial_document and vat_waiver_under_20_two
  definition applicable_rate equals if applicable then 0.025 else 0.0
```
