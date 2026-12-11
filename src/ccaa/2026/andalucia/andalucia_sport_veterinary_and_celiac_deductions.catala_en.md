> Module Andalucia_sport_veterinary_and_celiac_deductions
> Using Fiscal_types

# Ley 5/2021, de 20 de octubre (Andalucía) — Artículos 22 bis, 22 ter y 22 quater: deducciones por
# ejercicio físico y práctica deportiva, por gastos veterinarios y por enfermedad celíaca

Texto literal copiado sin modificar de `sources/ccaa/2026/andalucia/BOE-A-2021-17915.md`
(`BOE-A-2021-17915`, commit `feeb17585f1e3df312b83aae43ad8f81ce6f41f2`, fijado en
`sources/MANIFEST.json`): Ley 5/2021, de 20 de octubre, de Tributos Cedidos de la Comunidad Autónoma
de Andalucía. Los tres artículos se añaden por las disposiciones finales 9.3, 9.4 y 9.5 de la
Ley 8/2025, de 22 de diciembre, con efectos desde el 1 de enero de 2025 según su disposición final
18.b). Se copia la redacción vigente en 2026 y se omiten las notas `<small>` de consolidación, que
no forman parte del texto articulado.

Los tres *scope* del módulo son la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/andalucia.json`, ticket `W2-AN-11`, huella
`37e27e37f3745be38f3d0164ed30b7d58e7359ffe11ee0ee3b27ef8ca943e4e5`) y se reproducen aquí sin
cambios:

```catala-metadata
declaration scope AndaluciaSportAndPhysicalActivityDeduction:
  # Art. 22 bis.1: 15 % de las cantidades satisfechas en el período en concepto de cuotas
  # de pertenencia o adhesión a gimnasios, centros deportivos, clubes deportivos,
  # federaciones deportivas y secciones deportivas o de recreación deportiva.
  input sport_activity_fees content money
  # Art. 22 bis.2 y 22 bis.3: el importe máximo de la deducción es de 100 euros anuales
  # por contribuyente, que la aplica en función de las cantidades que ha abonado.
  internal coefficient content decimal
  internal maximum_deduction content money
  output sport_and_physical_activity_deduction content money

declaration scope AndaluciaVeterinaryExpensesDeduction:
  # Art. 22 ter.1 y 22 ter.2: 30 % de los gastos veterinarios derivados de la adquisición
  # de animales de compañía o de la tenencia de perros de asistencia, con un importe
  # máximo de 100 euros anuales por contribuyente.
  input veterinary_expenses content money
  # Art. 22 ter.2: los gastos solo son deducibles durante el año siguiente a la fecha de
  # adquisición del animal, durante los tres años siguientes si se adquirió por adopción
  # y durante todo el período de tenencia si es un perro de asistencia.
  input animal_acquisition_or_adoption_date content date
  input animal_adopted content boolean
  input assistance_dog content boolean
  input accrual_date content date
  # Art. 22 ter.5.c): suma de la base imponible general y de la del ahorro del
  # contribuyente.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 22 ter.6: la deducción solo es aplicable a las adquisiciones formalizadas a
  # partir del 1 de enero de 2025, salvo los perros de asistencia.
  internal qualifying_expense_period_met content boolean
  internal income_limit_met content boolean
  internal coefficient content decimal
  internal maximum_deduction content money
  output veterinary_expenses_deduction content money

declaration scope AndaluciaCeliacDiseaseFamilyDeduction:
  # Art. 22 quater.1: 100 euros por cada persona integrante del núcleo familiar que tenga
  # enfermedad celíaca diagnosticada. Art. 22 quater.2: el núcleo familiar son el
  # contribuyente, su cónyuge o pareja y las personas que le den derecho al mínimo por
  # ascendientes o descendientes.
  input celiac_family_members_count content integer
  # Art. 22 quater.3: cuando dos o más contribuyentes tengan derecho por razón de una
  # misma persona, el importe se distribuye por partes iguales.
  input taxpayers_sharing_deduction content integer
  internal amount_per_member content money
  internal sharing_share content decimal
  output celiac_disease_family_deduction content money
