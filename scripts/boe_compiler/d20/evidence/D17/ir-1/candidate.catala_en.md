###### Artículo 642-7. Bonificación para las escrituras públicas relacionadas con la transmisión de edificios de oficinas o de edificios de estructura no finalizada para su transformación en viviendas en régimen de protección oficial.

1\. Pueden disfrutar de una bonificación del 50 % de la cuota gradual, documento notarial, de la modalidad de actos jurídicos documentados las escrituras públicas otorgadas para formalizar actos o contratos relacionados con la transformación de los inmuebles a que se refiere el artículo 641-13.

El incumplimiento de los requisitos previstos en el artículo 641-13 comporta que el sujeto pasivo deba presentar, dentro del plazo reglamentario de presentación desde la fecha del incumplimiento, una autoliquidación complementaria sin la aplicación de esta bonificación y con deducción de la cuota ingresada, con aplicación de los intereses de demora correspondientes.

2\. También puede disfrutar de la bonificación mencionada la escritura pública de formalización del préstamo hipotecario concedido para la adquisición de los inmuebles mencionados.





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
