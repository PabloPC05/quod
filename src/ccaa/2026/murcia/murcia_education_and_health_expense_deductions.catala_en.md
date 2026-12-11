> Module Murcia_education_and_health_expense_deductions
> Using Fiscal_types

# Decreto Legislativo 1/2010, de 5 de noviembre (Región de Murcia) — Artículos 1.Diecisiete, 1.Veintiuno y 1.Veintitrés: deducciones por enseñanza de idiomas, cristales graduados y gastos de enfermedades raras

Texto literal copiado sin modificar de `sources/ccaa/2026/murcia/BOE-A-2011-10542.md`
(`BOE-A-2011-10542`, norma `CCAA_MURCIA` del `sources/MANIFEST.json`, commit
`902fb303105ff498f4a69fb57d09f814e1c0e1d5`, SHA-256
`8569e361abe5c359b06d124775c08a99a31c327210edb36f215849c74a8917f0`), que es el Texto Refundido de
las disposiciones legales vigentes en la Región de Murcia en materia de tributos cedidos. Los tres
preceptos se copian de las líneas 523 a 530, 627 a 630 y 645 a 650 del fichero, que es el bloque
que fijan los `source_lines` del ticket `W2-MU-16` (`docs/wave2_backlog/murcia.json`).

El *scope* del módulo es la `catala-metadata` congelada por el Planner (huella
`b15fb73e7bb3070b48df163974570caa5ebe0bc3c6ccced358452dc2d7fd7291`) y se reproduce abajo sin
cambios. Los tres artículos son deducciones de la cuota íntegra autonómica con la misma estructura
—un porcentaje o el 100 por 100 de unas cantidades satisfechas, acotado en un máximo— y se modelan
en tres *scopes* independientes porque sus límites y sus hechos son distintos.

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **Un elemento por hijo en idiomas, porque el límite es por hijo (art. 1.Diecisiete.1 y ADR 004
   §8).** El precepto fija «el límite de 300 euros por hijo», así que la entrada es una lista con un
   elemento por hijo con derecho al mínimo por descendientes y el tope se aplica dentro del recorrido,
   nunca sobre importe agregado: con dos hijos y gastos de 2.000,00 y 100,00 euros la deducción es
   300,00 + 15,00 = 315,00 euros, mientras que un solo tope sobre el total daría 315,00 también aquí
   pero 300,00 si los dos hijos agotan su límite. La lista llega ya depurada: el llamador excluye a
   los hijos que no den derecho al mínimo por descendientes, que es la condición del apartado 1 y un
   hecho que no está en `sources/` para este módulo (ADR 003 §4.2).

2. **El límite de renta del art. 1.Diecisiete.1 es estricto y distinto por modalidad.** «Sea inferior
   a 25.000 euros en declaraciones individuales y 40.000 euros en conjuntas» es `<` en las dos
   modalidades (ADR 003 §1.1): 24.999,99 euros en individual dan derecho y 25.000,00 lo retiran;
   39.999,99 en conjunta dan derecho y 40.000,00 lo retiran. Se compara la suma de las dos bases
   imponibles, que se conserva con su signo si la general es negativa (arts. 48.a y 50.3 LIRPF, ADR
   003 §4.1): el límite se cumple igual y no se recorta.

3. **El prorrateo del art. 1.Diecisiete.2 lo cuantifica el llamador.** «Si los hijos conviven con
   ambos padres y estos optan por la tributación individual, la deducción se prorratea por partes
   iguales en la declaración de cada uno de ellos»: `taxpayers_sharing_deduction` es el número de
   declarantes con derecho a la deducción y el módulo reparte la deducción de cada hijo, ya acotada en
   sus 300 euros, entre ese número. La convivencia con ambos padres y la opción por la tributación
   individual son hechos del llamador (ADR 003 §4.4); **en tributación conjunta el llamador entrega
   `1`**, porque el apartado 2 solo prorratea en la individual. El divisor se blinda con
   `Integer.max of (…, 1)` para que un dato fuera de contrato no llegue nunca al denominador.

4. **Un único redondeo al cerrar la suma de idiomas (ADR 003 §3.c.1 y §3.d.1).** El 15 por 100 de
   cada hijo, su tope de 300 euros y el reparto entre declarantes se componen en `decimal` —que es el
   tipo que la spec congelada da a `amount_per_child`— y se convierten a `money` una sola vez sobre la
   suma, porque la deducción del contribuyente es una sola magnitud legal y la AEAT arrastra la cadena
   exacta hasta el céntimo final (ADR 003 §3.d.1). No hay ningún producto ni división encadenado sobre
   `money`: el tope de 300 euros se aplica en `decimal` sobre el porcentaje y el reparto se hace con la
   misma fracción. El caso que separa los dos criterios está en los tests del ticket (dos hijos con
   0,10 euros de gasto: 0,015 + 0,015 = 0,03 euros frente a los 0,04 de un redondeo por sumando).

