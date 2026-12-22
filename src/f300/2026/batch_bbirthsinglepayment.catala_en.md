> Module Batch_bbirthsinglepayment

# F300-100

`sources/lgss_8_2015/2026/BOE-A-2015-11724.md:6639-6650`

###### Artículo 358. Cuantía de la prestación.

1\. La prestación por nacimiento o adopción de hijo, regulada en la presente sección, consistirá en un pago único de 1.000 euros.

2\. En los casos en que los ingresos anuales percibidos, de cualquier naturaleza, superen el límite establecido en el artículo 357.3 pero sean inferiores al resultado de sumar a dicho límite el importe de la prestación, la cuantía de esta última será igual a la diferencia entre los ingresos percibidos por el beneficiario y el resultado de la indicada suma.

No se reconocerá la prestación en los supuestos en que la diferencia a que se refiere el párrafo anterior sea inferior al importe establecido en la Ley de Presupuestos Generales del Estado.

    > <small>Se modifica el apartado 2 por la disposición final 3.7 del Real Decreto-ley 30/2020, de 29 de septiembre. [Ref. BOE-A-2020-11416#df-3](https://www.boe.es/buscar/doc.php?id=BOE-A-2020-11416)</small>

#### Sección 4.ª Prestación por parto o adopción múltiples

```catala-metadata
declaration scope BatchBBirthSinglePayment:
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchBBirthSinglePayment:
  label clause_result
  definition amount equals
    if conditions_met then ($1000.00) else $0
```
