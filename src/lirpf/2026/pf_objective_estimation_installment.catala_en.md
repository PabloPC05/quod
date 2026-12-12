> Module Pf_objective_estimation_installment

# W4-PF-01 — Pago fraccionado trimestral en estimación objetiva (Modelo 131)

El módulo formaliza el pago fraccionado de las actividades económicas que determinan su rendimiento
neto por el método de estimación objetiva: el porcentaje del art. 110.1.b) según el personal
asalariado, la regla sustitutiva del párrafo tercero cuando no puede determinarse ningún dato-base,
la reducción del art. 110.2 para las actividades con derecho a la deducción de la cuota del art.
68.4 LIRPF, el porcentaje superior voluntario del art. 110.4 y las dos deducciones que minoran la
cantidad resultante —retenciones e ingresos a cuenta del trimestre (art. 110.3.b).1.º) y la
minoración por los rendimientos netos del ejercicio anterior (art. 110.3.c)—. El art. 111.1 se
transcribe como cierre: el importe a ingresar no puede ser negativo, porque sin cantidad a ingresar
el contribuyente presenta una declaración negativa.

Texto literal copiado sin modificar de
`sources/lirpf_35_2006/2026/pre2027/BOE-A-2007-6820.pre2027-42269705b9fe.md` (norma `RIRPF_439_2007`,
`BOE-A-2007-6820`, commit `42269705b9fe77b1a0287b361335ad251c6f0702`, SHA-256
`331c1a61a17efb2813807b8a288ce7a2583ca0ad7e900906ee1108742be84be4`, líneas 3288 a 3378). Se usa la
instantánea `pre2027` porque el art. 110 del fichero consolidado de 2026 lleva un apartado 5 con
efectos 1 de enero de 2027 y aquí se transcribe la redacción vigente durante el ejercicio 2026
(ADR 017 §2). El art. 110.5, la disposición transitoria 22.ª y el art. 109.2 quedan fuera de este
ticket; el art. 109.2 está modelado en `Withholdings.QuarterlyInstallmentsMod130` (W1-18). Las notas
de consolidación del BOE se transcriben sangradas y conservan su `>`, que fuera de las directivas
`> Module` y `> Using` sería una directiva de módulo en Catala 1.3.2.

Decisiones de modelado:

1. **La regla del dato-base ausente es una excepción etiquetada, no una condición negativa
   (AGENTS.md §1.2).** El párrafo tercero del art. 110.1.b) sustituye la base —volumen de ventas o
   ingresos del trimestre en lugar del rendimiento neto— y el porcentaje —el 2 por ciento, sea cual
   sea el personal asalariado—. Las dos sustituciones son una `exception` con su `label`, encadenada
   sobre la regla general; la condición se escribe en forma positiva
   (`objective_estimation_data_base_available = false`) para no silenciar ningún `Conflict`.
2. **El personal asalariado corta en 0, 1 y 2 o más (ADR 003 §1.2, regla 4).** El texto dice «en el
   supuesto de actividades que tengan sólo una persona asalariada el porcentaje anterior será el 3
   por ciento, y en el supuesto de que no disponga de personal asalariado dicho porcentaje será el 2
   por ciento»: no hay horquilla que interpretar. Un número negativo de personas asalariadas está
   fuera del contrato del llamador y se resuelve con el supuesto de ausencia de personal.
3. **Los porcentajes se arrastran en `decimal` y la base se convierte a `money` una sola vez (ADR 003
   §3.c.1 y §3.d).** El 4, el 3 y el 2 por ciento, la reducción al 40 por ciento del art. 110.2 y el
   porcentaje superior del art. 110.4 se componen como fracciones —`0.04`, `0.03`, `0.02`, `40%`— y el
   único producto sobre `money` es el del tipo aplicable por la base, de modo que el pago fraccionado
   se redondea al céntimo una sola vez. La reducción de Ceuta y Melilla no se encadena como segundo
   producto: `4% × 40%` da `0.016` en `decimal` y la base se multiplica una vez por esa fracción.
