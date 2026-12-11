> Module Canarias_home_works_deductions
> Using Fiscal_types

# Canarias — Artículos 14 bis, 14 ter y 14 quater: obras de rehabilitación energética, adecuación de la vivienda habitual por discapacidad y límite conjunto del 15 %

Texto literal copiado sin modificar de `sources/ccaa/2026/canarias/BOC-j-2009-90008.md`
(`BOC-j-2009-90008`, commit `7951aeec6dd13c96af46133e271ba20e790e01e2`, fijado en
`sources/MANIFEST.json`): Decreto Legislativo 1/2009, de 21 de abril, por el que se aprueba el Texto
Refundido de las disposiciones legales vigentes dictadas por la Comunidad Autónoma de Canarias en
materia de tributos cedidos. Se copian las líneas 513 a 543 (art. 14 bis), 545 a 571 (art. 14 ter) y
573 a 577 (art. 14 quater), que son el cuerpo vigente en 2026. Las nueve notas `<small>` de
consolidación se transcriben como viñetas —`>` al principio de línea es una directiva de Catala y no
se puede reproducir tal cual—, conforme a `sources/README.md`: son historial de reformas y no forman
parte del texto articulado. El fichero fijado no contiene redacción con efectos 1 de enero de 2027
(`AGENTS.md` §5.10).

Los otros dos miembros del bloque que el art. 14 quater menciona —los arts. 6 y 14, deducciones por
restauración de bienes de interés cultural y por inversión en vivienda habitual— viven en el módulo
`Canarias_built_heritage_and_home_investment_deductions` (ticket W2-CA-06, `AGENTS.md` §5) y llegan
aquí como importes ya calculados, en una lista ordenada por número de artículo.

Decisiones de modelado que la letra de los artículos no cierra y que se aplican aquí:

1. **La base máxima de 7.000 euros es una cota de la base, no del importe (art. 14 bis.3).** El
   apartado 3 dice «La base máxima anual de esta deducción será de 7000 euros por contribuyente» y el
   apartado 1 fija por separado «el límite del 10 % de la cuota íntegra autonómica». Por eso
   `limited_base` acota las cantidades y el 10 % se aplica a la cuota íntegra como `quota_limit`: son
   dos techos distintos y el resultado es `min(12 % × min(cantidades; 7.000); 10 % × cuota)`. La nota
   del Planner añade la unidad que la ley no enuncia —«por contribuyente», del Manual de Renta 2025—
   y en tributación conjunta cada contribuyente aplica su propia base máxima.
2. **La cualificación de las obras es del llamador (art. 14 bis.1, 2 y 4).** El apartado 1 define las
   obras de rehabilitación energética, exige que la vivienda sea propiedad del contribuyente y excluye
   garajes, jardines, parques, piscinas e instalaciones deportivas; el 2 pide los certificados de
   calificación energética inscritos en el registro autonómico, antes y después de la obra; el 4
   excluye mobiliario y electrodomésticos. Ninguna de esas circunstancias es un importe ni una
   condición de la cuota: entran como hecho acreditado del llamador (ADR 003 §4.2) y
   `rehabilitation_expenses` es la base que ya da derecho a la deducción.
3. **Los medios de pago y la factura son del llamador (art. 14 bis.3).** El apartado 3 admite tarjeta,
   transferencia, cheque nominativo o ingreso en cuenta, niega la deducción a las entregas de dinero de
   curso legal y exige factura y su conservación. Son obligaciones de acreditación, no magnitudes del
   cálculo (ADR 003 §4.2).
4. **El prorrateo entre cotitulares del art. 14 bis.5 llega hecho.** «Cuando dos o más contribuyentes
   tengan derecho a la deducción y no opten, o no puedan optar, por la tributación conjunta, su
   importe se prorrateará entre ellos por partes iguales»: la lista de entradas no tiene el número de
   cotitulares, así que cada declarante aporta la parte que le corresponde de las cantidades (ADR 003
   §4.2). Lo mismo vale para el importe imputado por la comunidad de propietarios del párrafo final del
   apartado 1.
