> Using Lgt_penalty_assessment_and_refunds
> Using Lgt_penalty_common_rules

# Tests (Coder) — W6-SAN-04 Declaraciones para practicar liquidaciones y obtención indebida de devoluciones (arts. 192 y 193)

Cubre los dos `scope` del módulo: la base de la sanción de los arts. 192.1 y 193.1 con sus ramas, la
exclusión del art. 192.1 por regularización del art. 27 y la escala de clases de los arts. 192.2 a
192.4 y 193.2 a 193.4 con los porcentajes de multa de cada clase.

Umbrales del backlog, con sus literales:

- **3.000 euros.** «La base de la sanción sea inferior o igual a 3.000 euros» (arts. 192.2 y 193.2,
  párrafo primero) frente a «superior a 3.000 euros» (arts. 192.3 y 193.3, párrafo primero): se prueba
  con `$2,999.99`, `$3,000.00` y `$3,000.01`, en los dos scopes. El valor exacto es leve, porque el
  límite pertenece al tramo inferior (ADR 003 §1.1 y §1.2).
- **10 %.** «La incidencia de la llevanza incorrecta de los libros o registros represente un porcentaje
  superior al 10 por ciento» (arts. 192.2.b y 193.2.b) y «superior al 10 por ciento e inferior o igual
  al 50 por ciento» (arts. 192.3.b y 193.3.b): se prueba con `0.0999` (9,99 %), `0.1` (10,00 %) y
  `0.1001` (10,01 %) sobre una base de `$10,000.00`. El 10 por ciento exacto no alcanza la grave porque
  «superior a» es `>`.
- **50 %.** El mismo precepto en su límite superior: `0.4999` (49,99 %), `0.5` (50,00 %) y `0.5001`
  (50,01 %) sobre `$10,000.00`. El 50 por ciento exacto sigue siendo grave —«inferior o igual»—; por
  encima de él la letra b) deja de aplicarse y el 50,01 por ciento solo asevera la base, porque con
  `fraudulent_means_used` en falso esa combinación de entradas no tiene clase en el texto (ADR 029
  §4.2). El caso coherente de esa zona es el de los medios fraudulentos, que es muy grave.
- **$0.** La base de la sanción en el punto inferior se prueba en `$0.00` y en `$0.01`, en los dos
  scopes; con base `$0.00` no hay incidencia de la llevanza incorrecta que comparar y la infracción
  queda en la regla general de la leve (ADR 003 §4.4).

Clases de entrada del ticket:

- `zero_divisor`: base de la sanción de `$0.00` (arts. 192.2 y 193.2, punto inferior) con la incidencia
  de la llevanza incorrecta en `0.0`, que es también el denominador que el llamador no puede referir a
  una base nula.
- `negative_money`: una base del art. 192 negativa —`$1,000.00` de liquidación adecuada frente a
  `$2,500.00` declarados— y una devolución negativa en el art. 193; las dos conservan su signo y no se
  acotan en `$0` (ADR 003 §4.1 y §4.4, ADR 023 §2 y ADR 029 §4.4).

Regularización del art. 27 (ADR 029 §4.5.5): las mismas bases y los mismos hechos con
`regularisation_under_article_27 = true` dan `infringement_exists = false`, y con `false` dan `true`
con la clase que la escala ya daba. El art. 193 no tiene esa salvedad en su apartado 1, y el contraste
se prueba sobre la misma situación.

```catala
#[test]
declaration scope Test_Art192_2_Leve_Base_Exacta_Tres_Mil_Con_Ocultacion:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyIncompleteDeclaration

scope Test_Art192_2_Leve_Base_Exacta_Tres_Mil_Con_Ocultacion:
  # Art. 192.2, párrafo primero: «inferior o igual a 3.000 euros». Con base de 3.000,00 euros exactos y
  # ocultación concurrente la infracción sigue siendo leve, porque el art. 192.3 exige una base
  # «superior a 3.000 euros». La base es la diferencia entre la liquidación adecuada y la declarada.
  definition result.declaration_filed equals true
  definition result.assessment_amount equals $3,000.00
  definition result.amount_resulting_from_declared_data equals $0.00
  definition result.ocultation_exists equals true
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.regularisation_under_article_27 equals false
  assertion result.infringement_exists = true
  assertion result.sanction_base = $3,000.00
  assertion result.infringement_class = Minor
  assertion result.minimum_penalty_percentage = 50%
  assertion result.maximum_penalty_percentage = 50%
```

