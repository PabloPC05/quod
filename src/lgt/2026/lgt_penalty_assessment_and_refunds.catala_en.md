> Module Lgt_penalty_assessment_and_refunds
> Using Fiscal_types

> Using Lgt_penalty_common_rules

# W6-SAN-04 — Declaraciones para practicar liquidaciones y obtención indebida de devoluciones (arts. 192 y 193)

Dos infracciones del título IV de la Ley 58/2003 que comparten escala y no comparten base: incumplir
la obligación de presentar de forma completa y correcta las declaraciones o documentos necesarios para
que la Administración tributaria pueda practicar la adecuada liquidación de los tributos que no se
exigen por el procedimiento de autoliquidación (art. 192) y obtener indebidamente devoluciones
derivadas de la normativa de cada tributo (art. 193). Se modelan la base de la sanción de cada uno con
sus ramas, la exclusión del art. 192.1 cuando la situación se regulariza con arreglo al art. 27, la
escala de clases con los umbrales de 3.000 euros, del 10 y del 50 por ciento y los porcentajes de multa
de cada clase.

Texto literal copiado sin modificar de `sources/lgt_58_2003/2026/BOE-A-2003-23186.md`
(BOE-A-2003-23186, commit `7ad7cc62dd7292a0c49ec52c6a468db4306112ec`), líneas 3866 a 3898 para el
art. 192 y 3900 a 3932 para el art. 193.

## Alcance del módulo

- `LgtPenaltyIncompleteDeclaration` — arts. 192.1 a 192.4: la base de la sanción con sus dos ramas, la
  exclusión del art. 192.1 por regularización del art. 27, la calificación en leve, grave o muy grave
  y los porcentajes de multa de cada clase.
- `LgtPenaltyImproperRefunds` — arts. 193.1 a 193.4: la base de la sanción y la misma escala, con los
  porcentajes de multa de cada clase.

*Preceptos del bloque que **no** se modelan aquí:*

- Art. 27, al que remite la salvedad del art. 192.1: es el de los recargos por declaración
  extemporánea sin requerimiento previo y lo modela `Lgt_late_filing_surcharge` (W6-LGT-02). Entra como
  hecho positivo del llamador y este módulo no lo reimplementa.
- Art. 192.3, último párrafo, y art. 192.4, último párrafo, con sus homólogos del art. 193: la
  graduación del porcentaje mínimo de la multa por los criterios de comisión repetida de infracciones
  tributarias y de perjuicio económico para la Hacienda Pública del art. 187.1 la aplica
  `Lgt_penalty_gradation_and_reductions` (W6-SAN-07); aquí se publican el mínimo y el máximo de la
  clase, que es lo que el artículo fija.
- Art. 193: la exclusión de su sanción cuando el art. 191.5 ya sanciona la devolución obtenida
  indebidamente la publica `Lgt_penalty_failure_to_pay` (W6-SAN-03, `article_193_penalty_excluded`), no
  este módulo, para no declarar dos veces el mismo hecho (`AGENTS.md` §1.3).
- Arts. 184.2 y 184.3, a los que remiten los umbrales de la escala: la ocultación y los medios
  fraudulentos los calcula una sola vez `Lgt_penalty_common_rules` (W6-SAN-02) y aquí se consumen ya
  calificados.

## Decisiones de modelado que la letra de la ley no cierra

1. **Base del art. 192.1 (párrafo cuarto).** El precepto da dos ramas: es «la cuantía de la
   liquidación cuando no se hubiera presentado declaración» y «la diferencia entre la cuantía que
   resulte de la adecuada liquidación del tributo y la que hubiera procedido de acuerdo con los datos
   declarados» cuando sí se presentó. Las elige el hecho positivo `declaration_filed` del llamador y se
   publican en una sola salida `sanction_base`. La diferencia es una resta de dos importes legales en
   `money`, exacta al céntimo y sin producto ni división que arrastrar (`ADR 003` §3.b y §3.d): el
   `internal` de importe no queda entre dos operaciones que redondeen.
