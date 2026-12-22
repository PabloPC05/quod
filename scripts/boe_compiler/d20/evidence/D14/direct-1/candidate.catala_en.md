###### Artículo 641-16. Bonificación por expedientes de dominio, actas de notoriedad y actas complementarias de documentos públicos referidos a fincas integradas en explotaciones agrarias.

Se establece una bonificación del 95% de la cuota tributaria del impuesto sobre transmisiones patrimoniales y actos jurídicos documentados, en la modalidad de transmisiones patrimoniales onerosas, para los expedientes de dominio, las actas de notoriedad y las actas complementarias de documentos públicos establecidos por el artículo 7.2.c del texto refundido de la Ley del impuesto sobre transmisiones patrimoniales y actos jurídicos documentados, aprobado por el Real decreto legislativo 1/1993, de 24 de septiembre, referidos a fincas integradas en explotaciones agrarias.

Al efecto de esta bonificación, se considera explotación agraria la definida como tal en el artículo 631-22.





```catala-metadata
declaration scope Benefit:
  input base_amount content money
  input completed_age content integer
  input net_wealth content money
  output benefit_amount content money
```

```catala
scope Benefit:

  # Projecció per a un beneficiari de la categoria descrita: expedient de domini,
  # acta de notorietat o acta complementària d'un document públic referit a finca
  # integrada en una explotació agrària. El text fixa una bonificació del 95%
  # de la quota tributària; no és un percentatge de requisit.
  # La finca ha d'estar integrada en una explotació agrària; la definició remet
  # a l'article 631-22, no inclòs aquí. També es remet a l'article 7.2.c del
  # text refós aprovat pel Reial decret legislatiu 1/1993.
  # S'ometen les altres branques documentals, ja agrupades en la categoria.
  # Edat i patrimoni no tenen efecte expressat en aquest article.
  # Vigència: afegit pel Decret llei 21/2025, de 14 d'octubre; modificat per
  # la Llei 5/2026, de 20 de maig (art. 16.5). No consten aquí dates d'entrada
  # en vigor ni el contingut de la modificació.
  definition benefit_amount equals
    $1.00 * (decimal of base_amount * 0.95)
```