```

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **Los porcentajes se componen en `decimal` y se convierten a `money` una sola vez (ADR 003 §3.a
   y §3.c.1, `AGENTS.md` §5.4).** El 15 % del art. 22 bis.1 y el 30 % del art. 22 ter.1 se escriben
   como las fracciones `15%` y `30%` y se aplican sobre la cantidad satisfecha en un único producto
   sobre `money`, que es el único punto de la cadena que redondea al céntimo.

2. **El tope de 100 euros es una cuantía legal sobre `money` y se aplica con `Money.min`, no con una
   comparación (ADR 003 §3.b).** El art. 22 bis.2 lo llama «importe máximo» y el art. 22 ter.2
   «importe máximo de la deducción»: por debajo del tope la deducción es exactamente el porcentaje
   del gasto —99,99 euros se quedan en 99,99— y a partir de él la deducción es 100,00 euros, también
   cuando el porcentaje daría 120,00 o 150,00. El tope no se prorratea: es por contribuyente y es el
   llamador quien imputa a cada uno las cantidades que ha abonado (arts. 22 bis.3 y 22 ter.2, último
   párrafo).

3. **Ninguna de las tres deducciones puede ser negativa (ADR 003 §4.1).** Una cantidad satisfecha
   negativa es un dato fuera de dominio del llamador y su efecto no puede ser una deducción
   negativa, de modo que cada salida se acota con `Money.max of $0, (…)` y cada *scope* tiene una
   regla base de importe cero con la concesión como `exception` bajo una condición positiva, sin
   ningún `not` (`AGENTS.md` §1.2). En el art. 22 quater la regla base es el contador de personas
   con enfermedad celíaca diagnosticada, acotado en 0.

4. **El límite de renta del art. 22 ter.5.c) es `<=` y depende de la modalidad (ADR 003 §1.1).**
   «No supere» es `<=`: 80.000,00 euros exactos en tributación individual y 100.000,00 en conjunta
   dan derecho, y el céntimo siguiente lo quita. Se mide sobre la suma de las bases imponibles
   general y del ahorro con el signo que traigan (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1): una base
   general negativa se conserva y el límite se cumple igual. Los dos umbrales no se sustituyen por
   un tope único de declaración porque el precepto fija uno por modalidad.

5. **El período de gasto del art. 22 ter.2 se modela como la ventana de fechas del ADR 003 §2.1 y
   §2.2.** «Durante el año siguiente a la fecha de adquisición» es `F < fecha <= F + 1 año` y
   «durante los tres años siguientes a la fecha de la adopción» es `F < fecha <= F + 3 años`: el día
   de la adquisición queda excluido del cómputo (art. 5.1 del Código Civil) y el último día entra.
   Las dos sumas se hacen con `Date.add_round_down`, que devuelve el último día del mes cuando el
   día equivalente no existe (29 de febrero más un año, 31 de enero más un mes), en lugar de `+ N
   year`, que en Catala 1.3.2 lanza `ambiguous date computation`.

6. **«Todo el período de tenencia» del art. 22 ter.2.c) no tiene fecha de cierre.** Para el perro de
   asistencia basta con que la fecha de devengo no sea anterior a la adquisición (el día del hecho
   dentro del período sí cuenta, ADR 003 §2.1), y el art. 22 ter.6 exime a estos animales de la
   exigencia de que la adquisición se haya formalizado a partir del 1 de enero de 2025. La ventana
   del año o de los tres años no se les aplica.

7. **El 1 de enero de 2025 es `>=` y la compara el propio módulo (ADR 003 §1.1, «a partir de» con el
   umbral como primer día).** Los gastos solo son deducibles si la fecha de devengo del período cae
   en 2025 o después, y —salvo los perros de asistencia— la adquisición o adopción tiene que estar
   formalizada el 1 de enero de 2025 o más tarde (art. 22 ter.6, primer inciso).

8. **El reparto por partes iguales del art. 22 quater.3 se compone en `decimal` (ADR 003 §3.c.1).**
   El importe de 100 euros por persona integrante del núcleo familiar con enfermedad celíaca se
   multiplica por el número de personas y por la parte de cada contribuyente en un único producto
   sobre `money`: 100 euros con un contribuyente, 50,00 con dos por la misma persona, y 100,00 entre
   tres contribuyentes dan 33,33, no 33,34. El contador de contribuyentes se blinda con
   `Integer.max of (…, 1)` para que un valor fuera de contrato no divida por cero (clase
   `zero_divisor` del ticket) y el de personas con `Integer.max of (…, 0)`.

9. **Los hechos acreditados llegan del llamador.** El diagnóstico de enfermedad celíaca con informe
   médico oficial del art. 22 quater.4, la condición de animal de compañía o de perro de asistencia
   según el art. 22 ter.3 —que remite a la Ley 7/2023 y al Real Decreto 409/2025, ninguno de los dos
   en `sources/MANIFEST.json`—, la adopción, la fecha de adquisición y las dos bases imponibles son
   entradas ya calificadas (ADR 003 §4.2); el módulo no las comprueba ni las recalcula. La
   justificación documental del art. 22 bis.4 y del art. 60 tampoco se modela: es una obligación
   formal del contribuyente, no una magnitud.

## Artículo 22 bis. Deducción para fomentar el ejercicio físico y la práctica deportiva.

###### Artículo 22 bis. Deducción para fomentar el ejercicio físico y la práctica deportiva.

1\. Los contribuyentes podrán aplicar una deducción en la cuota íntegra autonómica del impuesto sobre la renta de las personas físicas del 15% de las cantidades satisfechas en el periodo impositivo en concepto de cuotas de pertenencia o adhesión a gimnasios, centros deportivos, clubes deportivos, federaciones deportivas y secciones deportivas o de recreación deportiva de otras entidades no deportivas, para el desarrollo de actividades de ejercicio físico o práctica deportiva por el contribuyente o por su cónyuge o pareja inscrita en el Registro de Parejas de Hecho de la Comunidad Autónoma de Andalucía o en registros análogos de otras Administraciones Públicas, o por aquellas personas que den derecho a la aplicación del mínimo por descendientes y ascendientes regulado en la normativa estatal del impuesto sobre la renta de las personas físicas.

2\. El importe máximo de la deducción aplicable será de 100 euros anuales por contribuyente.

3\. Tendrá derecho a aplicar esta deducción el contribuyente que haya satisfecho de forma efectiva, total o parcialmente, las cantidades que constituyan el gasto objeto de la deducción, siempre que las actividades se realicen por las personas a que se refiere el apartado 1.

Cuando el gasto haya sido satisfecho por varios contribuyentes, la deducción se aplicará en función de las cantidades efectivamente abonadas por cada uno, respetando en todo caso el límite previsto en el apartado 2.

4\. El derecho a la aplicación de esta deducción deberá justificarse conforme a lo establecido en el artículo 60.

El apartado 1 concede el 15 % de las cuotas de pertenencia o adhesión satisfechas; el apartado 2 acota
la deducción en 100 euros anuales por contribuyente; el apartado 3 atribuye el derecho a quien
satisface el gasto y reparte la deducción en función de lo abonado por cada uno; y el apartado 4
remite a la obligación formal del art. 60. El *scope* recibe las cantidades ya imputadas al
contribuyente, de modo que el reparto del apartado 3 lo hace el llamador.

```catala
scope AndaluciaSportAndPhysicalActivityDeduction:
  # Art. 22 bis.1: «del 15% de las cantidades satisfechas en el periodo impositivo». El porcentaje
  # es una fracción en `decimal` (ADR 003 §3.a) y se aplica en un único producto sobre `money`.
  definition coefficient equals 15%

  # Art. 22 bis.2: «El importe máximo de la deducción aplicable será de 100 euros anuales por
  # contribuyente». Es una cuantía legal en `money`, no un umbral de comparación.
  definition maximum_deduction equals $100.00

  # Art. 22 bis.1 y 22 bis.2: el 15 % de las cantidades efectivamente abonadas por el contribuyente,
  # acotado en el máximo legal. El producto sobre `money` es único y redondea una sola vez al
  # céntimo (ADR 003 §3.c.1 y §3.d.1); el tope se aplica con `Money.min` (ADR 003 §3.b) y una
  # cantidad satisfecha negativa no puede producir una deducción negativa (ADR 003 §4.1).
  definition sport_and_physical_activity_deduction equals
    Money.max of $0, (Money.min of maximum_deduction, (sport_activity_fees * coefficient))