4. **El porcentaje superior del art. 110.4 se acota en `[0, 1]` (ADR 003 §3.e.2).** El precepto
   permite «porcentajes superiores a los indicados», nunca inferiores, así que se toma el máximo
   entre el porcentaje legal y el voluntario, y el voluntario se recorta al 100 por ciento: un tipo
   superior al 100 por ciento daría un pago mayor que la propia base.
5. **Ninguna deducción puede exceder de la cantidad resultante (art. 110.3, párrafos segundo de las
   letras b) y c)).** Las retenciones del trimestre se deducen hasta el importe del pago fraccionado
   y el exceso se publica en `retentions_excess_carried_forward`; la minoración del cuadro se deduce
   hasta `deduction_ceiling` —lo que queda tras las retenciones— y su exceso en
   `prior_year_minoracion_carried_forward`. El texto permite arrastrar los dos excesos a los pagos
   siguientes del mismo período impositivo; el módulo los cuantifica y no los aplica, porque el
   arrastre depende de los pagos posteriores, que no son entrada de este trimestre.
6. **El cuadro del art. 110.3.c) se relee aquí y no se toma de W1-18 (ADR 017 §4).** En
   `QuarterlyInstallmentsMod130` la minoración es una variable `internal`, y el contrato `produces`
   del esquema solo admite `output`, así que no hay forma de consumirla sin reabrir el ticket de la
   Oleada 1. No se crea ningún tipo compartido: la tabla es una cadena de comparaciones sobre `money`
   con cuatro literales del texto. Al tener `money` dos decimales, «Entre 9.000,01 y 10.000» es
   «superior a 9.000 y no superior a 10.000» y el corte se escribe con una sola comparación por fila.
7. **Suelo `$0` en cada deducción y en el importe a ingresar (ADR 003 §4.1 y art. 111.1).** Las
   retenciones, la minoración y el pago del trimestre se acotan a `$0` por separado: un rendimiento
   neto negativo —una pérdida del método objetivo, dato fuera del dominio de los arts. 32 a 39
   RIRPF— no puede convertirse en una cantidad a devolver por el pagador, y el art. 111.1 cierra la
   cuestión con la declaración negativa. `applicable_installment_percentage` conserva el tipo que se
   aplicó, para que el dato no se pierda.
8. **La base y los datos-base son entradas del llamador.** La Oleada 1 no modela el método de
   estimación objetiva de los arts. 31 LIRPF y 32 a 39 RIRPF —`Business_objective_and_reductions`
   solo fija los límites del art. 32.2 y las reducciones del art. 32.1—, así que el rendimiento neto,
   la disponibilidad de los datos-base y el volumen de ventas o ingresos del trimestre entran como
   datos. Lo mismo ocurre con las retenciones e ingresos a cuenta del art. 110.3.b).1.º, que suman
   los modelos informativos del pagador (arts. 95 y 104 RIRPF), y con los rendimientos netos del
   ejercicio anterior del art. 110.3.c), que son un agregado de la declaración anterior.
9. **Fuera del ticket, sin cómputo:** el art. 110.1.a) y su párrafo segundo (Modelo 130, W1-18), el
   art. 110.1.c) y el art. 110.3.b).2.º (actividades agrícolas, ganaderas, forestales y pesqueras),
   el art. 110.3.a) (actividades profesionales y arrendamientos en estimación directa) y el art.
   110.3.d) (deducción por inversión en vivienda habitual). Los Modelos 130 y 131 se aprueban por
   Orden ministerial, que no está en `sources/`: el módulo calcula la magnitud que fija el Reglamento,
   el importe a ingresar del trimestre, y no las casillas del modelo.

###### Artículo 110. Importe del fraccionamiento.

1\. Los contribuyentes a que se refiere el artículo anterior ingresarán, en cada plazo, las cantidades siguientes:

a) Por las actividades que estuvieran en el método de estimación directa, en cualquiera de sus modalidades, el 20 por ciento del rendimiento neto correspondiente al período de tiempo transcurrido desde el primer día del año hasta el último día del trimestre a que se refiere el pago fraccionado.

De la cantidad resultante por aplicación de lo dispuesto en esta letra se deducirán los pagos fraccionados que, en relación con estas actividades, habría correspondido ingresar en los trimestres anteriores del mismo año si no se hubiera aplicado lo dispuesto en la letra c) del apartado 3 de este artículo.

b) Por las actividades que estuvieran en el método de estimación objetiva, el 4 por ciento de los rendimientos netos resultantes de la aplicación de dicho método en función de los datos-base del primer día del año a que se refiere el pago fraccionado o, en caso de inicio de actividades, del día en que éstas hubiesen comenzado.

No obstante, en el supuesto de actividades que tengan sólo una persona asalariada el porcentaje anterior será el 3 por ciento, y en el supuesto de que no disponga de personal asalariado dicho porcentaje será el 2 por ciento.

Cuando alguno de los datos-base no pudiera determinarse el primer día del año, se tomará, a efectos del pago fraccionado, el correspondiente al año inmediato anterior. En el supuesto de que no pudiera determinarse ningún dato-base, el pago fraccionado consistirá en el 2 por ciento del volumen de ventas o ingresos del trimestre.

c) Tratándose de actividades agrícolas, ganaderas, forestales o pesqueras, cualquiera que fuese el método de determinación del rendimiento neto, el 2 por ciento del volumen de ingresos del trimestre, excluidas las subvenciones de capital y las indemnizaciones.

2\. Los porcentajes señalados en el apartado anterior se reducirán en un 60 por ciento para las actividades económicas que tengan derecho a la deducción en la cuota prevista en el artículo 68.4 de la Ley del Impuesto.

3\. De la cantidad resultante por aplicación de lo dispuesto en los apartados anteriores, se podrán deducir, en su caso:

a) Las retenciones practicadas y los ingresos a cuenta efectuados correspondientes al período de tiempo transcurrido desde el primer día del año hasta el último día del trimestre al que se refiere el pago fraccionado, cuando se trate de:

1.º Actividades profesionales que determinen su rendimiento neto por el método de estimación directa, en cualquiera de sus modalidades.

2.º Arrendamiento de inmuebles urbanos que constituya actividad económica.

3.º Cesión del derecho a la explotación de la imagen o del consentimiento o autorización para su utilización que constituya actividad económica, y demás rentas previstas en el artículo 75.2 b) del presente Reglamento.

b) Las retenciones practicadas y los ingresos a cuenta efectuados conforme a lo dispuesto en los artículos 95 y 104 de este Reglamento correspondientes al trimestre, cuando se trate de:

1.º Actividades económicas que determinen su rendimiento neto por el método de estimación objetiva. No obstante, cuando el importe de las retenciones e ingresos a cuenta soportados en el trimestre sea superior a la cantidad resultante por aplicación de lo dispuesto en las letras b) y c) del apartado 1 anterior, así como, en su caso, de lo dispuesto en el apartado 2 anterior, podrá deducirse dicha diferencia en cualquiera de los siguientes pagos fraccionados correspondientes al mismo período impositivo cuyo importe positivo lo permita y hasta el límite máximo de dicho importe.

2.º Actividades agrícolas, ganaderas o forestales no incluidas en el número 1.º anterior.

c) Cuando la cuantía de los rendimientos netos de actividades económicas del ejercicio anterior sea igual o inferior a 12.000 euros, el importe que resulte del siguiente cuadro:

|  |  |
| --- | --- |
| Cuantía de los rendimientos netos del ejercicio anterior – Euros | Importe de la minoración – Euros |
| Igual o inferior a 9.000 | 100 |
| Entre 9.000,01 y 10.000 | 75 |
| Entre 10.000,01 y 11.000 | 50 |
| Entre 11.000,01 y 12.000 | 25 |