5. **Las dos vías del art. 14 ter son alternativas, no hermanas.** El apartado 1 da la deducción al
   contribuyente con discapacidad igual o superior al 65 % y el apartado 2 la declara «igualmente
   aplicable» cuando esa discapacidad la padece el cónyuge, ascendiente o descendiente que conviva y no
   tenga rentas superiores a 35.735 euros. Son dos modos de acceso a la misma deducción sobre la misma
   base, así que `right_to_deduction_met` es la disyunción de las dos: dos `exception` hermanas del
   mismo `label` harían saltar `Conflict` cuando el contribuyente y su familiar conviviente tienen
   ambos discapacidad reconocida, y encadenarlas describiría una prelación que el texto no fija
   (`AGENTS.md` §1.2 y §5; `docs/CATALA_1X_SPEC.md` §6).
6. **«Mayor de 65 años» es `completed_age >= 65` (art. 14 ter.1 y 2).** La regla transversal de
   `docs/ADR/002-umbrales-de-edad.md`, integrada en ADR 003 §1.3, la fija así para todo Quod a partir
   del Manual de Renta 2025: quien ha cumplido 65 años ya es mayor de 65. El 18 % exige además que la
   persona con discapacidad sea la que cualifica la deducción —el contribuyente por la vía del
   apartado 1, el familiar conviviente por la del apartado 2—, de modo que la edad se mide sobre la
   misma persona cuya discapacidad abre el derecho.
7. **«No tengan rentas anuales, excluidas las exentas, superiores a 35.735 euros» es `<=` (art. 14
   ter.2).** «No ... superiores» es una cota cerrada (ADR 003 §1.1): 35.735,00 euros exactos dan
   derecho y 35.735,01 lo retiran. La renta entra ya depurada de las exentas por el llamador (ADR 003
   §4.2).
8. **El prorrateo del art. 14 ter.6 solo afecta a la base máxima, no al porcentaje.** «la base máxima
   de la deducción se prorrateará entre ellos por partes iguales»: el 14 % o el 18 % se aplica al
   importe satisfecho ya acotado por la parte que toque de los 15.000 euros. El divisor se blinda con
   `Integer.max of (…, 1)` y la fracción se acota en `[0, 1]` (ADR 003 §3.e.2); un cero en
   `taxpayers_sharing_deduction_base` es un dato fuera de dominio que no puede reventar la división.
   La segunda frase del apartado —«cuando los contribuyentes tengan distinto grado de parentesco ...
   corresponderá a los de grado más cercano»— es del llamador: solo declara base quien tiene derecho
   tras aplicar esa preferencia (ADR 003 §4.2).
9. **El límite del art. 14 quater recae sobre la suma y el exceso se reparte a prorrata.** El precepto
   no fija orden de prelación ni permite anular una deducción; el reparto —factor en `decimal`, un solo
   redondeo por sumando y el céntimo residual a la deducción de mayor importe aplicado, con empate
   resuelto a favor del artículo de número menor— lo fija `docs/ADR/006-dudas-planner-oleada-2b-norte-islas.md`
   §4. La lista de entrada llega en el orden de los arts. 6, 14, 14 bis y 14 ter, de modo que la
   posición resuelve el empate. La suma de las partes aplicadas es exactamente el límite, también
   cuando el redondeo de los sumandos se pasa del tope y el residual es negativo.
10. **La incompatibilidad del art. 14 bis.6 no se puede comprobar aquí.** «La presente deducción es
    incompatible con la deducción por cantidades destinadas a restauración, rehabilitación o reparación
    y con la deducción por inversión en vivienda habitual ... no pudiendo aplicarse sobre las mismas
    cantidades ambas deducciones»: los dos *scope* de este módulo no reciben qué cantidades se
    solapan con los arts. 6 y 14, así que la exclusión es del llamador (ADR 003 §4.2) y queda como duda
    abierta en el cierre del ticket. El límite conjunto del art. 14 quater sí se aplica aquí sobre los
    cuatro importes.
11. **Suelo en `$0` en cada deducción y en cada sumando (ADR 003 §4.1).** Toda deducción en cuota es
    una minoración: una cantidad negativa —entrada fuera de dominio, clase `negative_money` del
    ticket— se acota en `$0` antes del porcentaje, y en el art. 14 quater cada sumando se acota en `$0`
    por separado para que uno negativo no reste de los demás.