2. **La base no se acota en `$0` y conserva su signo.** Una diferencia negativa es un dato fuera de
   dominio que el llamador no debe entregar (`ADR 003` §4.4), no un supuesto que el módulo recorte;
   una base de sanción no es una deducción en cuota, así que el suelo del `ADR 003` §4.1 no la alcanza
   y el `ADR 023` §2 manda conservar el signo (`ADR 029` §4.4).
3. **Exclusión del art. 192.1 por regularización del art. 27.** La infracción no se comete «salvo que
   se regularice con arreglo al artículo 27 de esta ley», así que la salvedad entra como hecho del
   llamador (`regularisation_under_article_27`) y se publica en `infringement_exists`, sin condición
   negativa sobre ningún otro hecho (`AGENTS.md` §1.2 y `ADR 029` §4.5.2). La exclusión es del tipo y
   no de la escala: la clase, la base y los porcentajes se calculan igual con la salvedad presente,
   que es lo que deja al consumidor decidir si exige la sanción (`ADR 029` §4.5.3).
4. **Escala del art. 192.** La regla general es la leve del art. 192.2 y las clases superiores se
   encadenan como `label` y `exception` en el orden de prelación del texto: grave (art. 192.3) y muy
   grave (art. 192.4). Ninguna clase se excluye con una condición negativa sobre las demás (`AGENTS.md`
   §1.2 y `ADR 003` §4.3), y el resultado es el mismo: lo que no cae en la grave ni en la muy grave es
   leve por el art. 192.2.
5. **El valor exacto de 3.000 euros es leve.** El art. 192.2 dice «inferior o igual a 3.000 euros» y el
   art. 192.3 «superior a 3.000 euros»: el límite pertenece al tramo inferior y la grave se escribe
   `sanction_base > $3,000.00` (`ADR 003` §1.1 y §1.2). El art. 193.2 y 193.3 repiten la misma escala.
6. **Umbrales del 10 y del 50 por ciento (letras b) de los arts. 192.2 y 192.3).** La incidencia de la
   llevanza incorrecta entra como fracción `decimal` ya calculada sobre la base de la sanción y se
   compara en `decimal`, nunca en `money` (`ADR 003` §3.a): la letra b) del apartado 3 pide «superior
   al 10 por ciento e inferior o igual al 50 por ciento», de modo que el 10 por ciento exacto no
   alcanza la grave y el 50 por ciento exacto sí. No se acota en `[0, 1]`: mide la incidencia de un
   importe sobre la base y no prorratea ningún importe (`ADR 003` §3.e.2).
7. **Por encima del 50 por ciento con `fraudulent_means_used` en falso no hay clase en el texto.** La
   letra b) del art. 192.2 saca la conducta del tramo leve «cualquiera que sea la cuantía» y la del
   art. 192.3 alcanza hasta el 50 por ciento, de forma que esa combinación de entradas es incoherente:
   el art. 184.3.a) 3.º convierte la llevanza incorrecta en anomalía sustancial y el llamador coherente
   entrega `fraudulent_means_used = true`, con lo que la infracción es muy grave por el art. 192.4. El
   módulo no inventa clase para esa zona y los tests del 50,01 por ciento aseveran solo la base
   (`ADR 029` §4.2 y §4.6.3).
8. **Base del art. 193.1.** Es «la cantidad devuelta indebidamente como consecuencia de la comisión de
   la infracción», un importe legal que el módulo publica sin operación alguna y sin acotar en `$0`: no
   es una deducción en cuota y conserva su signo (`ADR 029` §4.4).
9. **El art. 193 no tiene la salvedad del art. 27.** Su apartado 1 tipifica obtener indebidamente
   devoluciones sin cláusula de regularización, así que `LgtPenaltyImproperRefunds` no recibe el hecho
   y publica siempre su clase: ese contraste es el que prueba que la exclusión es del art. 192 y no del
   bloque (`ADR 029` §4.1 y §4.6.2).
10. **Ocultación y medios fraudulentos.** Son los hechos de los arts. 184.2 y 184.3, que calcula una
    sola vez `Lgt_penalty_common_rules` (W6-SAN-02) con sus propios umbrales; este módulo los recibe ya
    calificados y no los reinterpreta (`AGENTS.md` §1.3 y `ADR 019` §2).
