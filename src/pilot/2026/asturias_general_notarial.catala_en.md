> Module Asturias_general_notarial

# AsturiasGeneralNotarial

## CCAA_ASTURIAS (BOE-A-2015-945)

###### Artículo 34. Tipo de gravamen general aplicable a los documentos notariales.

Con carácter general se aplicará el tipo del 1,2 por ciento en las primeras copias de escrituras y actas notariales sujetas como documentos notariales.

## Alcance técnico

Escritura y acta son alternativas. general_regime indica que procede el régimen general tras descartar los especiales. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno. Devolver applicable y el importe o tipo previsto por este artículo. Si no aplica, devolver falso y cero, sin determinar otros regímenes.

```catala-metadata
declaration scope AsturiasGeneralNotarial:
  input first_copy content boolean
  input deed content boolean
  input notarial_record content boolean
  input taxed_as_notarial content boolean
  input general_regime content boolean
  output applicable content boolean
  output applicable_rate content decimal
```