5. **Suelo en `$0` en cada sumando y en el total (ADR 003 §4.1).** Toda deducción en cuota es una
   minoración y nunca es negativa: un gasto negativo —entrada fuera de dominio que el ticket declara
   con la clase `negative_money`— aporta `$0` en lugar de restar del resto de los hijos, y el importe
   de los otros dos *scopes* se acota igual con `Money.max of $0, (…)`.

6. **La edad del art. 1.Veintiuno es del llamador.** El precepto exige que los cristales, lentes y
   soluciones «para los menores de doce años por los que se apliquen el mínimo por descendientes». La
   `catala-metadata` congelada no recibe ni la edad ni la lista de hijos, sino el importe ya depurado:
   `optical_aid_expenses` son las cantidades satisfechas por los menores de doce años que generan el
   mínimo por descendientes, de modo que la comprobación de la edad —que el Manual 2025 mide «en el
   momento en el que se satisfagan las cantidades, no resultando imprescindible que el requisito de
   edad se cumpla a la fecha de devengo»— es una precondición del llamador (ADR 003 §4.2 y §4.4) y no
   se recalcula aquí. El umbral de 12 años no es una frontera que este módulo pueda probar porque no
   recibe la edad.

7. **Enfermedades raras: el 100 por 100 de las cantidades, con el límite de 300 euros (art.
   1.Veintitrés).** El precepto no fija porcentaje y el Manual práctico de Renta 2025 aplica «el 100
   por 100 de las cantidades satisfechas» con un límite de «300 euros por declaración», que es la
   lectura congelada por el Planner (nota 4 del ticket y duda D-5 de la spec). El límite es por
   declaración y no por persona afectada, así que la entrada es un único importe —ya agregado por el
   llamador— y no una lista.

8. **La acreditación documental no se modela.** El art. 1.Diecisiete.3 exige «disponer de los
   justificantes acreditativos del pago» y el art. 1.Veintitrés exige que los gastos «se acreditarán
   mediante la correspondiente factura». Ningún precepto fijado convierte la tenencia del justificante
   en un requisito cuyo incumplimiento reduzca el importe de la deducción: es un hecho acreditado del
   llamador (ADR 003 §4.2) y no entra como entrada del módulo.

```catala-metadata
declaration structure MurciaLanguageCourseExpense:
  # Art. 1.Diecisiete.1: cantidades pagadas por el aprendizaje extraescolar de idiomas
  # extranjeros de cada hijo que dé derecho al mínimo por descendientes.
  data language_course_expense content money

declaration scope MurciaLanguageLearningDeduction:
  # Art. 1.Diecisiete.1: «una deducción del 15 % de las cantidades pagadas por los gastos de
  # aprendizaje extraescolar de idiomas extranjeros [...] con el límite de 300 euros por
  # hijo». Un elemento por hijo, porque el límite es por hijo.
  input entitled_children content list of MurciaLanguageCourseExpense
  # Art. 1.Diecisiete.1: «El contribuyente cuya suma de la base imponible general y del
  # ahorro sea inferior a 25.000 euros en declaraciones individuales y 40.000 euros en
  # conjuntas»; el límite es estricto en las dos modalidades.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 1.Diecisiete.2: «la deducción se prorratea por partes iguales en la declaración de
  # cada uno de ellos» cuando los hijos conviven con ambos padres y tributan individualmente.
  input taxpayers_sharing_deduction content integer
  internal maximum_deduction_per_child content money
  internal amount_per_child content list of decimal
  internal income_limit_met content boolean
  output language_learning_deduction content money

declaration scope MurciaOpticalAidDeduction:
  # Art. 1.Veintiuno: «una deducción del 30 % de las cantidades satisfechas en el período
  # impositivo por la adquisición de cristales graduados, lentes de contacto y soluciones de
  # limpieza para los menores de doce años por los que se apliquen el mínimo por
  # descendientes. El importe máximo de la deducción será de 100 euros». El Manual 2025
  # precisa que la edad se mide al satisfacer las cantidades, no en la fecha de devengo.
  input optical_aid_expenses content money
  internal maximum_deduction content money
  internal coefficient content decimal
  output optical_aid_deduction content money

declaration scope MurciaRareDiseaseDeduction:
  # Art. 1.Veintitrés: «podrán deducir las cantidades satisfechas en el periodo impositivo
  # con destino al tratamiento y cuidado de las personas afectadas por las enfermedades
  # denominadas «raras», con un límite de 300 euros». El Manual 2025 lo aplica al 100 por
  # 100 de las cantidades y fija el límite «por declaración».
  input rare_disease_expenses content money
  internal maximum_deduction content money
  output rare_disease_deduction content money
```

