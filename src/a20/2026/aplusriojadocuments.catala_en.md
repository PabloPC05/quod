> Module Aplusriojadocuments

# AplusRiojaDocuments

## CCAA_LA_RIOJA (BOE-A-2017-13750)

###### Artículo 48. Tipo de gravamen general para documentos notariales.

Las primeras copias de escrituras y actas notariales, cuando tengan por objeto cantidad o cosa valuable, contengan actos o contratos inscribibles en los Registros de la Propiedad, Mercantil, de la Propiedad Industrial y de Bienes Muebles, y no sujetos al impuesto sobre sucesiones y donaciones o a los conceptos comprendidos en los números 1 y 2 del artículo 1 del Texto refundido de la Ley del Impuesto sobre Transmisiones Patrimoniales y Actos Jurídicos Documentados, aprobado por Real Decreto Legislativo 1/1993, de 24 de septiembre, tributarán, además de por la cuota fija prevista en el artículo 31.1 de dicha norma, al tipo de gravamen del 1% en cuanto a tales actos o contratos.

## Contrato técnico

```catala-metadata
declaration scope AplusRiojaDocuments:
  input first_copy content boolean
  input document content integer
  input object_kind content integer
  input registry content integer
  input other_tax content integer
  input taxable_base content money
  input fixed_charge content money
  output variable_rate content decimal
  output total content money
```

```catala
scope AplusRiojaDocuments:
  definition variable_rate equals
    if first_copy
       and (document = 1 or document = 2)
       and (object_kind = 1 or object_kind = 2)
       and (registry = 1 or registry = 2 or registry = 3 or registry = 4)
       and (other_tax = 0 or other_tax = 4)
    then 0.01
    else 0.0

  definition total equals fixed_charge + (taxable_base * variable_rate)
```