Cuando el importe de la minoración prevista en esta letra sea superior a la cantidad resultante por aplicación de lo dispuesto en los apartados anteriores y en las letras a) y b) de este apartado, la diferencia podrá deducirse en cualquiera de los siguientes pagos fraccionados correspondientes al mismo período impositivo cuyo importe positivo lo permita y hasta el límite máximo de dicho importe.

d) Cuando los contribuyentes destinen cantidades para la adquisición o rehabilitación de su vivienda habitual utilizando financiación ajena, por las que vayan a tener derecho a la deducción por inversión en vivienda habitual regulada en la disposición transitoria decimoctava de la Ley del Impuesto, las cuantías que se citan a continuación:

1.º Tratándose de contribuyentes que ejerzan actividades que estuvieran en el método de estimación directa, en cualquiera de sus modalidades, cuyos rendimientos íntegros previsibles del período impositivo sean inferiores a 33.007,2 euros, se podrá deducir el 2 por ciento del rendimiento neto correspondiente al período de tiempo transcurrido desde el primer día del año hasta el último día del trimestre a que se refiere el pago fraccionado.

A estos efectos se considerarán como rendimientos íntegros previsibles del período impositivo los que resulten de elevar al año los rendimientos íntegros correspondientes al primer trimestre.

En ningún caso podrá practicarse una deducción por importe superior a 660,14 euros en cada trimestre.

2.º Tratándose de contribuyentes que ejerzan actividades que estuvieran en el método de estimación objetiva cuyos rendimientos netos resultantes de la aplicación de dicho método en función de los datos-base del primer día del año a que se refiere el pago fraccionado o, en caso de inicio de actividades, del día en que éstas hubiesen comenzado, sean inferiores a 33.007,2 euros, se podrá deducir el 0,5 por ciento de los citados rendimientos netos. No obstante, cuando no pudiera determinarse ningún dato base se aplicará la deducción prevista en el número 3.º de esta letra sobre el volumen de ventas o ingresos del trimestre.

3.º Tratándose de contribuyentes que ejerzan actividades agrícolas, ganaderas, forestales o pesqueras, cualquiera que fuese el método de determinación del rendimiento neto, cuyo volumen previsible de ingresos del período impositivo, excluidas las subvenciones de capital y las indemnizaciones sea inferior a 33.007,2 euros, se podrá deducir el 2 por ciento del volumen de ingresos del trimestre, excluidas las subvenciones de capital y las indemnizaciones.

A estos efectos se considerará como volumen previsible de ingresos del período impositivo el resultado de elevar al año el volumen de ingresos del primer trimestre, excluidas las subvenciones de capital y las indemnizaciones.

En ningún caso podrá practicarse una deducción por un importe acumulado en el período impositivo superior a 660,14 euros.

Las deducciones previstas en esta letra d) no resultarán de aplicación cuando los contribuyentes ejerzan dos o más actividades comprendidas en ordinales distintos, ni cuando perciban rendimientos del trabajo y hubiesen efectuado a su pagador la comunicación a que se refiere el párrafo segundo del artículo 88.1 de este Reglamento, ni cuando las cantidades se destinen a la construcción o ampliación de la vivienda.