12. **Un solo redondeo por resultado legal (ADR 003 §3.d).** El porcentaje, el prorrateo y el techo se
    componen en `decimal` y se convierten a `money` una sola vez, en el último paso; no hay dos
    productos ni divisiones encadenados sobre `money`.

## La `catala-metadata` congelada por el Planner

Es la de `docs/wave2_backlog/canarias.json`, ticket `W2-CA-07`, huella
`e0199254148d8cf05123b0b08ed588b8a7e4728280d9cf2e4449e1223589c8c2`, reproducida aquí completa y sin
cambios. No se modifica sin pasar por el Planner (`AGENTS.md` §5.1 y §5.8).

```catala-metadata
declaration scope CanariasEnergyRehabilitationDeduction:
  # Art. 14 bis.1: el 12 % de las cantidades destinadas a obras de rehabilitación energética
  # de la vivienda habitual, con el límite del 10 % de la cuota íntegra autonómica.
  input rehabilitation_expenses content money
  # Art. 14 bis.3: la base máxima anual es de 7.000 euros por contribuyente.
  input regional_gross_tax content money
  internal limited_base content money
  internal deduction_before_limit content decimal
  internal quota_limit content money
  output energy_rehabilitation_deduction content money

declaration scope CanariasDisabilityHomeAdaptationDeduction:
  # Art. 14 ter.1 y 2: el 14 % de las cantidades satisfechas en la adecuación de la vivienda
  # habitual y el 18 % si la persona con discapacidad es además mayor de 65 años. La base
  # máxima es de 15.000 euros por contribuyente.
  input adaptation_expenses content money
  input taxpayer_disability_level content Fiscal_types.DisabilityLevel
  input taxpayer_completed_age content integer
  # Art. 14 ter.2: la discapacidad puede ser la del cónyuge, ascendiente o descendiente que
  # conviva con el contribuyente y no tenga rentas anuales superiores a 35.735 euros.
  input cohabiting_disabled_person_level content Fiscal_types.DisabilityLevel
  input cohabiting_disabled_person_completed_age content integer
  input cohabiting_disabled_person_non_exempt_income content money
  # Art. 14 ter.6: la base máxima se prorratea por partes iguales entre los contribuyentes
  # con derecho respecto de los mismos ascendientes o descendientes.
  input taxpayers_sharing_deduction_base content integer
  internal applicable_rate content decimal
  internal prorated_maximum_base content money
  internal limited_base content money
  output disability_home_adaptation_deduction content money

declaration scope CanariasHousingDeductionsCap:
  # Art. 14 quater: «El importe de las deducciones previstas en los artículos 6, 14, 14-bis y
  # 14-ter ... no podrá superar el 15 por 100 de la cuota íntegra autonómica». Los cuatro
  # importes llegan en ese orden desde los tickets W2-CA-06 y W2-CA-07.
  input housing_deductions content list of money
  input regional_gross_tax content money
  internal housing_deductions_sum content decimal
  internal housing_deductions_limit content money
  # ADR 006 §4: si la suma supera el límite, el recorte se reparte a prorrata —factor =
  # límite ÷ suma, en `decimal`— con un solo redondeo por sumando y el céntimo residual en la
  # deducción de mayor importe aplicado (en empate, la del artículo de número menor).
  internal apportionment_factor content decimal
  output applied_housing_deductions content list of money
  output applied_housing_deductions_total content money
```

## Artículo 14 bis. Deducción por obras de rehabilitación energética de la vivienda habitual.

1\. Los contribuyentes podrán practicar la deducción del 12 % y con el límite del 10 % de la cuota íntegra autonómica de las cantidades destinadas a las obras de rehabilitación energética en la vivienda habitual del contribuyente en los términos expresados en el artículo anterior.

La vivienda habitual deberá ser propiedad del contribuyente.

No darán derecho a practicar esta deducción las obras realizadas en plazas de garaje, jardines, parques, piscinas e instalaciones deportivas y otros elementos análogos.

