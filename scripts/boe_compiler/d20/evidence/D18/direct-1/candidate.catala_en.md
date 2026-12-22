###### Artículo 641-13. Bonificación para la transmisión de edificios de oficinas o de edificios de estructura no finalizada para su transformación en viviendas en régimen de protección oficial.

1\. La transmisión de un edificio de oficinas para su transformación en edificio de viviendas en régimen de protección oficial puede disfrutar de una bonificación del 50 % de la cuota del impuesto en la modalidad de transmisiones patrimoniales onerosas. También puede disfrutar de esta misma bonificación la transmisión de una estructura no finalizada de un edificio con la misma finalidad de transformación.

2\. Para el reconocimiento de esta bonificación es suficiente que se consigne en el documento que el contrato se otorga con la finalidad de construir viviendas de protección oficial y queda sin efecto si transcurren tres años sin obtener la calificación o declaración provisional. La bonificación se entiende concedida con carácter provisional y condicionada al cumplimiento que en cada caso exijan las disposiciones vigentes para este tipo de viviendas.

El incumplimiento de los requisitos anteriores comporta que el sujeto pasivo debe presentar, dentro del plazo reglamentario de presentación, a contar desde la fecha del incumplimiento, una autoliquidación complementaria sin la aplicación de esta bonificación y con deducción de la cuota ingresada, con aplicación de los intereses de demora correspondientes.

3\. El cómputo del plazo de prescripción empieza a contar una vez transcurrido el plazo de tres años de bonificación provisional.






```catala-metadata
declaration scope Benefit:
  input base_amount content money
  input completed_age content integer
  input net_wealth content money
  output benefit_amount content money
```

```catala
scope Benefit:

  # Proyección para la primera categoría en orden de lectura: transmisión de un edificio de oficinas.
  # Artículo 641-13.1: «puede disfrutar de una bonificación del 50 % de la cuota del impuesto».
  # El importe proyectado es el 50 % de base_amount, que representa la magnitud monetaria a la que se aplica el beneficio antes de límites propios.
  # Rama omitida: transmisión de una estructura no finalizada; el texto también prevé para ella «esta misma bonificación».
  # Condiciones y hechos adicionales no capturados por las entradas: finalidad de transformación en viviendas de protección oficial; consignación de esa finalidad en el documento; obtención de calificación o declaración provisional en tres años; cumplimiento de los requisitos aplicables a esas viviendas.
  # Artículo 641-13.2: transcurridos tres años sin obtener la calificación o declaración provisional, la bonificación «queda sin efecto»; el incumplimiento exige autoliquidación complementaria, deducción de la cuota ingresada e intereses de demora.
  # Artículo 641-13.3: «El cómputo del plazo de prescripción empieza a contar una vez transcurrido el plazo de tres años de bonificación provisional».
  # Añadido por el art. 5.6 del Decreto-ley 5/2025, de 25 de marzo; en vigor desde el 27 de junio de 2025, según su disposición final 2.2.
  # completed_age y net_wealth no tienen efecto en la regla descrita.

  definition benefit_amount equals $1.00 * (decimal of base_amount / 2)
```
