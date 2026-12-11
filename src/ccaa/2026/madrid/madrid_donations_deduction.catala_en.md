> Module Madrid_donations_deduction

# W2-M-16 — Deducción por donativos a fundaciones y clubes deportivos (art. 9)

Texto literal copiado sin modificar de `sources/ccaa/2026/madrid/BOCM-m-2010-90068.md`
(`BOCM-m-2010-90068`, commit `3541f55f01fc55603cde3709eb2757139a51af09`, fijado en
`sources/MANIFEST.json`): Decreto Legislativo 1/2010, de 21 de octubre, del Consejo de Gobierno, por
el que se aprueba el Texto Refundido de las Disposiciones Legales de la Comunidad de Madrid en
materia de tributos cedidos por el Estado. Se copia la redacción vigente en 2026 del artículo 9 y del
apartado 3 del artículo 18, y se omiten las notas `<small>` de consolidación (historial de reformas),
que no forman parte del texto articulado (`sources/README.md`).

El *scope* del módulo es la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/madrid.json`, ticket `W2-M-16`, huella
`8385e83a54807a334e3e41309ae21a95899898d75706a76ba20666def5c91bb1`) y se reproduce aquí sin
cambios:

```catala-metadata
declaration scope MadridDonationsDeduction:
  # Art. 9.1 y 9.2: 15 % de las cantidades donadas a fundaciones y a clubes
  # deportivos elementales y básicos, con el límite de base del art. 18.3
  # (10 % de la base liquidable, general más ahorro).
  input donations_to_foundations content money
  input donations_to_sports_clubs content money
  input donations_base_limit content money
  internal donations_base content decimal
  internal deduction_amount content decimal
  output donations_deduction content money