A los efectos de la presente deducción, se entenderá por obras de rehabilitación energética las destinadas a la mejora del comportamiento energético de las edificaciones reduciendo su demanda energética, al aumento del rendimiento de los sistemas e instalaciones térmicas o a la incorporación de equipos que utilicen fuentes de energía renovables. También tendrán tal consideración las de mejora de las instalaciones de suministro e instalación de mecanismos que favorezcan el ahorro de agua, así como la implantación de redes de saneamiento separativas en el edificio y otros sistemas que favorezcan la reutilización de las aguas grises y pluviales en el mismo edificio o en la parcela o que reduzcan el volumen de vertido al sistema público de alcantarillado. En el supuesto de edificaciones en régimen de propiedad horizontal en que la obra de rehabilitación energética sea contratada por la comunidad de propietarios, el importe del gasto se imputará a los diferentes propietarios con derecho a deducción en función de su cuota de participación.

2\. La obra de rehabilitación energética deberá acreditarse mediante los certificados de calificación energética, en los términos establecidos en el Real Decreto 390/2021, de 1 de junio, por el que se aprueba el procedimiento básico para la certificación de la eficiencia energética de los edificios, debidamente inscritos en el Registro de certificados de eficiencia energética de edificios de la consejería competente en materia de transición ecológica y energía, en el que conste el certificado obtenido antes de la realización de las obras de rehabilitación energética y el expedido tras su finalización.

3\. La base de la deducción estará constituida por las cantidades satisfechas, mediante tarjeta de crédito o débito, transferencia bancaria, cheque nominativo o ingreso en cuenta en entidades de crédito, a las personas o entidades que realicen las obras. En ningún caso darán derecho a practicar esta deducción las cantidades satisfechas mediante entregas de dinero de curso legal.

La base máxima anual de esta deducción será de 7000 euros por contribuyente.

El gasto de las obras de rehabilitación energética se deberá justificar a través de factura, que debe cumplir todas las condiciones establecidas en el Reglamento por el que se regulan las obligaciones de facturación aprobado por el Real Decreto 1619/2012, de 30 de noviembre. En el supuesto de edificaciones en régimen de propiedad horizontal en el que la obra de rehabilitación energética sea contratada por la comunidad de propietarios, esta certificará el importe del gasto imputable a cada vivienda y que ha sido efectivamente satisfecho por el propietario en el periodo impositivo.

La factura recibida por el contribuyente o, en su caso, la certificación emitida por la comunidad de propietarios deberá conservarse durante el plazo de prescripción, admitiéndose copia de la misma en el supuesto de que dos o más contribuyentes tengan derecho a la deducción y no opten, o no puedan optar, por la tributación conjunta.

4\. No generarán derecho a la presente deducción las cantidades destinadas a mobiliario o a electrodomésticos.

5\. Cuando dos o más contribuyentes tengan derecho a la deducción y no opten, o no puedan optar, por la tributación conjunta, su importe se prorrateará entre ellos por partes iguales.

6\. La presente deducción es incompatible con la deducción por cantidades destinadas a restauración, rehabilitación o reparación y con la deducción por inversión en vivienda habitual reguladas en los artículos 6 y 14, respectivamente, del presente texto refundido, no pudiendo aplicarse sobre las mismas cantidades ambas deducciones.

- <small>Se modifica, con efectos desde el 1 de enero de 2024, por la disposición final 10.12 de la Ley 5/2024, de 26 de diciembre. [Ref. BOE-A-2025-4913](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-4913)</small>

