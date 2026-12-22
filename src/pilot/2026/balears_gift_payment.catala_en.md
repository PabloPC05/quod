> Module Balears_gift_payment

# BalearsGiftPayment

## CCAA_ILLES_BALEARS (BOE-A-2014-6925)

###### Artículo 55. Cuota a ingresar.

La cuota a ingresar en las adquisiciones lucrativas entre vivos estará constituida por la cuota líquida minorada, en su caso, por el importe de los ingresos a cuenta que se hayan practicado de acuerdo con la normativa del impuesto.

## Alcance técnico

Adquisición lucrativa entre vivos ya acreditada. Cuota líquida e ingresos a cuenta practicados (cero si no hay). Devolver diferencia aritmética sin clasificar posibles devoluciones. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno.

```catala-metadata
declaration scope BalearsGiftPayment:
  input net_charge content money
  input payments_on_account content money
  output payment content money
```

```catala
scope BalearsGiftPayment:
  definition payment equals net_charge - payments_on_account
```