```

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **Los dos apartados del art. 9 son acumulativos.** El apartado 1 permite deducir «el 15 por 100
   de las cantidades donadas a fundaciones» y el apartado 2 «el 15 por 100 de las cantidades donadas
   a clubes deportivos elementales y básicos». No son alternativas ni se limitan entre sí: se suman
   sobre una base común que después acota el art. 18.3, que se refiere a «la deducción contenida en
   el artículo 9» en singular y habla de «la base de la misma».
2. **El tope del art. 18.3 se aplica a la base, no a la cuota.** El apartado 3 dice que «la base de
   la misma no podrá exceder del 10 por cien de la base liquidable», de modo que el 10 por 100 acota
   la cantidad donada sobre la que se aplica el 15 por 100 y la deducción máxima es el 1,5 por 100 de
   la base liquidable. La lectura alternativa —aplicar el 10 por 100 como tope de la deducción ya
   calculada— da otra cifra en cuanto el tope muerde: con 100.000,00 euros donados y un tope de
   1.000,00 euros este módulo da 150,00 euros (el 15 por 100 de 1.000,00) y aquella lectura daría
   1.000,00 euros (el 15 por 100 de 100.000,00, acotado a 1.000,00). El test
   `Test_Art18_3_Cap_Applies_To_The_Base_And_Not_To_The_Deduction` fija esta lectura.
3. **Contraste con el Manual práctico de Renta 2025 de la AEAT.** El Manual, capítulo 17
   («Deducciones autonómicas — Comunidad de Madrid — Por donativos a fundaciones y clubes
   deportivos»), reproduce el apartado 3 en los mismos términos —la base de la deducción no puede
   exceder del 10 por cien de la base liquidable, entendida como la suma de la general y la del
   ahorro—, es decir, lo aplica a la base y no a la cuota, y no ofrece una segunda lectura del
   precepto. La consulta se hizo sobre el texto indexado del Manual: la página de la sede de la AEAT
   no admite acceso automatizado, de modo que la cita queda como contraste documental y se anota en
   el cierre del ticket.
4. **El 10 por 100 llega calculado.** `donations_base_limit` es la cifra del art. 18.3 ya resuelta
   por `Madrid_deduction_limits.MadridDeductionsIncomeLimits` (ticket W2-M-17): este módulo no
   recibe la base liquidable ni vuelve a aplicar el porcentaje, solo compara el tope con la suma de
   los dos donativos (ADR 003 §3.b y §4.2). Los tests fijan el efecto del tope en los tres puntos del
   10 por 100 —9,99 %, 10 % y 10,01 % de una base liquidable de 1.000.000,00 euros, es decir
   99.900,00, 100.000,00 y 100.100,00 euros de tope— y en el céntimo anterior y posterior al tope.
5. **El apartado 3 y la nota de consolidación del art. 18.** El texto fijado conserva el apartado 3
   del art. 18 y, en el historial de reformas del artículo, una nota «Se deroga el apartado 3 por la
   disposición derogatoria única.2.a) de la Ley 6/2013, de 23 de diciembre». La redacción fijada
   publica el apartado y el Manual práctico de Renta 2025 de la AEAT lo reproduce como vigente, así
   que el módulo lo aplica; la contradicción documental se escala en las dudas abiertas del cierre
   (severidad baja).
6. **Un solo redondeo (ADR 003 §3.d.1).** La suma de los dos donativos y la comparación con el tope
   se hacen en `money`, que no redondea; la base se convierte a `decimal` y el 15 por 100 se compone
   en `decimal`, sin ningún producto ni división intermedios sobre `money`; la conversión a `money`
   se hace una única vez, en la salida. Con dos redondeos el resultado se movería en el céntimo: el
   15 por 100 de 2.006,69 euros es 301,0035 y el de 2.006,70 euros es 301,005, que redondean a
   301,00 y 301,01 euros.
7. **Acotación en `$0` (ADR 003 §4.1) y clase de entrada `negative_money`.** El art. 18.3 define la
   base como un porcentaje de una base liquidable que no puede ser negativa (arts. 48.a y 50.3
   LIRPF), así que la base se acota con `Decimal.max of 0.00, (…)` y la deducción en cuota —que es
   una minoración— con `Money.max of $0, (…)`: una donación negativa o un tope negativo son datos
   fuera de dominio del llamador (ADR 003 §4.4) y no pueden producir una minoración mayor que cero.
8. **No hay divisores que proteger.** El precepto no prorratea la deducción ni la reparte entre
   contribuyentes, de modo que el módulo no divide y no necesita la guarda `Integer.max of (…, 1)`.
9. **Los requisitos del expediente no se modelan.** La inscripción de la fundación en el Registro de
   Fundaciones de la Comunidad de Madrid, la rendición de cuentas al protectorado y su depósito
   (art. 9.1, párrafo segundo), la inscripción del club en el Registro de Asociaciones Deportivas de
   la Comunidad de Madrid (art. 9.2, párrafo segundo) y la justificación documental del art. 18.4,
   párrafo primero, son condiciones del expediente del contribuyente y no importes: el llamador
   declara en `donations_to_foundations` y en `donations_to_sports_clubs` solo las cantidades donadas
   que cumplen esos requisitos.
10. **Sin `label` ni `exception`.** El tope del art. 18.3 es aritmética, no un supuesto alternativo, y
    el precepto no tiene dos reglas que puedan concurrir sobre la misma salida: no hay excepciones
    que encadenar ni condición negativa alguna que silencie un `Conflict` (AGENTS.md §1.2).

## Artículo 9. Deducción por donativos a fundaciones y clubes deportivos.

1\. Los contribuyentes podrán deducir el 15 por 100 de las cantidades donadas a fundaciones que cumplan con los requisitos de la Ley 1/1998, de 2 de marzo, de Fundaciones de la Comunidad de Madrid, y persigan fines culturales, asistenciales, educativos o sanitarios o cualesquiera otros de naturaleza análoga a estos.

En todo caso, será preciso que estas fundaciones se encuentren inscritas en el Registro de Fundaciones de la Comunidad de Madrid, rindan cuentas al órgano de protectorado correspondiente y que este haya ordenado su depósito en el Registro de Fundaciones.

2\. Los contribuyentes podrán deducir el 15 por 100 de las cantidades donadas a clubes deportivos elementales y básicos, definidos en los artículos 29 y 30 de la Ley 15/1994, de 28 de diciembre, del Deporte de la Comunidad de Madrid.

En todo caso, será preciso que estos clubes se encuentren inscritos en el Registro de Asociaciones Deportivas de la Comunidad de Madrid.

El apartado 3 del artículo 18 fija el tope de la base de esta deducción:

## Artículo 18. Límites y requisitos formales aplicables a determinadas deducciones.

3\. A efectos de la aplicación de la deducción contenida en el artículo 9, la base de la misma no podrá exceder del 10 por cien de la base liquidable, entendiendo como tal la suma de la base liquidable general y la del ahorro del contribuyente.

El artículo 9 fija un único porcentaje —el 15 por 100— para cada uno de los dos tipos de donativo y
el art. 18.3 acota la base de la deducción al 10 por 100 de la base liquidable. Los dos donativos, el
tope de la base y el 15 por 100 son, por tanto, las tres piezas del cálculo; los requisitos de
inscripción registral y de justificación documental son datos del llamador (nota 9).

```catala
scope MadridDonationsDeduction:
  # Art. 9.1 y 9.2: «el 15 por 100 de las cantidades donadas» a fundaciones y a clubes deportivos
  # elementales y básicos, y art. 18.3: «la base de la misma no podrá exceder del 10 por cien de la
  # base liquidable». La base es la suma de los dos donativos, acotada por el tope del art. 18.3, que
  # llega ya calculado por `Madrid_deduction_limits` (ticket W2-M-17, nota 4). La suma y la
  # comparación se hacen en `money`, que no redondea (ADR 003 §3.b); la base se acota en cero porque
  # el apartado 3 la quiere un porcentaje de una base liquidable que no puede ser negativa
  # (ADR 003 §4.1, nota 7).
  # Cada clase de donativo se acota en `$0` antes de sumarla: un donativo negativo está fuera de
  # contrato y no puede restar del que sí lo es (ADR 003 §4.1 y §4.4).
  definition donations_base equals
    let donated_amount equals
          (Money.max of $0, donations_to_foundations)
          + (Money.max of $0, donations_to_sports_clubs) in
    Decimal.max of 0.00,
      (decimal of (Money.min of donated_amount, donations_base_limit))

  # Art. 9.1 y 9.2: el 15 por 100 se compone sobre la base en `decimal`, sin ningún producto ni
  # división intermedios sobre `money` (ADR 003 §3.d.1, nota 6).
  definition deduction_amount equals 15% * donations_base

  # Única conversión a `money` de toda la cadena y deducción en cuota acotada en `$0`
  # (ADR 003 §4.1, notas 6 y 7). La deducción no tiene excepciones que encadenar ni condición
  # negativa alguna (nota 10).
  definition donations_deduction equals
    Money.max of $0, ($1.00 * deduction_amount)
```
