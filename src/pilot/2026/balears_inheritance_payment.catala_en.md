> Module Balears_inheritance_payment

# BalearsInheritancePayment

## CCAA_ILLES_BALEARS (BOE-A-2014-6925)

###### Artículo 39. Cuota a ingresar.

La cuota a ingresar en las adquisiciones por causa de muerte estará constituida por la cuota líquida minorada, en su caso, por el importe de las liquidaciones parciales reguladas en el artículo 35 de la Ley del Impuesto sobre Sucesiones y Donaciones y por otros ingresos a cuenta que se hayan practicado de acuerdo con la normativa del impuesto.

## Alcance técnico

Adquisición por causa de muerte. net_charge es la cuota líquida, partial_settlements las liquidaciones parciales del artículo 35 y other_payments los otros ingresos a cuenta aplicables. Importes no negativos y sin exceso de anticipos. Devolver cuota a ingresar. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno.

```catala-metadata
declaration scope BalearsInheritancePayment:
  input net_charge content money
  input partial_settlements content money
  input other_payments content money
  output payable content money
```