```catala
#[test]
declaration scope Test_Art192_2_Leve_Base_Dos_Mil_Novecientos_Noventa_Y_Nueve_Centimos:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyIncompleteDeclaration

scope Test_Art192_2_Leve_Base_Dos_Mil_Novecientos_Noventa_Y_Nueve_Centimos:
  # Arts. 192.2 y 192.3, un céntimo por debajo del umbral: 2.999,99 euros es «inferior a 3.000 euros» y
  # la infracción es leve aunque exista ocultación.
  definition result.declaration_filed equals true
  definition result.assessment_amount equals $2,999.99
  definition result.amount_resulting_from_declared_data equals $0.00
  definition result.ocultation_exists equals true
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.regularisation_under_article_27 equals false
  assertion result.sanction_base = $2,999.99
  assertion result.infringement_class = Minor
  assertion result.minimum_penalty_percentage = 50%
  assertion result.maximum_penalty_percentage = 50%
```

```catala
#[test]
declaration scope Test_Art192_3_Grave_Base_Tres_Mil_Un_Centimo_Con_Ocultacion:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyIncompleteDeclaration

scope Test_Art192_3_Grave_Base_Tres_Mil_Un_Centimo_Con_Ocultacion:
  # Art. 192.3, párrafo primero: un céntimo por encima del umbral —3.000,01 euros— con ocultación
  # concurrente es grave, y su multa va del 50 al 100 por ciento.
  definition result.declaration_filed equals true
  definition result.assessment_amount equals $4,000.01
  definition result.amount_resulting_from_declared_data equals $1,000.00
  definition result.ocultation_exists equals true
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.regularisation_under_article_27 equals false
  assertion result.sanction_base = $3,000.01
  assertion result.infringement_class = Serious
  assertion result.minimum_penalty_percentage = 50%
  assertion result.maximum_penalty_percentage = 100%
```

```catala
#[test]
declaration scope Test_Art192_2_Leve_Base_Superior_Sin_Ocultacion:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyIncompleteDeclaration

scope Test_Art192_2_Leve_Base_Superior_Sin_Ocultacion:
  # Art. 192.2, párrafo primero: «o, siendo superior [a 3.000 euros], no exista ocultación». Es la
  # segunda rama de la regla general de la clase leve.
  definition result.declaration_filed equals true
  definition result.assessment_amount equals $50,000.00
  definition result.amount_resulting_from_declared_data equals $10,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.regularisation_under_article_27 equals false
  assertion result.sanction_base = $40,000.00
  assertion result.infringement_class = Minor
```

```catala
#[test]
declaration scope Test_Art192_2_Leve_Sin_Declaracion_Base_Cero:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyIncompleteDeclaration

scope Test_Art192_2_Leve_Sin_Declaracion_Base_Cero:
  # Art. 192.1, párrafo cuarto: «la cuantía de la liquidación cuando no se hubiera presentado
  # declaración». Con base de $0.00 no hay incidencia de la llevanza incorrecta que comparar y la
  # infracción queda en la regla general de la leve del art. 192.2 (ADR 003 §4.4).
  definition result.declaration_filed equals false
  definition result.assessment_amount equals $0.00
  definition result.amount_resulting_from_declared_data equals $0.00
  definition result.ocultation_exists equals true
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.regularisation_under_article_27 equals false
  assertion result.sanction_base = $0.00
  assertion result.infringement_class = Minor
```

```catala
#[test]
declaration scope Test_Art192_2_Leve_Sin_Declaracion_Un_Centimo:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyIncompleteDeclaration

scope Test_Art192_2_Leve_Sin_Declaracion_Un_Centimo:
  # Arts. 192.1 y 192.2, el punto inferior con un céntimo y sin declaración: la base es la liquidación
  # entera y sigue siendo leve.
  definition result.declaration_filed equals false
  definition result.assessment_amount equals $0.01
  definition result.amount_resulting_from_declared_data equals $0.00
  definition result.ocultation_exists equals true
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.regularisation_under_article_27 equals false
  assertion result.sanction_base = $0.01
  assertion result.infringement_class = Minor
```

