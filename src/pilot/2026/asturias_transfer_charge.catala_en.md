> Module Asturias_transfer_charge

# AsturiasTransferCharge

## CCAA_ASTURIAS (BOE-A-2015-945)

###### Artículo 25. Tipos de gravamen.

De conformidad con lo dispuesto en el artículo 11.1.a del Texto Refundido de la Ley del Impuesto sobre Transmisiones Patrimoniales y Actos Jurídicos Documentados, aprobado por Real Decreto Legislativo 1/1993, de 24 de septiembre, la cuota tributaria en la modalidad de «Transmisiones patrimoniales onerosas» se obtendrá aplicando sobre la base liquidable los tipos de gravamen establecidos en los artículos siguientes.

## Alcance técnico

Operación TPO sujeta. Base liquidable y tipo no negativos; el tipo ya ha sido seleccionado por el llamador conforme a los artículos siguientes. Calcular cuota sin volver a dividir por cien. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno.

```catala-metadata
declaration scope AsturiasTransferCharge:
  input liquidable_base content money
  input applicable_rate content decimal
  output tax_charge content money
```

```catala
scope AsturiasTransferCharge:
  definition tax_charge equals liquidable_base * applicable_rate
```