11. **Porcentajes de multa.** Se publican como fracciones `decimal` (`0.5` la leve, de `0.5` a `1` la
    grave y de `1` a `1.5` la muy grave) y no se convierten a `money`: el importe lo obtiene el
    consumidor con un único producto, que es el único redondeo (`ADR 003` §3.e.2).
12. **Redondeo único (`ADR 003` §3.d).** El módulo no multiplica ni divide ningún `money`: la base del
    art. 192.1 es una resta de importes legales y la del art. 193.1 un importe que llega ya redondeado.
    Los dos umbrales porcentuales se comparan en `decimal` sobre una fracción que también entrega el
    llamador.
13. **Base cero (`ADR 003` §4.4).** El módulo no divide en ningún punto, así que no hay cociente que
    blindar; con base de la sanción de `$0` la incidencia de la llevanza incorrecta no tiene denominador
    al que referirse y el llamador no puede invocar la letra b) de los arts. 192.2 y 192.3. La base
    cero cae en la regla general de la leve del art. 192.2, que es «inferior o igual a 3.000 euros».

## 1. Artículo 192. Infracción tributaria por incumplir la obligación de presentar de forma completa y correcta declaraciones o documentos necesarios para practicar liquidaciones.

###### Artículo 192. Infracción tributaria por incumplir la obligación de presentar de forma completa y correcta declaraciones o documentos necesarios para practicar liquidaciones.

1\. Constituye infracción tributaria incumplir la obligación de presentar de forma completa y correcta las declaraciones o documentos necesarios, incluidos los relacionados con las obligaciones aduaneras, para que la Administración tributaria pueda practicar la adecuada liquidación de aquellos tributos que no se exigen por el procedimiento de autoliquidación, salvo que se regularice con arreglo al artículo 27 de esta ley.

La infracción tributaria prevista en este artículo será leve, grave o muy grave de acuerdo con lo dispuesto en los apartados siguientes.

La base de la sanción será la cuantía de la liquidación cuando no se hubiera presentado declaración, o la diferencia entre la cuantía que resulte de la adecuada liquidación del tributo y la que hubiera procedido de acuerdo con los datos declarados.

2\. La infracción tributaria será leve cuando la base de la sanción sea inferior o igual a 3.000 euros o, siendo superior, no exista ocultación.

La infracción no será leve, cualquiera que sea la cuantía de la base de la sanción, en los siguientes supuestos:

a) Cuando se hayan utilizado facturas, justificantes o documentos falsos o falseados, aunque ello no sea constitutivo de medio fraudulento.

b) Cuando la incidencia de la llevanza incorrecta de los libros o registros represente un porcentaje superior al 10 por ciento de la base de la sanción.

La sanción por infracción leve consistirá en multa pecuniaria proporcional del 50 por ciento.

3\. La infracción será grave cuando la base de la sanción sea superior a 3.000 euros y exista ocultación.

La infracción también será grave, cualquiera que sea la cuantía de la base de la sanción, en los siguientes supuestos:

a) Cuando se hayan utilizado facturas, justificantes o documentos falsos o falseados, sin que ello sea constitutivo de medio fraudulento.

b) Cuando la incidencia de la llevanza incorrecta de los libros o registros represente un porcentaje superior al 10 por ciento e inferior o igual al 50 por ciento de la base de la sanción.

La utilización de medios fraudulentos determinará que la infracción sea calificada en todo caso como muy grave.

La sanción por infracción grave consistirá en multa pecuniaria proporcional del 50 al 100 por ciento y se graduará incrementando el porcentaje mínimo conforme a los criterios de comisión repetida de infracciones tributarias y de perjuicio económico para la Hacienda Pública, con los incrementos porcentuales previstos para cada caso en los párrafos a) y b) del apartado 1 del artículo 187 de esta ley.

4\. La infracción será muy grave cuando se hubieran utilizado medios fraudulentos.

La sanción por infracción muy grave consistirá en multa pecuniaria proporcional del 100 al 150 por ciento y se graduará incrementando el porcentaje mínimo conforme a los criterios de comisión repetida de infracciones tributarias y de perjuicio económico para la Hacienda Pública, con los incrementos porcentuales previstos para cada caso en los párrafos a) y b) del apartado 1 del artículo 187 de esta ley.

