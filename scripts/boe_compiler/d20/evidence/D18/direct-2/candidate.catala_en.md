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

  # Projecció de la primera categoria en ordre de lectura: transmissió d'un edifici d'oficines.
  # Art. 641-13.1: «bonificació del 50 % de la quota de l'impost». base_amount es pren com la magnitud monetària sobre la qual s'aplica aquesta proporció; el text no defineix aquesta correspondència amb la quota.
  # El 50 % és una quantia del benefici, no un requisit percentual.
  # Branca omesa: transmissió d'una estructura no finalitzada, que «també pot gaudir d'aquesta mateixa bonificació».
  # Fets addicionals no representats: finalitat de transformació en habitatges de protecció oficial, consignació d'aquesta finalitat al document i compliment dels requisits que exigeixin les disposicions vigents.
  # Condició temporal no resoluble amb les entrades: la bonificació «queda sense efecte si transcorren tres anys sense obtenir la qualificació o declaració provisional»; és provisional i condicionada.
  # Conseqüència omesa: autoliquidació complementària dins del termini reglamentari, sense bonificació, amb deducció de la quota ingressada i interessos de demora.
  # Art. 641-13.3: el termini de prescripció comença «una vez transcurrido el plazo de tres años de bonificación provisional».
  # Afegit per l'art. 5.6 del Decret llei 5/2025, de 25 de març; vigent des del 27 de juny de 2025, segons la disposició final 2.2.
  # completed_age i net_wealth no afecten la regla descrita.

  definition benefit_amount equals $1.00 * (decimal of base_amount * 0.50)
```