## Artículo 1.Diecisiete. Deducción por gastos de enseñanza de idiomas.

Diecisiete. Deducción por gastos de enseñanza de idiomas.

1\. El contribuyente cuya suma de la base imponible general y del ahorro sea inferior a 25.000 euros en declaraciones individuales y 40.000 euros en conjuntas puede aplicar una deducción del 15 % de las cantidades pagadas por los gastos de aprendizaje extraescolar de idiomas extranjeros por los hijos que cursen los estudios correspondientes al segundo ciclo de educación infantil, educación primaria, educación secundaria obligatoria, bachillerato y ciclos formativos de formación profesional específica, con el límite de 300 euros por hijo siempre que este dé derecho a la deducción del mínimo por descendientes.

2\. Si los hijos conviven con ambos padres y estos optan por la tributación individual, la deducción se prorratea por partes iguales en la declaración de cada uno de ellos.

3\. El contribuyente deberá disponer de los justificantes acreditativos del pago de las enseñanzas objeto de deducción.

Contrato de las entradas (lo que entrega el llamador y con qué cita):

- `entitled_children`: un elemento por hijo con derecho al mínimo por descendientes; su
  `language_course_expense` es el gasto de aprendizaje extraescolar de idiomas extranjeros del curso,
  ya calificado como tal por el llamador (art. 1.Diecisiete.1).
- `general_tax_base` y `savings_tax_base`: la base imponible general y la del ahorro del contribuyente
  (`W1-13`, `GeneralTaxBase.general_tax_base` y `SavingsTaxBase.savings_tax_base`).
- `filing_mode`: `Individual` o `Joint`, la modalidad de tributación del contribuyente.
- `taxpayers_sharing_deduction`: el número de declarantes con derecho a la deducción del apartado 2;
  `1` cuando tributa individualmente sin prorrateo o cuando la declaración es conjunta.

```catala
scope MurciaLanguageLearningDeduction:
  # Art. 1.Diecisiete.1: «con el límite de 300 euros por hijo». Es un tope por hijo y no por
  # declaración (ADR 004 §8): se aplica dentro del recorrido de la lista y no sobre el total.
  definition maximum_deduction_per_child equals $300.00

  # Art. 1.Diecisiete.1: «El contribuyente cuya suma de la base imponible general y del ahorro sea
  # inferior a 25.000 euros en declaraciones individuales y 40.000 euros en conjuntas». «Inferior a»
  # es `<` en las dos modalidades (ADR 003 §1.1): el valor exacto queda fuera. La suma conserva el
  # signo de una base general negativa (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1).
  definition income_limit_met equals
    if filing_mode = Individual
    then (general_tax_base + savings_tax_base) < $25,000.00
    else (general_tax_base + savings_tax_base) < $40,000.00

  # Arts. 1.Diecisiete.1 y 1.Diecisiete.2: el 15 % del gasto de cada hijo, acotado en los 300 euros
  # del apartado 1 y repartido por partes iguales entre los declarantes del apartado 2. Toda la
  # cadena se compone en `decimal` —es el tipo que la spec congelada da a `amount_per_child`— y se
  # convierte a `money` una sola vez al cerrar la suma, que es el redondeo único por magnitud legal
  # del ADR 003 §3.d.1. El `Decimal.max` deja en cero un gasto negativo (clase `negative_money` del
  # ticket) para que no reste de los demás hijos, y el divisor se blinda con `Integer.max of (…, 1)`
  # para que un dato fuera de contrato no llegue al denominador (ADR 003 §4.4).
  definition amount_per_child equals
    map each child among entitled_children to
      (Decimal.max of 0.0,
         (Decimal.min of (decimal of maximum_deduction_per_child),
            (15% * (decimal of child.language_course_expense))))
      / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))

  # Art. 1.Diecisiete.1: sin la suma de bases inferior a los umbrales del precepto no hay derecho a la
  # deducción. Es la regla base del importe y la concede la excepción positiva de abajo, sin ningún
  # `not` (AGENTS.md §1.2).
  label no_right_to_language_learning_deduction_art_1_diecisiete_1
  definition language_learning_deduction equals $0.00

  # Arts. 1.Diecisiete.1 y 1.Diecisiete.2: la deducción es la suma de los importes por hijo, cada uno
  # ya acotado en sus 300 euros y repartido entre los declarantes. La única conversión a `money` es la
  # del total (ADR 003 §3.c.1 y §3.d.1) y el resultado no puede ser negativo porque ningún sumando lo
  # es (ADR 003 §4.1).
  label language_learning_deduction_art_1_diecisiete_1
  exception no_right_to_language_learning_deduction_art_1_diecisiete_1
  definition language_learning_deduction
  under condition income_limit_met
  consequence equals $1.00 * (Decimal.sum of amount_per_child)
```

