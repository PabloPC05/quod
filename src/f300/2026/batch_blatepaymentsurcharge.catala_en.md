> Module Batch_blatepaymentsurcharge

# F300-063

`sources/lgss_8_2015/2026/BOE-A-2015-11724.md:567-586`

###### Artículo 30. Recargos por ingreso fuera de plazo.

1\. Transcurrido el plazo reglamentario establecido para el pago de las cuotas a la Seguridad Social sin ingreso de las mismas y sin perjuicio de las especialidades previstas para los aplazamientos, se devengarán los siguientes recargos:

a) Cuando los sujetos responsables del pago hubieran cumplido dentro de plazo las obligaciones establecidas en los apartados 1 y 2 del artículo 29:

1.º Recargo del 10 por ciento de la deuda, si se abonasen las cuotas debidas dentro del primer mes natural siguiente al del vencimiento del plazo para su ingreso.

2.º Recargo del 20 por ciento de la deuda, si se abonasen las cuotas debidas a partir del segundo mes natural siguiente al del vencimiento del plazo para su ingreso.

b) Cuando los sujetos responsables del pago no hubieran cumplido dentro de plazo las obligaciones establecidas en los apartados 1 y 2 del artículo 29:

1.º Recargo del 20 por ciento de la deuda, si se abonasen las cuotas debidas antes de la terminación del plazo de ingreso establecido en la reclamación de deuda o acta de liquidación.

2.º Recargo del 35 por ciento de la deuda, si se abonasen las cuotas debidas a partir de la terminación de dicho plazo de ingreso.

2\. Las deudas con la Seguridad Social que tengan carácter de ingresos de derecho público y cuyo objeto esté constituido por recursos distintos a cuotas, cuando no se abonen dentro del plazo reglamentario que tengan establecido se incrementarán con el recargo del 20 por ciento.

    > <small>Se modifica, con efectos de 1 de enero de 2018, por el art. 1 de la Ley 6/2017, de 24 de octubre. [Ref. BOE-A-2017-12207#ar](https://www.boe.es/buscar/doc.php?id=BOE-A-2017-12207)</small>

```catala-metadata
declaration scope BatchBLatePaymentSurcharge:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchBLatePaymentSurcharge:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 0.10000000)) else $0
```
