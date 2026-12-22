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
  definition benefit_amount equals $1.00 * ((((decimal of base_amount)) * 0.5))
```