```catala
#[test]
declaration scope Test_Art192_2_B_Incidencia_Nueve_Con_Noventa_Y_Nueve:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyIncompleteDeclaration

scope Test_Art192_2_B_Incidencia_Nueve_Con_Noventa_Y_Nueve:
  # Arts. 192.2.b y 192.3.b, un punto básico por debajo del 10 por ciento: 9,99 por ciento no es
  # «superior al 10 por ciento» y la infracción sigue siendo leve.
  definition result.declaration_filed equals true
  definition result.assessment_amount equals $30,000.00
  definition result.amount_resulting_from_declared_data equals $20,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0999
  definition result.regularisation_under_article_27 equals false
  assertion result.sanction_base = $10,000.00
  assertion result.infringement_class = Minor
```

```catala
#[test]
declaration scope Test_Art192_2_B_Incidencia_Diez_Por_Ciento_Exacto:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyIncompleteDeclaration

scope Test_Art192_2_B_Incidencia_Diez_Por_Ciento_Exacto:
  # Arts. 192.2.b y 192.3.b: el 10 por ciento exacto no es «superior al 10 por ciento», así que no
  # alcanza la grave y la infracción es leve (ADR 003 §1.1).
  definition result.declaration_filed equals true
  definition result.assessment_amount equals $10,000.00
  definition result.amount_resulting_from_declared_data equals $0.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.1
  definition result.regularisation_under_article_27 equals false
  assertion result.sanction_base = $10,000.00
  assertion result.infringement_class = Minor
```

```catala
#[test]
declaration scope Test_Art192_3_B_Incidencia_Diez_Con_Cero_Un_Por_Ciento:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyIncompleteDeclaration

scope Test_Art192_3_B_Incidencia_Diez_Con_Cero_Un_Por_Ciento:
  # Art. 192.3.b: 10,01 por ciento es «superior al 10 por ciento» y, con una base superior a 3.000
  # euros, la infracción es grave aunque no exista ocultación.
  definition result.declaration_filed equals true
  definition result.assessment_amount equals $10,000.00
  definition result.amount_resulting_from_declared_data equals $0.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.1001
  definition result.regularisation_under_article_27 equals false
  assertion result.infringement_class = Serious
  assertion result.minimum_penalty_percentage = 50%
  assertion result.maximum_penalty_percentage = 100%
```

```catala
#[test]
declaration scope Test_Art192_3_B_Incidencia_Cuarenta_Y_Nueve_Con_Noventa_Y_Nueve:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyIncompleteDeclaration

scope Test_Art192_3_B_Incidencia_Cuarenta_Y_Nueve_Con_Noventa_Y_Nueve:
  # Art. 192.3.b, un punto básico por debajo del 50 por ciento: sigue dentro del tramo «superior al 10
  # por ciento e inferior o igual al 50 por ciento», así que la infracción es grave.
  definition result.declaration_filed equals true
  definition result.assessment_amount equals $10,000.00
  definition result.amount_resulting_from_declared_data equals $0.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.4999
  definition result.regularisation_under_article_27 equals false
  assertion result.infringement_class = Serious
```

```catala
#[test]
declaration scope Test_Art192_3_B_Incidencia_Cincuenta_Por_Ciento_Exacto:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyIncompleteDeclaration

scope Test_Art192_3_B_Incidencia_Cincuenta_Por_Ciento_Exacto:
  # Art. 192.3.b: el 50 por ciento exacto es «inferior o igual al 50 por ciento», así que el límite
  # pertenece a la grave (ADR 003 §1.1 y §1.2).
  definition result.declaration_filed equals true
  definition result.assessment_amount equals $10,000.00
  definition result.amount_resulting_from_declared_data equals $0.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.5
  definition result.regularisation_under_article_27 equals false
  assertion result.infringement_class = Serious
```

