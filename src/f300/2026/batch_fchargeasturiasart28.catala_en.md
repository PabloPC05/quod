> Module Batch_fchargeasturiasart28

# F300-291

`sources/ccaa/2026/asturias/BOE-A-2015-945.md:1272-1283`

###### Artículo 28. Tipo de gravamen aplicable a los inmuebles incluidos en la transmisión global de empresas individuales o negocios profesionales.

1\. Cuando se transmitan empresas individuales o negocios profesionales se aplicará el 3 por ciento a los inmuebles incluidos en la transmisión global, siempre que concurran las siguientes circunstancias:

a) Que la actividad se ejerza por el transmitente de forma habitual personal y directa en el Principado de Asturias.

b) Que la transmisión se produzca entre empleador y empleado o bien a favor de familiares hasta el tercer grado.

c) Que se adquiera el compromiso de ejercicio de la actividad por el adquirente de forma continuada durante un período de 10 años dentro del territorio de la Comunidad Autónoma.

2\. En el caso de incumplimiento del requisito de permanencia, el adquirente deberá comunicar tal circunstancia a la oficina liquidadora competente, dentro del plazo de 30 días hábiles desde la fecha en que se produzca el incumplimiento, y pagar la parte del impuesto que se hubiese dejado de ingresar como consecuencia del tipo reducido, así como los correspondientes intereses de demora.

```catala-metadata
declaration scope BatchFChargeAsturiasArt28:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchFChargeAsturiasArt28:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 0.03000000)) else $0
```
