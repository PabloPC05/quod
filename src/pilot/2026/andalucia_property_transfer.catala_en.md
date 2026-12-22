> Module Andalucia_property_transfer

# AndaluciaPropertyTransfer

## CCAA_ANDALUCIA (BOE-A-2021-17915)

###### Artículo 41. Tipo general de gravamen aplicable a bienes inmuebles.

Con carácter general, en la modalidad de transmisiones patrimoniales onerosas del impuesto sobre transmisiones patrimoniales y actos jurídicos documentados, en las transmisiones de bienes inmuebles, así como en la constitución y cesión de derechos reales que recaigan sobre los mismos, excepto en los derechos reales de garantía, la cuota tributaria se obtendrá aplicando sobre la base liquidable el tipo de gravamen del 7%.

## Alcance técnico

Operaciones inmobiliarias TPO. Transmisión, constitución y cesión son alternativas excluyentes. security_right identifica derechos de garantía. special_regime indica prioridad de otro régimen. Calcular cuota general sobre base liquidable. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno. Devolver applicable y el importe o tipo previsto por este artículo. Si no aplica, devolver falso y cero, sin determinar otros regímenes.

```catala-metadata
declaration scope AndaluciaPropertyTransfer:
  input property_transfer content boolean
  input right_creation content boolean
  input right_assignment content boolean
  input security_right content boolean
  input special_regime content boolean
  input liquidable_base content money
  output applicable content boolean
  output tax_charge content money
```

```catala
scope AndaluciaPropertyTransfer:
  definition applicable equals
    not special_regime
    and (
      property_transfer
      or (
        (right_creation or right_assignment)
        and not security_right
      )
    )

  definition tax_charge equals
    if applicable then liquidable_base * 0.07 else $0.00
```
