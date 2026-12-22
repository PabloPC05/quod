> Module Leon_transfer_charge

# LeonTransferCharge

## CCAA_CASTILLA_Y_LEON (BOCL-h-2013-90254)

###### Artículo 23. Cuota tributaria.

En las modalidades de Transmisiones Patrimoniales Onerosas y de Actos Jurídicos Documentados, salvo el gravamen sobre documentos mercantiles, la cuota tributaria del impuesto cuyo rendimiento corresponda a la Comunidad de Castilla y León se obtendrá aplicando sobre la base imponible los tipos regulados en este capítulo.

## Alcance técnico

regional_revenue acredita que el rendimiento corresponde a Castilla y León. onerous_transfer y documented_act identifican las modalidades TPO y AJD, excluyentes. commercial_document identifica documentos mercantiles dentro de AJD. Tipo ya determinado en este capítulo. Calcular cuota. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno. Devolver applicable y el importe o tipo previsto por este artículo. Si no aplica, devolver falso y cero, sin determinar otros regímenes.

```catala-metadata
declaration scope LeonTransferCharge:
  input regional_revenue content boolean
  input onerous_transfer content boolean
  input documented_act content boolean
  input commercial_document content boolean
  input taxable_base content money
  input applicable_rate content decimal
  output applicable content boolean
  output tax_charge content money
```

```catala
scope LeonTransferCharge:
  definition applicable equals regional_revenue and (onerous_transfer or (documented_act and not commercial_document))
  definition tax_charge equals if applicable then taxable_base * applicable_rate else $0.00
```
