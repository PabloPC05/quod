> Module Extremadura_general_charge

# ExtremaduraGeneralCharge

## CCAA_EXTREMADURA (BOE-A-2018-8159)

###### Artículo 46. Tipo de gravamen general para los documentos notariales.

La cuota tributaria se obtendrá aplicando sobre la base liquidable el tipo general del 1,50 % en las primeras copias de escrituras y actas notariales sujetas como Documentos Notariales, sin perjuicio de los tipos impositivos que para determinadas operaciones se establecen con carácter específico.

## Alcance técnico

Escritura y acta son alternativas. Los tipos específicos se resuelven externamente y quedan fuera de la regla general. taxable_base es la base liquidable no negativa. Calcular cuota general. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno. Devolver applicable y el importe o tipo previsto por este artículo. Si no aplica, devolver falso y cero, sin determinar otros regímenes.

```catala-metadata
declaration scope ExtremaduraGeneralCharge:
  input first_copy content boolean
  input deed content boolean
  input notarial_record content boolean
  input taxed_as_notarial content boolean
  input specific_rate_applies content boolean
  input taxable_base content money
  output applicable content boolean
  output charge content money
```

```catala
scope ExtremaduraGeneralCharge:
  definition applicable equals
    first_copy and ((deed or notarial_record) and
      (taxed_as_notarial and not specific_rate_applies))

  definition charge equals
    if applicable then taxable_base * 0.015 else $0.00
```