```

## Artículo 22 ter. Deducción por gastos veterinarios derivados de la adquisición de animales de compañía o de la tenencia de perros de asistencia.

###### Artículo 22 ter. Deducción por gastos veterinarios derivados de la adquisición de animales de compañía o de la tenencia de perros de asistencia.

1\. Los contribuyentes podrán aplicar una deducción en la cuota íntegra autonómica del impuesto sobre la renta de las personas físicas del 30% de las cantidades satisfechas en el periodo impositivo en concepto de gastos veterinarios derivados de la adquisición de animales de compañía o de la tenencia de perros de asistencia.

2\. El importe máximo de la deducción será de 100 euros anuales por contribuyente y será aplicable en relación con los gastos veterinarios satisfechos por el contribuyente desde el 1 de enero de 2025 y durante los periodos siguientes:

a) Con carácter general, durante el año siguiente a la fecha de adquisición del animal de compañía.

b) En caso de que la adquisición del animal de compañía se realice mediante adopción, durante los tres años siguientes a la fecha de la adopción.

c) En el supuesto de que se trate de un perro de asistencia, durante todo el periodo de tenencia del animal por parte del contribuyente.

3\. A los efectos de este artículo, se entenderá por:

a) Animales de compañía, los definidos en el párrafo a) del artículo 3 de la Ley 7/2023, de 28 de marzo, de protección de los derechos y el bienestar de los animales o norma que la sustituya.

b) Perros de asistencia, los definidos en el párrafo cc) del artículo 3 de la Ley 7/2023, de 28 de marzo, y en el Real Decreto 409/2025, de 27 de mayo, por el que se regula la actividad y bienestar de los perros de asistencia, que lo desarrolla.

A estos efectos, se entenderán comprendidos en esta definición los perros de aviso que, cumpliendo los requisitos establecidos en el Real Decreto 409/2025, de 27 de mayo, estén destinados a la protección y acompañamiento de las víctimas de violencia de género, siempre que estas tengan dicha consideración conforme a lo previsto en la Ley 13/2007, de 26 de noviembre, de medidas de prevención y protección integral contra la violencia de género, o en las normas que las sustituyan.

4\. Tendrán la consideración de gastos veterinarios derivados de la adquisición de animales de compañía o de la tenencia de perros de asistencia los siguientes, siempre que hayan sido efectivamente satisfechos por el contribuyente:

a) Los relativos a vacunaciones, desparasitación y demás tratamientos que resulten obligatorios conforme a lo dispuesto en el artículo 3 de la Orden de la Consejería de Agricultura y Pesca, de 19 de abril de 2010, por la que se establecen los tratamientos obligatorios de los animales de compañía, los datos para su identificación en la venta y los métodos de sacrificio de los mismos en la Comunidad Autónoma de Andalucía, o norma que la sustituya.

b) Los gastos de esterilización del animal, cuando dicha intervención sea preceptiva de conformidad con lo dispuesto en los artículos 23.1.a) y 26.i) de la Ley 7/2023, de 28 de marzo, y en el artículo 29 de la Ley 11/2003, de 24 de noviembre, de protección de los animales, o en las normas que las sustituyan.

5\. La deducción solo será aplicable cuando concurran los siguientes requisitos:

a) En caso de que la adquisición del animal de compañía por el contribuyente se produzca mediante venta, cesión o adopción, esta deberá realizarse conforme a lo previsto en los artículos 55, 56, 57 y 58 de la Ley 7/2023, de 28 de marzo.

b) Que los gastos estén debidamente justificados mediante factura expedida por profesional o centro veterinario legalmente autorizado.

c) Que la suma de la base imponible general y del ahorro del contribuyente no supere los 80.000 euros en tributación individual ni los 100.000 euros en tributación conjunta.

6\. En el caso de adquisición de animales de compañía, la deducción solo será aplicable para aquellas adquisiciones formalizadas a partir del 1 de enero de 2025. Esta limitación no resultará de aplicación a los perros de asistencia, sin perjuicio de lo dispuesto en el apartado 2.c).

El apartado 1 concede el 30 % de los gastos veterinarios; el apartado 2 acota la deducción en 100
euros anuales por contribuyente y fija la ventana temporal de los gastos —un año desde la
adquisición, tres desde la adopción y todo el período de tenencia del perro de asistencia—; el
apartado 4 enumera los gastos que tienen esa consideración, siempre que los haya satisfecho el
contribuyente; el apartado 5.c) exige que la suma de las bases imponibles no supere 80.000 euros en
individual ni 100.000 en conjunta; y el apartado 6 limita el derecho a las adquisiciones
formalizadas desde el 1 de enero de 2025, salvo los perros de asistencia.

```catala
scope AndaluciaVeterinaryExpensesDeduction:
  # Art. 22 ter.1: «del 30% de las cantidades satisfechas en el periodo impositivo en concepto de
  # gastos veterinarios». Fracción en `decimal` (ADR 003 §3.a), aplicada en un único producto.
  definition coefficient equals 30%

  # Art. 22 ter.1 y 22 ter.2: «El importe máximo de la deducción será de 100 euros anuales por
  # contribuyente». Cuantía legal en `money`.
  definition maximum_deduction equals $100.00

  # Art. 22 ter.5.c): «que la suma de la base imponible general y del ahorro del contribuyente no
  # supere los 80.000 euros en tributación individual ni los 100.000 euros en tributación conjunta».
  # «No supere» es `<=` (ADR 003 §1.1): el valor exacto del umbral da derecho y el céntimo siguiente
  # lo quita. Las bases se suman con el signo que traigan (ADR 003 §4.1).
  definition income_limit_met equals
    if filing_mode = Individual
    then (general_tax_base + savings_tax_base) <= $80,000.00
    else (general_tax_base + savings_tax_base) <= $100,000.00

  # Art. 22 ter.2 y 22 ter.6: la deducción se aplica a los gastos satisfechos «desde el 1 de enero de
  # 2025 y durante los periodos siguientes», y solo a las adquisiciones formalizadas a partir de esa
  # fecha salvo que se trate de un perro de asistencia.
  #
  #   - El 1 de enero de 2025 es `>=` (ADR 003 §1.1: «a partir de» con el umbral como primer día), y
  #     se comprueba sobre la fecha de devengo, que es la del período en que se satisfacen los gastos
  #     (ADR 003 §2.4).
  #   - «Durante el año siguiente a la fecha de adquisición» (letra a) es `F < fecha <= F + 1 año` y
  #     «durante los tres años siguientes a la fecha de la adopción» (letra b) es
  #     `F < fecha <= F + 3 años`: el día de partida queda excluido del cómputo y el último entra
  #     (art. 5.1 del Código Civil, ADR 003 §2.1).
  #   - Las sumas se hacen con `Date.add_round_down` para que un 29 de febrero o un 31 de enero no
  #     lancen `ambiguous date computation` y venzan el último día del mes (ADR 003 §2.2).
  #   - «Todo el período de tenencia» (letra c) no tiene fecha de cierre: basta con que la fecha de
  #     devengo no sea anterior a la adquisición (ADR 003 §2.1, el día del hecho sí cuenta), y el
  #     art. 22 ter.6 exime a estos animales de la fecha mínima de adquisición.
  definition qualifying_expense_period_met equals
    (accrual_date >= |2025-01-01|) and
      (if assistance_dog then
         accrual_date >= animal_acquisition_or_adoption_date
       else
         (animal_acquisition_or_adoption_date >= |2025-01-01|) and
           (if animal_adopted then
              accrual_date > animal_acquisition_or_adoption_date and
                accrual_date <= (Date.add_round_down of animal_acquisition_or_adoption_date, 3 year)
            else
              accrual_date > animal_acquisition_or_adoption_date and
                accrual_date <= (Date.add_round_down of animal_acquisition_or_adoption_date, 1 year)))

  # Arts. 22 ter.1, 22 ter.2 y 22 ter.5: sin gasto en la ventana temporal del apartado 2, con la
  # adquisición anterior al 1 de enero de 2025 (salvo perro de asistencia) o con la suma de las bases
  # imponibles por encima del límite del apartado 5.c), no hay deducción.
  label no_right_to_veterinary_expenses_deduction_art_22_ter
  definition veterinary_expenses_deduction equals $0

  # Arts. 22 ter.1 y 22 ter.2: el 30 % de los gastos veterinarios efectivamente satisfechos, acotado
  # en los 100 euros anuales por contribuyente. El producto sobre `money` es único y redondea una
  # sola vez al céntimo (ADR 003 §3.c.1 y §3.d.1), el tope se aplica con `Money.min` (ADR 003 §3.b)
  # y el gasto negativo no puede producir una deducción negativa (ADR 003 §4.1).
  label veterinary_expenses_deduction_art_22_ter_1
  exception no_right_to_veterinary_expenses_deduction_art_22_ter
  definition veterinary_expenses_deduction
  under condition qualifying_expense_period_met and income_limit_met
  consequence equals
    Money.max of $0, (Money.min of maximum_deduction, (veterinary_expenses * coefficient))
