> Module Madrid_transfer_charge

# MadridTransferCharge

## CCAA_MADRID (BOCM-m-2010-90068)

###### Artículo 27. Tipos de gravamen.

De acuerdo con lo dispuesto en el artículo 11.1.a) del Texto Refundido de la Ley del Impuesto sobre Transmisiones Patrimoniales y Actos Jurídicos Documentados, aprobado por el Real Decreto Legislativo 1/1993, de 24 de septiembre, la cuota tributaria se obtendrá aplicando sobre la base imponible los tipos de gravamen establecidos en los artículos siguientes.

## Alcance técnico

Cuota en euros para una operación sujeta de la sección correspondiente. taxable_base es la base imponible ya determinada y applicable_rate es el tipo ya seleccionado en tanto por uno, sin volver a dividir por cien. Ambas entradas deben ser no negativas, exigirlo mediante assertion. La selección del tipo y las bonificaciones se resuelven fuera del módulo.

```catala-metadata
declaration scope MadridTransferCharge:
  input taxable_base content money
  input applicable_rate content decimal
  output tax_charge content money
```

```catala
scope MadridTransferCharge:
  assertion taxable_base >= $0.00
  assertion applicable_rate >= 0.0
  definition tax_charge equals taxable_base * applicable_rate
```