## Artículo 1.Veintiuno. Deducción por cristales graduados, lentes de contacto y soluciones de limpieza.

Veintiuno. Deducción por cristales graduados, lentes de contacto y soluciones de limpieza.

Los contribuyentes podrán aplicar una deducción del 30 % de las cantidades satisfechas en el período impositivo por la adquisición de cristales graduados, lentes de contacto y soluciones de limpieza para los menores de doce años por los que se apliquen el mínimo por descendientes. El importe máximo de la deducción será de 100 euros.

Contrato de la entrada: `optical_aid_expenses` son las cantidades satisfechas en el período impositivo
por la adquisición de cristales graduados, lentes de contacto y soluciones de limpieza de los menores
de doce años por los que se aplique el mínimo por descendientes (art. 1.Veintiuno), ya depuradas por el
llamador: la edad se mide al satisfacer las cantidades según el Manual 2025 y no se recalcula aquí.

```catala
scope MurciaOpticalAidDeduction:
  # Art. 1.Veintiuno: «una deducción del 30 % de las cantidades satisfechas en el período impositivo».
  # El tipo se arrastra en `decimal` y se convierte a `money` una sola vez (ADR 003 §3.d.1).
  definition coefficient equals 30%

  # Art. 1.Veintiuno: «El importe máximo de la deducción será de 100 euros». El Manual 2025 lo fija
  # «por declaración», así que el tope se aplica al resultado y no por cada persona.
  definition maximum_deduction equals $100.00

  # Art. 1.Veintiuno: el 30 % de las cantidades satisfechas, acotado en los 100 euros del precepto y
  # con suelo en `$0`, porque una deducción en cuota nunca es negativa y un importe de entrada
  # negativo —clase `negative_money` del ticket— no puede restar de la cuota (ADR 003 §4.1). El
  # porcentaje se compone en `decimal` dentro del producto que se convierte a `money` una sola vez
  # (ADR 003 §3.d.1) y el tope entra después con `Money.min` sobre ese producto ya compuesto, con el
  # segundo argumento entre paréntesis (ADR 003 §3.b).
  definition optical_aid_deduction equals
    Money.max of $0.00,
      (Money.min of maximum_deduction,
         ($1.00 * (coefficient * (decimal of optical_aid_expenses))))
```

## Artículo 1.Veintitrés. Deducción por gastos asociados a las Enfermedades Raras.

Veintitrés. Deducción por gastos asociados a las Enfermedades Raras.

Los contribuyentes podrán deducir las cantidades satisfechas en el periodo impositivo con destino al tratamiento y cuidado de las personas afectadas por las enfermedades denominadas «raras», con un límite de 300 euros.

Estos gastos podrán ir destinados al propio contribuyente, su cónyuge y aquellas personas que den derecho a la aplicación de los mínimos familiares por descendientes y ascendientes y se acreditarán mediante la correspondiente factura.

Contrato de la entrada: `rare_disease_expenses` son las cantidades satisfechas en el período
impositivo con destino al tratamiento y cuidado de las personas afectadas por las enfermedades raras
—el propio contribuyente, su cónyuge o las personas que den derecho a los mínimos familiares—, ya
agregadas por el llamador y acreditadas con factura (art. 1.Veintitrés). El precepto no fija
porcentaje: se aplica el 100 por 100 de esas cantidades, que es la lectura congelada de la spec.

```catala
scope MurciaRareDiseaseDeduction:
  # Art. 1.Veintitrés: «con un límite de 300 euros». El Manual 2025 lo fija «por declaración», así que
  # el tope es único y no se reparte entre las personas a las que se destina el gasto.
  definition maximum_deduction equals $300.00

  # Art. 1.Veintitrés: la deducción es el 100 por 100 de las cantidades satisfechas, con el límite de
  # 300 euros por declaración y suelo en `$0`, porque una deducción en cuota nunca es negativa y un
  # importe de entrada negativo —clase `negative_money` del ticket— no puede restar de la cuota
  # (ADR 003 §4.1). No hay porcentaje que componer: el precepto no lo fija y el límite es la única
  # operación, de modo que no hay ningún redondeo intermedio que controlar.
  definition rare_disease_deduction equals
    Money.max of $0.00,
      (Money.min of maximum_deduction, rare_disease_expenses)
```