```

## Artículo 22 quater. Deducción para familias con enfermedad celíaca diagnosticada.

###### Artículo 22 quater. Deducción para familias con enfermedad celíaca diagnosticada.

1\. Los contribuyentes podrán aplicar en la cuota íntegra autonómica del impuesto sobre la renta de las personas físicas una deducción de 100 euros por cada persona integrante de su núcleo familiar que tenga enfermedad celíaca diagnosticada.

2\. A los exclusivos efectos de esta deducción, se consideran personas integrantes del núcleo familiar del contribuyente al propio contribuyente, su cónyuge o pareja inscrita en el Registro de Parejas de Hecho de la Comunidad Autónoma de Andalucía o en registros análogos de otras Administraciones Públicas, y a aquellas personas que le den derecho a la aplicación del mínimo por ascendientes o descendientes regulado en la normativa estatal del impuesto sobre la renta de las personas físicas.

3\. Cuando dos o más contribuyentes tengan derecho a la aplicación de la deducción por razón de una misma persona, su importe se distribuirá por partes iguales.

4\. La condición de enfermedad celíaca deberá acreditarse mediante informe médico oficial que recoja el diagnóstico definitivo conforme a los criterios reconocidos por la comunidad científica. Dicho informe deberá ser emitido:

a) Por profesionales en ejercicio en el Sistema Sanitario Público de Andalucía (SSPA) o en otros servicios de salud públicos integrados en el Sistema Nacional de Salud (SNS), debidamente identificados mediante su código numérico personal (CNP) o el homólogo que corresponda en cada Comunidad Autónoma.

b) En el caso de pacientes con aseguramiento sanitario privado, por profesionales adscritos a la entidad aseguradora correspondiente, debidamente identificados mediante su número de colegiado.

El apartado 1 concede 100 euros por cada persona integrante del núcleo familiar con enfermedad
celíaca diagnosticada; el apartado 2 define el núcleo familiar —el contribuyente, su cónyuge o pareja
y las personas que le den derecho al mínimo por ascendientes o descendientes—; el apartado 3 reparte
el importe por partes iguales cuando varios contribuyentes tengan derecho por razón de una misma
persona; y el apartado 4 exige informe médico oficial, que es un hecho acreditado del llamador.

```catala
scope AndaluciaCeliacDiseaseFamilyDeduction:
  # Art. 22 quater.1: «una deducción de 100 euros por cada persona integrante de su núcleo familiar
  # que tenga enfermedad celíaca diagnosticada». Cuantía legal en `money`.
  definition amount_per_member equals $100.00

  # Art. 22 quater.3: «su importe se distribuirá por partes iguales» entre los contribuyentes con
  # derecho por razón de la misma persona. La parte se compone en `decimal` para no redondear dos
  # veces (ADR 003 §3.c.1) y el número de contribuyentes es una precondición (entero >= 1) que se
  # blinda con `Integer.max of (…, 1)` para que el valor fuera de contrato 0 no divida por cero
  # (clase `zero_divisor` del ticket).
  definition sharing_share equals
    1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))

  # Arts. 22 quater.1 y 22 quater.3: 100 euros por persona con enfermedad celíaca diagnosticada,
  # repartidos por partes iguales. El número de personas es un contador que se acota en 0 y la cadena
  # se compone en `decimal` para que el único producto sobre `money` redondee una sola vez al céntimo
  # (ADR 003 §3.c.1 y §3.d.1): 100 euros entre tres contribuyentes dan 33,33. La deducción nunca es
  # negativa (ADR 003 §4.1).
  definition celiac_disease_family_deduction equals
    Money.max of $0,
      (amount_per_member * ((decimal of (Integer.max of (celiac_family_members_count, 0))) * sharing_share))
```

## Artículo 60. Obligaciones formales.

###### Artículo 60. Obligaciones formales.

1\. Los contribuyentes del impuesto sobre la renta de las personas físicas estarán obligados a conservar durante el plazo máximo de prescripción los justificantes y documentos que acrediten el derecho a disfrutar de las deducciones de la cuota íntegra autonómica que se contemplan en la presente Ley y que hayan aplicado en sus declaraciones por dicho impuesto.

2\. Mediante orden del titular de la Consejería competente en materia de Hacienda podrán establecerse obligaciones específicas de justificación, destinadas al control de las deducciones a que se refiere el apartado anterior.

El art. 22 bis.4 remite a este precepto. La conservación de los justificantes y las obligaciones
específicas de justificación son obligaciones formales del contribuyente y no magnitudes del
impuesto, de modo que ningún *scope* de este módulo las recibe ni las comprueba: la factura del
art. 22 ter.5.b) y el informe médico del art. 22 quater.4 llegan al llamador como hechos acreditados
(ADR 003 §4.2).