4\. Los contribuyentes podrán aplicar en cada uno de los pagos fraccionados porcentajes superiores a los indicados.

    > <small>Se modifica el apartado 2 por el art. único.13 del Real Decreto 1461/2018, de 21 de diciembre. [Ref. BOE-A-2018-17601](https://www.boe.es/buscar/doc.php?id=BOE-A-2018-17601)</small>

    > <small>Se modifica la letra c) del apartado 3 y se suprime el apartado 5 por el art. único.19 y 20 del Real Decreto 1003/2014, de 5 de diciembre. [Ref. BOE-A-2014-12730](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12730).</small>

    > <small>Se modifica la letra d) del apartado 3, con efectos desde 1 de enero de 2013, por el art. 2.1.12 del Real Decreto 960/2013, de 5 de diciembre. [Ref. BOE-A-2013-12771](https://www.boe.es/buscar/doc.php?id=BOE-A-2013-12771).</small>

    > <small>Se modifica el apartado 3 por el art. 1.10 del Real Decreto 1788/2010, de 30 de diciembre. [Ref. BOE-A-2010-20141](https://www.boe.es/buscar/doc.php?id=BOE-A-2010-20141).</small>

    > <small>Se modifica por el art. 1.12 del Real Decreto 2004/2009, de 23 de diciembre. [Ref. BOE-A-2009-21046](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-21046)</small>

    > <small>Se modifica por el art. 8.7 del Real Decreto 1975/2008, de 28 de noviembre. Ref. 2008/19437</small>

    > <small>Esta modificación tiene efectos desde el 1 de enero de 2009, según establece la disposición final única.2.b).</small>

    > <small>Se modifica por el art. único.12 del Real Decreto 861/2008, de 23 de mayo. Ref. 2008/08997</small>

###### Artículo 111. Declaración e ingreso.

1\. Los empresarios y profesionales estarán obligados a declarar e ingresar trimestralmente en el Tesoro Público las cantidades determinadas conforme a lo dispuesto en el artículo anterior en los plazos siguientes:

a) Los tres primeros trimestres, entre el día 1 y el 20 de los meses de abril, julio y octubre.

b) Cuarto trimestre, entre el día 1 y el 30 del mes de enero.

Cuando de la aplicación de lo dispuesto en el artículo anterior no resultasen cantidades a ingresar, los contribuyentes presentarán una declaración negativa.

## Implementación

```catala-metadata
declaration scope PfObjectiveEstimationInstallment:
  # Art. 110.1.b) RIRPF: 4 por ciento de los rendimientos netos de la estimación objetiva, 3 por
  # ciento cuando la actividad tenga una única persona asalariada y 2 por ciento cuando no disponga
  # de personal asalariado. Si no puede determinarse ningún dato-base, el pago fraccionado consiste
  # en el 2 por ciento del volumen de ventas o ingresos del trimestre (párrafo tercero).
  input objective_estimation_net_income content money
  input objective_estimation_data_base_available content boolean
  input salaried_workers_count content integer
  input quarter_sales_or_income_volume content money
  # Art. 110.2: los porcentajes del apartado 1 se reducen en un 60 por ciento para las actividades
  # que tengan derecho a la deducción de la cuota del art. 68.4 LIRPF.
  input income_obtained_in_ceuta_or_melilla_with_deduction content boolean
  # Art. 110.4: porcentajes superiores a los indicados.
  input voluntary_higher_percentage content optional of decimal
  # Art. 110.3.b).1.º: retenciones e ingresos a cuenta soportados en el trimestre.
  input retentions_and_payments_on_account_for_quarter content money
  # Art. 110.3.c): cuantía de los rendimientos netos de actividades económicas del ejercicio anterior.
  input prior_year_net_income content money
  internal installment_base content money
  internal staff_based_percentage content decimal
  internal statutory_percentage content decimal
  internal percentage_after_ceuta_or_melilla_reduction content decimal
  internal applicable_percentage content decimal
  internal installment_before_deductions content money
  internal retentions_deduction content money
  internal prior_year_income_minoracion content money
  internal deduction_ceiling content money
  internal prior_year_minoracion_deduction content money
  output applicable_installment_percentage content decimal
  output installment_payment content money
  output retentions_excess_carried_forward content money
  output prior_year_minoracion_carried_forward content money
```

