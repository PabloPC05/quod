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

  # Projecció de la primera categoria: escriptures públiques que formalitzen actes o contractes de transformació.
  # «bonificació del 50 % de la quota gradual» (art. 642-7.1).
  # La categoria requereix que els immobles siguin els de l'article 641-13; no es pot verificar aquesta remissió amb les entrades disponibles.
  # També hi ha la categoria de l'article 642-7.2: escriptura de formalització d'un préstec hipotecari per adquirir els immobles esmentats; omesa en aquesta projecció.
  # L'incompliment dels requisits de l'article 641-13 exigeix autoliquidació complementària dins del termini reglamentari, sense bonificació, amb deducció de la quota ingressada i interessos de demora. No es pot determinar amb les entrades disponibles.
  # Modificació afegida pel Decret llei 5/2025, art. 5.10; vigent des del 27 de juny de 2025, segons la disposició final 2.2.
  # L'edat i el patrimoni no apareixen com a factors de la bonificació en aquest article.

  definition benefit_amount equals $1.00 * (decimal of base_amount * 0.50)
```