```catala
#[test]
declaration scope Test_Art192_3_B_Incidencia_Cincuenta_Con_Cero_Un_Por_Ciento_Solo_Base:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyIncompleteDeclaration

scope Test_Art192_3_B_Incidencia_Cincuenta_Con_Cero_Un_Por_Ciento_Solo_Base:
  # Arts. 192.2.b y 192.3.b: por encima del 50 por ciento la letra b) deja de aplicarse y la letra b)
  # del apartado 2 saca la conducta del tramo leve «cualquiera que sea la cuantía»; con
  # `fraudulent_means_used` en falso esa combinación de entradas no tiene clase en el texto, así que
  # el caso solo asevera la base, que es lo único que el precepto fija (ADR 029 §4.2 y §4.6.3).
  definition result.declaration_filed equals true
  definition result.assessment_amount equals $10,000.00
  definition result.amount_resulting_from_declared_data equals $0.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.5001
  definition result.regularisation_under_article_27 equals false
  assertion result.sanction_base = $10,000.00
```

```catala
#[test]
declaration scope Test_Art192_4_Muy_Grave_Incidencia_Cincuenta_Con_Cero_Un_Por_Ciento:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyIncompleteDeclaration

scope Test_Art192_4_Muy_Grave_Incidencia_Cincuenta_Con_Cero_Un_Por_Ciento:
  # Arts. 192.3, párrafo segundo, y 192.4: por encima del 50 por ciento la llevanza incorrecta es una
  # anomalía sustancial (art. 184.3.a) 3.º) y el llamador coherente entrega el medio fraudulento, que
  # lleva la infracción a muy grave «en todo caso».
  definition result.declaration_filed equals true
  definition result.assessment_amount equals $10,000.00
  definition result.amount_resulting_from_declared_data equals $0.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals true
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.5001
  definition result.regularisation_under_article_27 equals false
  assertion result.sanction_base = $10,000.00
  assertion result.infringement_class = VerySerious
  assertion result.minimum_penalty_percentage = 100%
  assertion result.maximum_penalty_percentage = 150%
```

```catala
#[test]
declaration scope Test_Art192_2_A_Documentos_Falsos_Base_Pequena:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyIncompleteDeclaration

scope Test_Art192_2_A_Documentos_Falsos_Base_Pequena:
  # Arts. 192.2, párrafo segundo, letra a), y 192.3, párrafo segundo, letra a): los documentos falsos o
  # falseados sacan la conducta del tramo leve «cualquiera que sea la cuantía de la base de la
  # sanción», así que con una base de 1.000,00 euros la infracción es grave.
  definition result.declaration_filed equals true
  definition result.assessment_amount equals $1,000.00
  definition result.amount_resulting_from_declared_data equals $0.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals true
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.regularisation_under_article_27 equals false
  assertion result.sanction_base = $1,000.00
  assertion result.infringement_class = Serious
```

```catala
#[test]
declaration scope Test_Art192_4_Muy_Grave_Medios_Fraudulentos:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyIncompleteDeclaration

scope Test_Art192_4_Muy_Grave_Medios_Fraudulentos:
  # Art. 192.4: «La infracción será muy grave cuando se hubieran utilizado medios fraudulentos», y su
  # multa va del 100 al 150 por ciento.
  definition result.declaration_filed equals true
  definition result.assessment_amount equals $100,000.00
  definition result.amount_resulting_from_declared_data equals $90,000.00
  definition result.ocultation_exists equals true
  definition result.fraudulent_means_used equals true
  definition result.false_or_falsified_documents_used equals true
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.regularisation_under_article_27 equals false
  assertion result.sanction_base = $10,000.00
  assertion result.infringement_class = VerySerious
  assertion result.minimum_penalty_percentage = 100%
  assertion result.maximum_penalty_percentage = 150%
```

```catala
#[test]
declaration scope Test_Art192_1_Regularizacion_Articulo_27_Excluye_La_Infraccion:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyIncompleteDeclaration

scope Test_Art192_1_Regularizacion_Articulo_27_Excluye_La_Infraccion:
  # Art. 192.1: «salvo que se regularice con arreglo al artículo 27 de esta ley». Con base de 5.000,00
  # euros y ocultación —que sin la salvedad sería grave por el art. 192.3— la regularización del
  # art. 27 excluye la infracción, y la clase y los porcentajes se publican igual porque la exclusión
  # es del tipo y no de la escala (ADR 029 §4.5).
  definition result.declaration_filed equals true
  definition result.assessment_amount equals $5,000.00
  definition result.amount_resulting_from_declared_data equals $0.00
  definition result.ocultation_exists equals true
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.regularisation_under_article_27 equals true
  assertion result.infringement_exists = false
  assertion result.sanction_base = $5,000.00
  assertion result.infringement_class = Serious
```