```catala
scope PfObjectiveEstimationInstallment:
  # Contrato de las entradas. El llamador entrega:
  # -- objective_estimation_net_income: el rendimiento neto del método de estimación objetiva en
  #    función de los datos-base del primer día del año (art. 110.1.b), párrafo primero), o del día
  #    de inicio de la actividad. Los arts. 32 a 39 RIRPF no están modelados.
  # -- objective_estimation_data_base_available: si puede determinarse algún dato-base el primer día
  #    del año (art. 110.1.b), párrafo tercero); si no, la base es el volumen del trimestre.
  # -- salaried_workers_count: número de personas asalariadas de la actividad (art. 110.1.b),
  #    párrafo segundo: ninguna, una o más de una.
  # -- quarter_sales_or_income_volume: volumen de ventas o ingresos del trimestre (art. 110.1.b),
  #    párrafo tercero).
  # -- income_obtained_in_ceuta_or_melilla_with_deduction: si la actividad tiene derecho a la
  #    deducción en la cuota del art. 68.4 LIRPF (art. 110.2).
  # -- voluntary_higher_percentage: porcentaje superior que el contribuyente decide aplicar en este
  #    pago fraccionado (art. 110.4); `Absent` si no ejerce la opción.
  # -- retentions_and_payments_on_account_for_quarter: retenciones e ingresos a cuenta soportados en
  #    el trimestre conforme a los arts. 95 y 104 RIRPF (art. 110.3.b).1.º).
  # -- prior_year_net_income: cuantía de los rendimientos netos de actividades económicas del
  #    ejercicio anterior (art. 110.3.c).

  # Art. 110.1.b), párrafo primero: la base son los rendimientos netos del método de estimación
  # objetiva en función de los datos-base del primer día del año.
  label installment_base_general_rule_art_110_1_b
  definition installment_base equals objective_estimation_net_income

  # Art. 110.1.b), párrafo tercero: «En el supuesto de que no pudiera determinarse ningún dato-base,
  # el pago fraccionado consistirá en el 2 por ciento del volumen de ventas o ingresos del
  # trimestre». La regla sustituye la base de la regla general.
  label volume_base_rule_art_110_1_b_third_paragraph
  exception installment_base_general_rule_art_110_1_b
  definition installment_base
  under condition objective_estimation_data_base_available = false
  consequence equals quarter_sales_or_income_volume

  # Art. 110.1.b), párrafo segundo: el 4 por ciento general, el 3 por ciento con una única persona
  # asalariada y el 2 por ciento sin personal asalariado. Un número negativo de personas asalariadas
  # está fuera del contrato y se resuelve con el supuesto de ausencia de personal.
  label staff_based_percentage_art_110_1_b
  definition staff_based_percentage equals
    if salaried_workers_count <= 0 then 2%
    else if salaried_workers_count = 1 then 3%
    else 4%

  # Art. 110.1.b), párrafo primero, con el párrafo segundo.
  label statutory_percentage_general_rule_art_110_1_b
  definition statutory_percentage equals staff_based_percentage

  # Art. 110.1.b), párrafo tercero: sin dato-base el porcentaje es el 2 por ciento, con independencia
  # del personal asalariado.
  label no_data_base_percentage_rule_art_110_1_b_third_paragraph
  exception statutory_percentage_general_rule_art_110_1_b
  definition statutory_percentage
  under condition objective_estimation_data_base_available = false
  consequence equals 2%

  # Art. 110.2: «Los porcentajes señalados en el apartado anterior se reducirán en un 60 por ciento
  # para las actividades económicas que tengan derecho a la deducción en la cuota prevista en el
  # artículo 68.4 de la Ley del Impuesto». Se compone en `decimal` para que la base se multiplique
  # una sola vez (ADR 003 §3.d).
  label ceuta_or_melilla_reduction_art_110_2
  definition percentage_after_ceuta_or_melilla_reduction equals
    if income_obtained_in_ceuta_or_melilla_with_deduction then statutory_percentage * 40%
    else statutory_percentage

  # Art. 110.4: «Los contribuyentes podrán aplicar en cada uno de los pagos fraccionados porcentajes
  # superiores a los indicados». El porcentaje voluntario nunca rebaja el legal y se acota en el 100
  # por ciento (ADR 003 §3.e.2).
  label voluntary_higher_percentage_art_110_4
  definition applicable_percentage equals
    match voluntary_higher_percentage with pattern
    -- Absent: percentage_after_ceuta_or_melilla_reduction
    -- Present content percentage:
      Decimal.max of percentage_after_ceuta_or_melilla_reduction,
                     (Decimal.min of percentage, 1.0)

  # Art. 110.1.b): la cantidad que resulta de aplicar el porcentaje a la base, en un único producto
  # sobre `money`.
  label installment_before_deductions_rule_art_110_1_b
  definition installment_before_deductions equals
    installment_base * applicable_percentage

  # Art. 110.3.b).1.º: «Las retenciones practicadas y los ingresos a cuenta efectuados [...]
  # correspondientes al trimestre». La deducción no puede exceder de la cantidad resultante.
  label retentions_deduction_rule_art_110_3_b_1
  definition retentions_deduction equals
    Money.min of (Money.max of $0, (retentions_and_payments_on_account_for_quarter)),
                (Money.max of $0, (installment_before_deductions))

  # Art. 110.3.b).1.º, segundo inciso: el exceso «podrá deducirse en cualquiera de los siguientes
  # pagos fraccionados ... hasta el límite máximo de dicho importe». El módulo lo cuantifica.
  label retentions_excess_carried_forward_rule_art_110_3_b_1
  definition retentions_excess_carried_forward equals
    Money.max of $0,
                ((Money.max of $0, (retentions_and_payments_on_account_for_quarter))
                 - retentions_deduction)

  # Art. 110.3.c): el cuadro de la minoración según los rendimientos netos del ejercicio anterior.
  # «Igual o inferior a 9.000» es el primer corte; al tener `money` dos decimales, «Entre 9.000,01 y
  # 10.000» equivale a «superior a 9.000 y no superior a 10.000» (ADR 003 §1.2, §4).
  label prior_year_income_minoracion_rule_art_110_3_c
  definition prior_year_income_minoracion equals
    if prior_year_net_income <= $9,000 then $100
    else if prior_year_net_income <= $10,000 then $75
    else if prior_year_net_income <= $11,000 then $50
    else if prior_year_net_income <= $12,000 then $25
    else $0

  # Art. 110.3.c), párrafo segundo: la minoración se deduce de «la cantidad resultante por aplicación
  # de lo dispuesto en los apartados anteriores y en las letras a) y b) de este apartado», es decir,
  # de lo que queda del pago fraccionado una vez deducidas las retenciones.
  label deduction_ceiling_rule_art_110_3_c
  definition deduction_ceiling equals
    Money.max of $0, (installment_before_deductions - retentions_deduction)

  # Art. 110.3.c): la minoración deducible en el trimestre, sin exceder de su techo.
  label prior_year_minoracion_deduction_rule_art_110_3_c
  definition prior_year_minoracion_deduction equals
    Money.min of (prior_year_income_minoracion), deduction_ceiling

  # Art. 110.3.c), párrafo segundo: el exceso de minoración se arrastra al siguiente pago fraccionado.
  label prior_year_minoracion_carried_forward_rule_art_110_3_c
  definition prior_year_minoracion_carried_forward equals
    Money.max of $0, (prior_year_income_minoracion - prior_year_minoracion_deduction)

  # Art. 111.1: «Cuando de la aplicación de lo dispuesto en el artículo anterior no resultasen
  # cantidades a ingresar, los contribuyentes presentarán una declaración negativa»; el importe a
  # ingresar nunca es negativo (ADR 003 §4.1).
  label installment_payment_rule_art_110_and_111_1
  definition installment_payment equals
    Money.max of $0, (deduction_ceiling - prior_year_minoracion_deduction)

  # Art. 110.1.b) y 110.2 a 110.4: el tipo que el módulo aplicó, publicado para que el llamador
  # componga la autoliquidación y no lo reconstruya.
  definition applicable_installment_percentage equals applicable_percentage
```