## 2. Artículo 193. Infracción tributaria por obtener indebidamente devoluciones.

###### Artículo 193. Infracción tributaria por obtener indebidamente devoluciones.

1\. Constituye infracción tributaria obtener indebidamente devoluciones derivadas de la normativa de cada tributo.

La infracción tributaria prevista en este artículo será leve, grave o muy grave de acuerdo con lo dispuesto en los apartados siguientes.

La base de la sanción será la cantidad devuelta indebidamente como consecuencia de la comisión de la infracción.

2\. La infracción tributaria será leve cuando la base de la sanción sea inferior o igual a 3.000 euros o, siendo superior, no exista ocultación.

La infracción no será leve, cualquiera que sea la cuantía de la base de la sanción, en los siguientes supuestos:

a) Cuando se hayan utilizado facturas, justificantes o documentos falsos o falseados, aunque ello no sea constitutivo de medio fraudulento.

b) Cuando la incidencia de la llevanza incorrecta de los libros o registros represente un porcentaje superior al 10 por ciento de la base de la sanción.

La sanción por infracción leve consistirá en multa pecuniaria proporcional del 50 por ciento.

3\. La infracción será grave cuando la base de la sanción sea superior a 3.000 euros y exista ocultación.

La infracción también será grave, cualquiera que sea la cuantía de la base de la sanción, en los siguientes supuestos:

a) Cuando se hayan utilizado facturas, justificantes o documentos falsos o falseados, sin que ello sea constitutivo de medio fraudulento.

b) Cuando la incidencia de la llevanza incorrecta de los libros o registros represente un porcentaje superior al 10 por ciento e inferior o igual al 50 por ciento de la base de la sanción.

La utilización de medios fraudulentos determinará que la infracción sea calificada en todo caso como muy grave.

La sanción por infracción grave consistirá en multa pecuniaria proporcional del 50 al 100 por ciento y se graduará incrementando el porcentaje mínimo conforme a los criterios de comisión repetida de infracciones tributarias y de perjuicio económico para la Hacienda Pública, con los incrementos porcentuales previstos para cada caso en los párrafos a) y b) del apartado 1 del artículo 187 de esta ley.

4\. La infracción será muy grave cuando se hubieran utilizado medios fraudulentos.

La sanción por infracción muy grave consistirá en multa pecuniaria proporcional del 100 al 150 por ciento y se graduará incrementando el porcentaje mínimo conforme a los criterios de comisión repetida de infracciones tributarias y de perjuicio económico para la Hacienda Pública, con los incrementos porcentuales previstos para cada caso en los párrafos a) y b) del apartado 1 del artículo 187 de esta ley.

```catala-metadata
declaration scope LgtPenaltyIncompleteDeclaration:
  # Art. 192 LGT: declaraciones o documentos incompletos o incorrectos para practicar liquidaciones.
  # Art. 192.1: la infracción no se comete «salvo que se regularice con arreglo al artículo 27 de
  # esta ley», así que el hecho entra como booleano del llamador y `infringement_exists` publica la
  # exclusión; la clase, la base y los porcentajes describen la infracción cuando se comete.
  input declaration_filed content boolean
  input assessment_amount content money
  input amount_resulting_from_declared_data content money
  input ocultation_exists content boolean
  input fraudulent_means_used content boolean
  input false_or_falsified_documents_used content boolean
  input incorrect_bookkeeping_incidence_share content decimal
  input regularisation_under_article_27 content boolean
  internal sanction_base_amount content money
  output infringement_exists content boolean
  output infringement_class content Lgt_penalty_common_rules.LgtInfringementClass
  output sanction_base content money
  output minimum_penalty_percentage content decimal
  output maximum_penalty_percentage content decimal

declaration scope LgtPenaltyImproperRefunds:
  # Art. 193 LGT: obtener indebidamente devoluciones derivadas de la normativa de cada tributo.
  input refund_obtained_amount content money
  input ocultation_exists content boolean
  input fraudulent_means_used content boolean
  input false_or_falsified_documents_used content boolean
  input incorrect_bookkeeping_incidence_share content decimal
  output infringement_class content Lgt_penalty_common_rules.LgtInfringementClass
  output sanction_base content money
  output minimum_penalty_percentage content decimal
  output maximum_penalty_percentage content decimal
```

