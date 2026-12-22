###### Artículo 17. Regulación de los tipos de gravamen de las tasas fiscales sobre Apuestas y Combinaciones Aleatorias y bonificación de la cuota en Rifas y Tómbolas.

De acuerdo con lo previsto en la Ley 22/2009, de 18 de diciembre, por la se regula el sistema de financiación de las Comunidades Autónomas de Régimen Común y ciudades con Estatuto de Autonomía, y en relación con la tasa fiscal sobre las Apuestas y Combinaciones Aleatorias y la previsión normativa contenida en el Real Decreto-ley 16/1977, de 25 de febrero, por el que se regulan los aspectos penales, administrativos y fiscales de los juegos de suerte, envite o azar y apuestas, se regula en los siguientes términos:

1\. Tipos tributarios.

1.1 En las apuestas el tipo será, con carácter general, el 12 %, el cual recaerá sobre la diferencia entre el importe total de los billetes o boletos vendidos menos las cantidades satisfechas a los jugadores como ganancias.

1.2 En las Combinaciones aleatorias el tipo será del 12 % del valor de los premios ofrecidos.

2\. Bonificación de la cuota en Rifas y Tómbolas.

Se crea una bonificación del 90% de la cuota tributaria en las Rifas y Tómbolas realizadas por entidades sin ánimo de lucro.














```catala-metadata
declaration scope Benefit:
  input base_amount content money
  input completed_age content integer
  input net_wealth content money
  output benefit_amount content money
```

```catala
scope Benefit:

  # Projecció de la bonificació de rifes i tómboles, l’única quantia expressada com a benefici: «bonificación del 90% de la cuota tributaria».
  # Es projecta per a una rifa o tómbola d’una entitat sense ànim de lucre. El text no permet comprovar aquestes condicions amb les entrades disponibles.
  definition benefit_amount equals $1.00 * (0.90 * decimal of base_amount)

  # Omissió: el tipus general de les apostes és el 12% «sobre la diferencia entre el importe total de los billetes o boletos vendidos menos las cantidades satisfechas a los jugadores como ganancias».
  # Omissió: en les combinacions aleatòries, el tipus és del 12% «del valor de los premios ofrecidos». No són bonificacions.
  # Omissió: no es pot verificar que el beneficiari sigui una entitat sense ànim de lucre ni que l’activitat sigui una rifa o tómbola; tampoc no es pot determinar la quota tributària si base_amount no n’és l’import.
  # completed_age i net_wealth no intervenen en les regles transcrites.
  # Vigència per a l’exercici 2026: no es pot confirmar només amb el text aportat. Remissions citades: Llei 22/2009 i Reial decret llei 16/1977; la nota de modificació remet també a l’art. 11.2 de la Llei 10/2013.
```