- <small>Se modifica, con efectos desde el 1 de enero de 2017, por la disposición final 8.10 de la Ley 7/2017, de 27 de diciembre. [Ref. BOE-A-2018-1684](https://www.boe.es/buscar/doc.php?id=BOE-A-2018-1684)</small>

- <small>Se añade, con efectos desde el 15 de septiembre de 2011 y vigencia hasta el 31 de diciembre de 2012, por el art. 3.2 de la Ley 11/2011, de 28 de diciembre. [Ref. BOE-A-2012-1256#a3](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-1256).</small>

```catala
scope CanariasEnergyRehabilitationDeduction:
  # Art. 14 bis.3: «La base máxima anual de esta deducción será de 7000 euros por contribuyente».
  # Es una cota de la base y no del importe (nota 1), así que las cantidades se acotan primero en `$0`
  # —una cantidad negativa es una entrada fuera de dominio, clase `negative_money` del ticket— y
  # después en los 7.000,00 euros por contribuyente (ADR 003 §4.1 y §3.d.1).
  definition limited_base equals
    Money.min of $7,000.00, (Money.max of $0, rehabilitation_expenses)

  # Art. 14 bis.1: «la deducción del 12 %». El tipo se arrastra en `decimal` para que el único
  # redondeo sea la conversión final a `money` (ADR 003 §3.d).
  definition deduction_before_limit equals
    12% * (decimal of limited_base)

  # Art. 14 bis.1: «con el límite del 10 % de la cuota íntegra autonómica». El porcentaje se aplica
  # sobre la cuota íntegra en `decimal` y el techo se acota en `$0` (ADR 003 §3.a y §4.1).
  definition quota_limit equals
    Money.max of $0, ($1.00 * (10% * (decimal of regional_gross_tax)))

  # Art. 14 bis.1 y 3: el 12 % de la base acotada, con el techo del 10 % de la cuota íntegra
  # autonómica. El producto se compone en `decimal` y se convierte a `money` una sola vez antes de
  # aplicar el techo, de modo que no hay dos productos encadenados sobre `money` (ADR 003 §3.d).
  definition energy_rehabilitation_deduction equals
    Money.min of quota_limit, ($1.00 * deduction_before_limit)
```

## Artículo 14 ter. Deducción por obras de adecuación de la vivienda habitual por razón de discapacidad.

1\. Los contribuyentes que acrediten un grado de discapacidad igual o superior al 65% podrán deducir el 14% de las cantidades satisfechas durante el periodo impositivo en la adecuación de la vivienda que constituya o vaya a constituir su residencia habitual.

El porcentaje de deducción será del 18% si el contribuyente fuera mayor de 65 años.

2\. La presente deducción del 14% resultará igualmente aplicable cuando la discapacidad igual o superior al 65% sea padecida por el cónyuge, ascendientes o descendientes que convivan con el contribuyente y siempre que aquellos individualmente considerados no tengan rentas anuales, excluidas las exentas, superiores a 35.735 euros.

El porcentaje de deducción será del 18% si el cónyuge, ascendientes o descendientes fuera mayor de 65 años.

3\. Las obras e instalaciones en que consista la adecuación deberán resultar estrictamente necesarias para la accesibilidad y comunicación sensorial, de manera que faciliten el desenvolvimiento digno y adecuado de las personas con discapacidad, extremo que habrá de ser acreditado ante la administración tributaria mediante resolución o certificado expedido por la consejería competente en materia de valoración de discapacidad.

4\. La base de la deducción la constituyen las cantidades satisfechas durante el periodo impositivo en las obras e instalaciones en que consista la adecuación de la vivienda habitual.

5\. La base máxima de esta deducción será de 15.000 euros.

6\. Cuando dos o más contribuyentes tengan derecho a la aplicación de esta deducción respecto de los mismos ascendientes o descendientes para un mismo periodo impositivo, la base máxima de la deducción se prorrateará entre ellos por partes iguales. No obstante, cuando los contribuyentes tengan distinto grado de parentesco con el ascendiente o descendiente, la aplicación de la reducción corresponderá a los de grado más cercano.

- <small>Se modifica, con efectos de 1 de enero de 2025, por la disposición final 11.11 de la Ley 9/2025, de 23 de diciembre. [Ref. BOE-A-2026-7560](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-7560)</small>

- <small>Se modifica, con efectos desde el 1 de enero de 2024, por la disposición final 10.13 de la Ley 5/2024, de 26 de diciembre. [Ref. BOE-A-2025-4913](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-4913)</small>

- <small>Se modifica, con efectos desde el 1 de enero de 2017, por la disposición final 8.11 de la Ley 7/2017, de 27 de diciembre. [Ref. BOE-A-2018-1684](https://www.boe.es/buscar/doc.php?id=BOE-A-2018-1684)</small>

- <small>Se modifica, con efectos desde el 1 de enero de 2013, por el art. 4.3 de la Ley 9/2014, de 6 de noviembre. [Ref. BOE-A-2014-11996](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-11996).</small>

- <small>Se añade por el art. 3.3 de la Ley 11/2011, de 28 de diciembre. [Ref. BOE-A-2012-1256#a3](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-1256).</small>

```catala
scope CanariasDisabilityHomeAdaptationDeduction:
  # Art. 14 ter.1 y 2: «El porcentaje de deducción será del 18% si el contribuyente fuera mayor de 65
  # años» y lo mismo «si el cónyuge, ascendientes o descendientes fuera mayor de 65 años»; «podrán
  # deducir el 14%» es el tipo general. «Mayor de 65 años» es `completed_age >= 65` (ADR 002 y ADR 003
  # §1.3) sobre la misma persona cuya discapacidad cualifica la deducción (nota 6).
  #
  # La discapacidad es «igual o superior al 65%», que es el nivel `AtLeast65` de
  # `Fiscal_types.DisabilityLevel`, y la renta del familiar que convive «no ... superiores a 35.735
  # euros» es `<=` (ADR 003 §1.1): 35.735,00 euros exactos dan derecho y 35.735,01 lo retiran. El 18 %
  # solo puede alcanzarse por una vía con derecho, porque la condición de cada rama lleva el nivel de
  # discapacidad —y, en la del apartado 2, también el límite de renta— junto a la edad.
  definition applicable_rate equals
    if (taxpayer_disability_level = AtLeast65 and taxpayer_completed_age >= 65)
       or (cohabiting_disabled_person_level = AtLeast65
           and cohabiting_disabled_person_non_exempt_income <= $35,735.00
           and cohabiting_disabled_person_completed_age >= 65)
    then 18%
    else 14%

  # Art. 14 ter.5 y 6: la base máxima de 15.000 euros se prorratea por partes iguales entre los
  # contribuyentes con derecho respecto de los mismos ascendientes o descendientes, sin tocar el
  # porcentaje (nota 8). El divisor se blinda con `Integer.max of (…, 1)` y la fracción se acota en
  # `[0, 1]` (ADR 003 §3.e.2); el producto se compone en `decimal` y se convierte a `money` una sola
  # vez (ADR 003 §3.d).
  definition prorated_maximum_base equals
    $1.00
      * ((decimal of $15,000.00)
         * Decimal.min of 1.0,
             (Decimal.max of 0.0,
                (1.0
                   / (decimal of (Integer.max of (taxpayers_sharing_deduction_base, 1))))))

  # Art. 14 ter.4 y 5: la base son las cantidades satisfechas en el periodo, acotadas en `$0` y en la
  # base máxima prorrateada (ADR 003 §4.1).
  definition limited_base equals
    Money.min of prorated_maximum_base, (Money.max of $0, adaptation_expenses)

  # Art. 14 ter.1 y 2: sin discapacidad igual o superior al 65 % que cualifique —la del contribuyente
  # o la del familiar que convive dentro del límite de renta— no hay derecho a la deducción. Es la
  # regla base y el derecho entra por la excepción positiva de abajo, sin ningún `not` (AGENTS.md
  # §1.2).
  label no_right_to_disability_home_adaptation_deduction_art_14_ter
  definition disability_home_adaptation_deduction equals $0

  # Art. 14 ter.1, 2, 4 y 5: el 14 % —o el 18 % si la persona con discapacidad es mayor de 65 años— de
  # las cantidades satisfechas, acotadas en la base máxima prorrateada. El derecho lo abre la
  # discapacidad del contribuyente (apartado 1) o la del cónyuge, ascendiente o descendiente que
  # convive dentro del límite de renta (apartado 2): las dos vías son alternativas y dan acceso a la
  # misma deducción, por eso son una sola condición disyuntiva y no dos `exception` hermanas, que
  # saltarían en `Conflict` con ambas discapacidades reconocidas (nota 5 y AGENTS.md §1.2). El producto
  # completo se compone en `decimal` y se convierte a `money` una sola vez (ADR 003 §3.d).
  label disability_home_adaptation_deduction_art_14_ter
  exception no_right_to_disability_home_adaptation_deduction_art_14_ter
  definition disability_home_adaptation_deduction
  under condition
    taxpayer_disability_level = AtLeast65
    or (cohabiting_disabled_person_level = AtLeast65
        and cohabiting_disabled_person_non_exempt_income <= $35,735.00)
  consequence equals $1.00 * (applicable_rate * (decimal of limited_base))
```

## Artículo 14 quater. Límite en las deducciones de los artículos 6, 14, 14-bis y 14-ter.

El importe de las deducciones previstas en los artículos 6, 14, 14-bis y 14-ter del presente texto refundido no podrá superar el 15 por 100 de la cuota íntegra autonómica.

- <small>Se añade, con efectos desde el 1 de enero de 2017, por la disposición final 8.12 de la Ley 7/2017, de 27 de diciembre. [Ref. BOE-A-2018-1684](https://www.boe.es/buscar/doc.php?id=BOE-A-2018-1684)</small>

```catala
scope CanariasHousingDeductionsCap:
  # Art. 14 quater: la suma de los cuatro importes del bloque, con cada sumando acotado en `$0` para
  # que uno negativo no reste de los demás (ADR 003 §4.1), compuesta en `decimal` para que el factor
  # del reparto no pierda céntimos (ADR 003 §3.d).
  definition housing_deductions_sum equals
    decimal of
      (Money.sum of
         (map each deduction among housing_deductions to
            Money.max of $0, deduction))

  # Art. 14 quater: «no podrá superar el 15 por 100 de la cuota íntegra autonómica». El porcentaje se
  # aplica sobre la cuota íntegra en `decimal` (ADR 003 §3.a) y el límite se acota en `$0` (ADR 003
  # §4.1).
  definition housing_deductions_limit equals
    Money.max of $0, ($1.00 * (15% * (decimal of regional_gross_tax)))

  # Art. 14 quater y ADR 006 §4: factor = límite ÷ suma, en `decimal`, acotado en `[0, 1]`. Con la
  # suma dentro del límite el factor es 1 y no hay recorte; con la suma a cero no hay división que
  # reventar (clase `zero_divisor` del ticket).
  definition apportionment_factor equals
    if housing_deductions_sum <= 0.0 then 1.0
    else
      Decimal.min of 1.0,
        (Decimal.max of 0.0,
           ((decimal of housing_deductions_limit) / housing_deductions_sum))

  # Art. 14 quater y ADR 006 §4: recorte a prorrata sobre la suma, con un solo redondeo por sumando y
  # el céntimo residual —positivo o negativo— en la deducción de mayor importe aplicado, de modo que
  # la suma de las partes sea exactamente el límite. El destinatario es la primera posición entre las
  # de importe máximo: la lista llega en el orden de los arts. 6, 14, 14 bis y 14 ter, así que el
  # empate se resuelve a favor del artículo de número menor (nota 9).
  definition applied_housing_deductions equals
    let positive_deductions equals
      map each deduction among housing_deductions to Money.max of $0, deduction in
    let ordinals equals List.sequence of 1, ((number of positive_deductions) + 1) in
    let rounded_deductions equals
      map each deduction among positive_deductions to
        $1.00 * (apportionment_factor * (decimal of deduction)) in
    let recipient_ordinal equals
      match (List.nth_element of
               (list of ordinal among ordinals such that
                  for all other among ordinals we have
                    (match (List.nth_element of rounded_deductions, other) with pattern
                     -- Absent: $0
                     -- Present content amount: amount)
                    <= (match (List.nth_element of rounded_deductions, ordinal) with pattern
                        -- Absent: $0
                        -- Present content amount: amount)),
             1) with pattern
      -- Absent: 0
      -- Present content winner: winner in
    let rounding_residual equals
      if housing_deductions_sum > (decimal of housing_deductions_limit)
      then housing_deductions_limit - (Money.sum of rounded_deductions)
      else $0 in
    map each ordinal among ordinals to
      let slot equals List.nth_element of rounded_deductions, ordinal in
      (match slot with pattern
       -- Absent: $0
       -- Present content amount: amount)
      + (if ordinal = recipient_ordinal then rounding_residual else $0)

  # Art. 14 quater: el importe que se aplica contra la cuota íntegra autonómica es la suma de las
  # deducciones ya repartidas, que es exactamente el límite cuando el reparto recorta.
  definition applied_housing_deductions_total equals
    Money.sum of applied_housing_deductions
```
