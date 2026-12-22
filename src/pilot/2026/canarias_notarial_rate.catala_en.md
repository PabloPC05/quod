> Module Canarias_notarial_rate

# CanariasNotarialRate

## CCAA_CANARIAS (BOC-j-2009-90008)

###### Artículo 36. Tipo de gravamen general aplicable a los documentos notariales.

El tipo de gravamen aplicable en los documentos notariales a que se refiere el artículo 31.2 del Texto Refundido del Impuesto sobre Transmisiones Patrimoniales y Actos Jurídicos Documentados, por el concepto de actos jurídicos documentados, se fija en el 0,75 por 100. Sin perjuicio de ello, cuando se trate de documentos relativos a operaciones sujetas al Impuesto General Indirecto Canario o al Impuesto sobre el Valor Añadido, el tipo se fija en el 1 por 100.

## Alcance técnico

notarial_under_31_2 delimita los documentos notariales del art. 31.2. Las sujeciones de la operación a IGIC o IVA se reciben acreditadas. Seleccionar el tipo dentro de este artículo. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno. Devolver applicable y el importe o tipo previsto por este artículo. Si no aplica, devolver falso y cero, sin determinar otros regímenes.

```catala-metadata
declaration scope CanariasNotarialRate:
  input notarial_under_31_2 content boolean
  input subject_to_igic content boolean
  input subject_to_vat content boolean
  output applicable content boolean
  output applicable_rate content decimal
```