```catala
#[test]
declaration scope Test_Art192_1_Sin_Regularizacion_La_Infraccion_Existe:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyIncompleteDeclaration

scope Test_Art192_1_Sin_Regularizacion_La_Infraccion_Existe:
  # Art. 192.1 y 192.3: los mismos hechos que el caso anterior con
  # `regularisation_under_article_27 = false`. La infracción existe y es grave, porque la base de
  # 5.000,00 euros es superior a 3.000 euros y hay ocultación.
  definition result.declaration_filed equals true
  definition result.assessment_amount equals $5,000.00
  definition result.amount_resulting_from_declared_data equals $0.00
  definition result.ocultation_exists equals true
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.regularisation_under_article_27 equals false
  assertion result.infringement_exists = true
  assertion result.sanction_base = $5,000.00
  assertion result.infringement_class = Serious
```

```catala
#[test]
declaration scope Test_Art192_Negativo_Base_Diferencia_Negativa:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyIncompleteDeclaration

scope Test_Art192_Negativo_Base_Diferencia_Negativa:
  # Art. 192.1, párrafo cuarto, y ADR 029 §4.4: el precepto no acota la diferencia en $0, y una base
  # negativa —fuera de dominio del llamador— conserva su signo en lugar de esconderse detrás de un
  # cero. Con base negativa el art. 192.3 no se alcanza y la infracción es leve.
  definition result.declaration_filed equals true
  definition result.assessment_amount equals $1,000.00
  definition result.amount_resulting_from_declared_data equals $2,500.00
  definition result.ocultation_exists equals true
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.regularisation_under_article_27 equals false
  assertion result.sanction_base = -$1,500.00
  assertion result.infringement_class = Minor
```

```catala
#[test]
declaration scope Test_Art193_2_Leve_Base_Exacta_Tres_Mil_Con_Ocultacion:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyImproperRefunds

scope Test_Art193_2_Leve_Base_Exacta_Tres_Mil_Con_Ocultacion:
  # Arts. 193.1 y 193.2: la base es «la cantidad devuelta indebidamente» y el valor exacto de 3.000
  # euros es leve, porque el art. 193.3 exige una base «superior a 3.000 euros».
  definition result.refund_obtained_amount equals $3,000.00
  definition result.ocultation_exists equals true
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  assertion result.sanction_base = $3,000.00
  assertion result.infringement_class = Minor
  assertion result.minimum_penalty_percentage = 50%
  assertion result.maximum_penalty_percentage = 50%
```

```catala
#[test]
declaration scope Test_Art193_2_Leve_Base_Dos_Mil_Novecientos_Noventa_Y_Nueve_Centimos:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyImproperRefunds

scope Test_Art193_2_Leve_Base_Dos_Mil_Novecientos_Noventa_Y_Nueve_Centimos:
  # Arts. 193.2 y 193.3, un céntimo por debajo del umbral: 2.999,99 euros devueltos indebidamente son
  # «inferior a 3.000 euros» y la infracción es leve aunque exista ocultación.
  definition result.refund_obtained_amount equals $2,999.99
  definition result.ocultation_exists equals true
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  assertion result.sanction_base = $2,999.99
  assertion result.infringement_class = Minor
```

```catala
#[test]
declaration scope Test_Art193_3_Grave_Base_Tres_Mil_Un_Centimo_Con_Ocultacion:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyImproperRefunds

scope Test_Art193_3_Grave_Base_Tres_Mil_Un_Centimo_Con_Ocultacion:
  # Art. 193.3, párrafo primero: 3.000,01 euros devueltos indebidamente con ocultación concurrente es
  # grave, y su multa va del 50 al 100 por ciento.
  definition result.refund_obtained_amount equals $3,000.01
  definition result.ocultation_exists equals true
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  assertion result.sanction_base = $3,000.01
  assertion result.infringement_class = Serious
  assertion result.minimum_penalty_percentage = 50%
  assertion result.maximum_penalty_percentage = 100%
```