```catala
scope LgtPenaltyIncompleteDeclaration:
  # Contrato de entradas:
  #   -- declaration_filed: se presentó declaración. Si no se presentó, la base de la sanción es «la
  #      cuantía de la liquidación»; si se presentó, «la diferencia entre la cuantía que resulte de la
  #      adecuada liquidación del tributo y la que hubiera procedido de acuerdo con los datos
  #      declarados» (art. 192.1, párrafo cuarto).
  #   -- assessment_amount: cuantía de la liquidación cuando no se presentó declaración, o cuantía
  #      que resulte de la adecuada liquidación del tributo cuando sí se presentó (art. 192.1,
  #      párrafo cuarto). La cuantifica el tributo de que se trate.
  #   -- amount_resulting_from_declared_data: cuantía que hubiera procedido de acuerdo con los datos
  #      declarados (art. 192.1, párrafo cuarto). Sin efecto cuando no se presentó declaración.
  #   -- ocultation_exists: concurre ocultación de datos a la Administración tributaria en el sentido
  #      del art. 184.2, con su umbral del 10 por ciento, calculada en
  #      `Lgt_penalty_common_rules.LgtOcultation` (W6-SAN-02). Arts. 192.2 y 192.3.
  #   -- fraudulent_means_used: concurre alguno de los medios fraudulentos del art. 184.3, calculados
  #      en `Lgt_penalty_common_rules.LgtFraudulentMeans` (W6-SAN-02). Art. 192.3, párrafo segundo, y
  #      art. 192.4.
  #   -- false_or_falsified_documents_used: se han utilizado facturas, justificantes o documentos
  #      falsos o falseados «aunque ello no sea constitutivo de medio fraudulento» (art. 192.2.a) y
  #      «sin que ello sea constitutivo de medio fraudulento» (art. 192.3.a).
  #   -- incorrect_bookkeeping_incidence_share: incidencia de la llevanza incorrecta de los libros o
  #      registros sobre la base de la sanción, como fracción `decimal` (0.10 es el 10 por ciento),
  #      medida como describe el art. 184.3.a) 3.º (arts. 192.2.b y 192.3.b). Precondición: es la
  #      incidencia real del supuesto; con base de la sanción de $0 no está definida y el llamador no
  #      puede invocar la letra b) (ADR 003 §4.4).
  #   -- regularisation_under_article_27: la situación se ha regularizado «con arreglo al artículo 27
  #      de esta ley» (art. 192.1, párrafo primero). El art. 27 es el de los recargos por declaración
  #      extemporánea sin requerimiento previo y su recargo «excluirá las sanciones que hubieran podido
  #      exigirse» (art. 27.2). Ese hecho lo calcula el modelo de deuda en `W6-LGT-02`
  #      (`Lgt_late_filing_surcharge`), no este módulo (ADR 029 §4.1 y §4.5.4).
  #
  # Precondición del llamador (ADR 003 §4.4): la situación está en el ámbito del art. 192.1 —tributos
  # que no se exigen por el procedimiento de autoliquidación— y, fuera de él, el precepto no se aplica.
  # No es una magnitud del scope.

  # Art. 192.1, párrafo cuarto: «La base de la sanción será la cuantía de la liquidación cuando no se
  # hubiera presentado declaración, o la diferencia entre la cuantía que resulte de la adecuada
  # liquidación del tributo y la que hubiera procedido de acuerdo con los datos declarados». Son las
  # dos ramas del precepto, elegidas por el hecho positivo del llamador: sin declaración la base es la
  # liquidación entera, con declaración es la diferencia entre la liquidación adecuada y la declarada.
  # La resta es de dos importes legales en `money` y es exacta al céntimo, sin producto ni división que
  # redondee (ADR 003 §3.b y §3.d).
  definition sanction_base_amount equals
    if declaration_filed then
      assessment_amount - amount_resulting_from_declared_data
    else assessment_amount

  # Art. 192.1, párrafo cuarto: la base de la sanción es la magnitud anterior. El precepto no la acota
  # en $0 y el módulo tampoco: una base de sanción no es una deducción en cuota y una diferencia
  # negativa es un dato fuera de dominio del llamador, que conserva su signo (ADR 003 §4.1 y §4.4,
  # ADR 023 §2 y ADR 029 §4.4).
  definition sanction_base equals sanction_base_amount

  # Art. 192.1, párrafo primero: «salvo que se regularice con arreglo al artículo 27 de esta ley». La
  # salvedad se publica sobre el propio hecho del llamador —la infracción no existe cuando la
  # regularización concurre—, sin condición negativa sobre un hecho que no se declara (AGENTS.md §1.2
  # y ADR 029 §4.5.2). Es una exclusión del tipo y no de la escala: la clase, la base y los porcentajes
  # no cambian de fórmula (ADR 029 §4.5.3).
  definition infringement_exists equals not (regularisation_under_article_27)

  # Art. 192.2, párrafo primero: la infracción será leve «cuando la base de la sanción sea inferior o
  # igual a 3.000 euros o, siendo superior, no exista ocultación». Es la regla general de la escala:
  # las clases superiores se encadenan como excepciones suyas, así que todo lo que no cae en la grave
  # ni en la muy grave es leve sin necesidad de escribir las dos negaciones (AGENTS.md §1.2).
  label art_192_2_leve
  definition infringement_class equals Minor

  # Art. 192.3, párrafos primero y segundo: es grave cuando la base es superior a 3.000 euros y existe
  # ocultación, y también, cualquiera que sea la cuantía de la base, con documentos falsos o falseados
  # (letra a) y con una incidencia de la llevanza incorrecta superior al 10 por ciento e inferior o
  # igual al 50 por ciento (letra b). El valor exacto de 3.000 euros es leve, porque «inferior o igual»
  # pertenece al tramo inferior y «superior a» al superior (ADR 003 §1.1 y §1.2); «superior al 10 por
  # ciento» es `>` y «inferior o igual al 50 por ciento» es `<=`.
  label art_192_3_grave
  exception art_192_2_leve
  definition infringement_class
  under condition
    (sanction_base > $3,000.00 and ocultation_exists)
      or false_or_falsified_documents_used
      or (incorrect_bookkeeping_incidence_share > 10%
        and incorrect_bookkeeping_incidence_share <= 50%)
  consequence equals Serious

  # Art. 192.3, párrafo segundo, y art. 192.4: «La utilización de medios fraudulentos determinará que
  # la infracción sea calificada en todo caso como muy grave». Encadenada sobre la grave, la prelación
  # del texto se cumple sin ninguna condición negativa.
  label art_192_4_muy_grave
  exception art_192_3_grave
  definition infringement_class
  under condition fraudulent_means_used
  consequence equals VerySerious

  # Art. 192.2, último párrafo: «La sanción por infracción leve consistirá en multa pecuniaria
  # proporcional del 50 por ciento». Se publica como fracción `decimal` (ADR 003 §3.e.2).
  definition minimum_penalty_percentage equals
    match infringement_class with pattern
    -- Minor: 50%
    -- Serious: 50%
    -- VerySerious: 100%

  # Art. 192.3, último párrafo: «del 50 al 100 por ciento»; art. 192.4, último párrafo: «del 100 al 150
  # por ciento». El incremento del mínimo por los criterios del art. 187.1 lo aplica
  # `Lgt_penalty_gradation_and_reductions` (W6-SAN-07) sobre estas dos fracciones.
  definition maximum_penalty_percentage equals
    match infringement_class with pattern
    -- Minor: 50%
    -- Serious: 100%
    -- VerySerious: 150%

scope LgtPenaltyImproperRefunds:
  # Contrato de entradas:
  #   -- refund_obtained_amount: cantidad devuelta indebidamente como consecuencia de la comisión de
  #      la infracción (art. 193.1, párrafo tercero). La cuantifica el tributo de que se trate.
  #   -- ocultation_exists: concurre ocultación de datos a la Administración tributaria en el sentido
  #      del art. 184.2, con su umbral del 10 por ciento, calculada en
  #      `Lgt_penalty_common_rules.LgtOcultation` (W6-SAN-02). Arts. 193.2 y 193.3.
  #   -- fraudulent_means_used: concurre alguno de los medios fraudulentos del art. 184.3, calculados
  #      en `Lgt_penalty_common_rules.LgtFraudulentMeans` (W6-SAN-02). Art. 193.3, párrafo segundo, y
  #      art. 193.4.
  #   -- false_or_falsified_documents_used: se han utilizado facturas, justificantes o documentos
  #      falsos o falseados «aunque ello no sea constitutivo de medio fraudulento» (art. 193.2.a) y
  #      «sin que ello sea constitutivo de medio fraudulento» (art. 193.3.a).
  #   -- incorrect_bookkeeping_incidence_share: incidencia de la llevanza incorrecta de los libros o
  #      registros sobre la base de la sanción, como fracción `decimal` (0.10 es el 10 por ciento),
  #      medida como describe el art. 184.3.a) 3.º (arts. 193.2.b y 193.3.b). Precondición: es la
  #      incidencia real del supuesto; con base de la sanción de $0 no está definida y el llamador no
  #      puede invocar la letra b) (ADR 003 §4.4).
  #
  # Este scope no recibe el hecho de la regularización del art. 27: el art. 193.1 tipifica obtener
  # indebidamente devoluciones sin la salvedad que el art. 192.1 pone a su propia infracción, así que
  # una situación regularizada por el art. 27 no excluye nada aquí (ADR 029 §4.1 y §4.6.2). La
  # exclusión de esta sanción cuando el art. 191.5 ya sanciona la devolución la publica W6-SAN-03
  # (`article_193_penalty_excluded`), no este módulo.

  # Art. 193.1, párrafo tercero: «La base de la sanción será la cantidad devuelta indebidamente como
  # consecuencia de la comisión de la infracción». Es un importe legal que se publica sin operación
  # alguna y sin acotar en $0: no es una deducción en cuota y conserva su signo (ADR 003 §4.1 y §4.4,
  # ADR 023 §2 y ADR 029 §4.4).
  definition sanction_base equals refund_obtained_amount

  # Art. 193.2, párrafo primero: la regla general de la escala es la leve, con la misma redacción que el
  # art. 192.2; las clases superiores se encadenan como excepciones suyas (AGENTS.md §1.2).
  label art_193_2_leve
  definition infringement_class equals Minor

  # Art. 193.3, párrafos primero y segundo: es grave cuando la base es superior a 3.000 euros y existe
  # ocultación, y también, cualquiera que sea la cuantía de la base, con documentos falsos o falseados
  # (letra a) y con una incidencia de la llevanza incorrecta superior al 10 por ciento e inferior o
  # igual al 50 por ciento (letra b). El valor exacto de 3.000 euros es leve y el 50 por ciento exacto
  # es grave (ADR 003 §1.1 y §1.2).
  label art_193_3_grave
  exception art_193_2_leve
  definition infringement_class
  under condition
    (sanction_base > $3,000.00 and ocultation_exists)
      or false_or_falsified_documents_used
      or (incorrect_bookkeeping_incidence_share > 10%
        and incorrect_bookkeeping_incidence_share <= 50%)
  consequence equals Serious

  # Art. 193.3, párrafo segundo, y art. 193.4: la utilización de medios fraudulentos determina que la
  # infracción sea calificada en todo caso como muy grave.
  label art_193_4_muy_grave
  exception art_193_3_grave
  definition infringement_class
  under condition fraudulent_means_used
  consequence equals VerySerious

  # Art. 193.2, último párrafo: «multa pecuniaria proporcional del 50 por ciento».
  definition minimum_penalty_percentage equals
    match infringement_class with pattern
    -- Minor: 50%
    -- Serious: 50%
    -- VerySerious: 100%

  # Art. 193.3, último párrafo: «del 50 al 100 por ciento»; art. 193.4, último párrafo: «del 100 al 150
  # por ciento». La graduación del mínimo es de `Lgt_penalty_gradation_and_reductions` (W6-SAN-07).
  definition maximum_penalty_percentage equals
    match infringement_class with pattern
    -- Minor: 50%
    -- Serious: 100%
    -- VerySerious: 150%
```