```catala
#[test]
declaration scope Test_Art193_2_Leve_Base_Superior_Sin_Ocultacion:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyImproperRefunds

scope Test_Art193_2_Leve_Base_Superior_Sin_Ocultacion:
  # Art. 193.2, párrafo primero: «o, siendo superior, no exista ocultación»; la clase leve cubre la
  # devolución indebida de 40.000,00 euros sin ocultación.
  definition result.refund_obtained_amount equals $40,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  assertion result.sanction_base = $40,000.00
  assertion result.infringement_class = Minor
```

```catala
#[test]
declaration scope Test_Art193_2_Leve_Base_Cero:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyImproperRefunds

scope Test_Art193_2_Leve_Base_Cero:
  # Arts. 193.1 y 193.2, el punto inferior: una devolución indebida de $0.00 no se acota ni se redondea
  # —el precepto nombra un importe legal sin operación— y la infracción queda en la clase leve
  # (ADR 003 §4.4 y ADR 029 §4.4).
  definition result.refund_obtained_amount equals $0.00
  definition result.ocultation_exists equals true
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  assertion result.sanction_base = $0.00
  assertion result.infringement_class = Minor
```

```catala
#[test]
declaration scope Test_Art193_2_Leve_Base_Un_Centimo:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyImproperRefunds

scope Test_Art193_2_Leve_Base_Un_Centimo:
  # Arts. 193.1 y 193.2: un céntimo devuelto indebidamente sigue siendo leve.
  definition result.refund_obtained_amount equals $0.01
  definition result.ocultation_exists equals true
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  assertion result.sanction_base = $0.01
  assertion result.infringement_class = Minor
```

```catala
#[test]
declaration scope Test_Art193_2_B_Incidencia_Nueve_Con_Noventa_Y_Nueve:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyImproperRefunds

scope Test_Art193_2_B_Incidencia_Nueve_Con_Noventa_Y_Nueve:
  # Arts. 193.2.b y 193.3.b: el 9,99 por ciento de incidencia no es «superior al 10 por ciento», así que
  # la infracción sigue siendo leve.
  definition result.refund_obtained_amount equals $10,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0999
  assertion result.infringement_class = Minor
```

```catala
#[test]
declaration scope Test_Art193_2_B_Incidencia_Diez_Por_Ciento_Exacto:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyImproperRefunds

scope Test_Art193_2_B_Incidencia_Diez_Por_Ciento_Exacto:
  # Arts. 193.2.b y 193.3.b: el 10 por ciento exacto no alcanza la grave («superior a»), así que la
  # infracción es leve.
  definition result.refund_obtained_amount equals $10,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.1
  assertion result.infringement_class = Minor
```

```catala
#[test]
declaration scope Test_Art193_3_B_Incidencia_Diez_Con_Cero_Un_Por_Ciento:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyImproperRefunds

scope Test_Art193_3_B_Incidencia_Diez_Con_Cero_Un_Por_Ciento:
  # Art. 193.3.b: el 10,01 por ciento de incidencia, con base superior a 3.000 euros, es grave aunque
  # no exista ocultación.
  definition result.refund_obtained_amount equals $10,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.1001
  assertion result.infringement_class = Serious
```

```catala
#[test]
declaration scope Test_Art193_3_B_Incidencia_Cuarenta_Y_Nueve_Con_Noventa_Y_Nueve:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyImproperRefunds

scope Test_Art193_3_B_Incidencia_Cuarenta_Y_Nueve_Con_Noventa_Y_Nueve:
  # Art. 193.3.b: el 49,99 por ciento está dentro del tramo «superior al 10 por ciento e inferior o
  # igual al 50 por ciento», así que la infracción es grave.
  definition result.refund_obtained_amount equals $10,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.4999
  assertion result.infringement_class = Serious
```

```catala
#[test]
declaration scope Test_Art193_3_B_Incidencia_Cincuenta_Por_Ciento_Exacto:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyImproperRefunds

scope Test_Art193_3_B_Incidencia_Cincuenta_Por_Ciento_Exacto:
  # Art. 193.3.b: el 50 por ciento exacto es «inferior o igual al 50 por ciento» y el límite pertenece
  # a la grave.
  definition result.refund_obtained_amount equals $10,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.5
  assertion result.infringement_class = Serious
```

```catala
#[test]
declaration scope Test_Art193_3_B_Incidencia_Cincuenta_Con_Cero_Un_Por_Ciento_Solo_Base:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyImproperRefunds

scope Test_Art193_3_B_Incidencia_Cincuenta_Con_Cero_Un_Por_Ciento_Solo_Base:
  # Arts. 193.2.b y 193.3.b: por encima del 50 por ciento con `fraudulent_means_used` en falso el texto
  # no fija clase, así que el caso solo asevera la base (ADR 029 §4.2 y §4.6.3).
  definition result.refund_obtained_amount equals $10,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.5001
  assertion result.sanction_base = $10,000.00
```

```catala
#[test]
declaration scope Test_Art193_4_Muy_Grave_Incidencia_Cincuenta_Con_Cero_Un_Por_Ciento:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyImproperRefunds

scope Test_Art193_4_Muy_Grave_Incidencia_Cincuenta_Con_Cero_Un_Por_Ciento:
  # Arts. 193.3, párrafo segundo, y 193.4: el medio fraudulento determina en todo caso la calificación
  # como muy grave, con la multa del 100 al 150 por ciento.
  definition result.refund_obtained_amount equals $10,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals true
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.5001
  assertion result.infringement_class = VerySerious
  assertion result.minimum_penalty_percentage = 100%
  assertion result.maximum_penalty_percentage = 150%
```

```catala
#[test]
declaration scope Test_Art193_2_A_Documentos_Falsos_Base_Pequena:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyImproperRefunds

scope Test_Art193_2_A_Documentos_Falsos_Base_Pequena:
  # Arts. 193.2, párrafo segundo, letra a), y 193.3, párrafo segundo, letra a): los documentos falsos o
  # falseados sacan la conducta del tramo leve «cualquiera que sea la cuantía de la base de la
  # sanción», así que con 1.000,00 euros devueltos la infracción es grave.
  definition result.refund_obtained_amount equals $1,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals true
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  assertion result.sanction_base = $1,000.00
  assertion result.infringement_class = Serious
```

```catala
#[test]
declaration scope Test_Art193_4_Muy_Grave_Medios_Fraudulentos:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyImproperRefunds

scope Test_Art193_4_Muy_Grave_Medios_Fraudulentos:
  # Art. 193.4: la utilización de medios fraudulentos califica la infracción como muy grave, con la
  # multa del 100 al 150 por ciento.
  definition result.refund_obtained_amount equals $10,000.00
  definition result.ocultation_exists equals true
  definition result.fraudulent_means_used equals true
  definition result.false_or_falsified_documents_used equals true
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  assertion result.sanction_base = $10,000.00
  assertion result.infringement_class = VerySerious
  assertion result.minimum_penalty_percentage = 100%
  assertion result.maximum_penalty_percentage = 150%
```

```catala
#[test]
declaration scope Test_Art193_1_La_Regularizacion_Del_Articulo_27_No_Excluye_Nada:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyImproperRefunds

scope Test_Art193_1_La_Regularizacion_Del_Articulo_27_No_Excluye_Nada:
  # Art. 193.1: la infracción por obtener indebidamente devoluciones no lleva la salvedad del art. 27
  # que el art. 192.1 pone a la suya, así que la misma situación regularizada del caso del art. 192
  # sigue publicando su clase y sus porcentajes. Ese contraste prueba que la exclusión es del art. 192
  # y no del bloque (ADR 029 §4.1 y §4.6.2).
  definition result.refund_obtained_amount equals $5,000.00
  definition result.ocultation_exists equals true
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  assertion result.sanction_base = $5,000.00
  assertion result.infringement_class = Serious
  assertion result.minimum_penalty_percentage = 50%
  assertion result.maximum_penalty_percentage = 100%
```

```catala
#[test]
declaration scope Test_Art193_Negativo_Devolucion_Negativa:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyImproperRefunds

scope Test_Art193_Negativo_Devolucion_Negativa:
  # Art. 193.1 y ADR 029 §4.4: la base es la cantidad devuelta indebidamente, sin operación y sin
  # acotar en $0; una devolución negativa —fuera de dominio del llamador— conserva su signo y no
  # alcanza la clase grave.
  definition result.refund_obtained_amount equals -$1,000.00
  definition result.ocultation_exists equals true
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  assertion result.sanction_base = -$1,000.00
  assertion result.infringement_class = Minor
```
