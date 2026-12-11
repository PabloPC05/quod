> Module Aragon_support_classes_and_autonomy_training_deductions
> Using Fiscal_types

# W2-AR-12 — Deducciones por clases de apoyo o refuerzo y por formación para la autonomía y la vida independiente

Texto literal copiado sin modificar de `sources/ccaa/2026/aragon/BOA-d-2005-90006.md`
(`BOA-d-2005-90006`, commit `b1bac943f0e5c237717b8bf1bf0cedca6b958352`, fijado en
`sources/MANIFEST.json`): arts. 110-21 y 110-22 del Decreto Legislativo 1/2005, de 26 de septiembre,
por el que se aprueba el texto refundido de las disposiciones dictadas por la Comunidad Autónoma de
Aragón en materia de tributos cedidos, en las líneas 540 a 581 y 582 a 623 del fichero. Se
transcriben los dos artículos completos y se omiten las notas `<small>` de consolidación, que no
forman parte del texto articulado y que el intérprete de Catala no admite dentro del cuerpo del
módulo (las omiten también los demás módulos de la Oleada 2).

Los dos *scope* del módulo son la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/aragon.json`, ticket `W2-AR-12`, huella
`b24ded83d5dba4283f58865418716447d3f5214ed4095351b06d65c577c81013`) y se reproducen aquí sin
cambios:

```catala-metadata
declaration structure AragonDescendantTrainingExpense:
  # Arts. 110-21.1 y 110-22.1: cantidades destinadas por este declarante al pago de las clases de
  # apoyo o refuerzo o de las actividades de formación para la autonomía del descendiente.
  data deductible_expense content money
  # Arts. 110-21.3 y 110-22.3: ayudas percibidas que cubren total o parcialmente esos gastos; la
  # deducción resultante se minora, por cada descendiente, en esa cantidad.
  data public_aid_for_same_expenses content money

declaration scope AragonSupportClassesDeduction:
  # Art. 110-21.4: solo llegan los descendientes que dan derecho al mínimo por descendientes del
  # art. 58 LIRPF, con el gasto y la ayuda atribuidos a este declarante.
  input descendants content list of AragonDescendantTrainingExpense
  # Art. 110-21.2: suma de las bases imponibles general y del ahorro, que fija el tramo del
  # límite por descendiente y el acceso a la deducción.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 110-21.5: concepto de familia numerosa de la Ley 40/2003, de 18 de noviembre.
  input large_family_title content boolean
  internal income_sum content money
  internal access_limit_met content boolean
  internal maximum_deduction_per_descendant content money
  internal coefficient content decimal
  output support_classes_deduction content money

declaration scope AragonAutonomyTrainingDeduction:
  # Art. 110-22.1: descendientes menores de edad con discapacidad igual o superior al 65 por
  # 100; la lista llega ya depurada por el llamador.
  input descendants content list of AragonDescendantTrainingExpense
  # Art. 110-22.2: mismos tramos y límites de renta que el art. 110-21.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 110-22.5: concepto de familia numerosa de la Ley 40/2003, de 18 de noviembre.
  input large_family_title content boolean
  internal income_sum content money
  internal access_limit_met content boolean
  internal maximum_deduction_per_descendant content money
  internal coefficient content decimal
  output autonomy_training_deduction content money
```

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **Los dos umbrales de acceso se miden sobre la suma de las bases imponibles y dependen de la
   modalidad y del título de familia numerosa (arts. 110-21.2.1 y 2.2, y los mismos del art.
   110-22.2).** «No supere» es `<=` en la tabla del ADR 003 §1.1: 25.000,00 euros exactos en
   conjunta y 12.500,00 en individual dan derecho sin familia numerosa, y 40.000,00 y 30.000,00
   con ella; un céntimo más los quita. La suma se hace con el signo que traigan las bases (arts.
   48.a y 50.3 LIRPF, ADR 003 §4.1): una base general negativa no se recorta para comparar.

2. **El límite por descendiente se agota por descendiente y no de forma global.** Cada elemento de
   `descendants` aporta su propio sumando —el 25 por 100 de su gasto, acotado por
   `maximum_deduction_per_descendant` y minorado en su ayuda— y la deducción es la suma de los
   sumandos. Es la misma lectura que el art. 110-11 y el art. 110-5 de esta comunidad (ADR 004 §8
   y ADR 006 §1), y la que sostiene la expresión «por descendiente» de los apartados 2.1 y 2.2.

3. **Los tramos contiguos resuelven sus límites con el precepto vecino (ADR 003 §1.2).** La letra
   b.1) dice «no supere los 12.000 euros» (6.500 en individual) y la b.2) «se sitúe entre 12.000,01
   y 20.000,00 euros» (6.500,01 a 10.000,00 en individual), de modo que 12.000,00 euros exactos se
   quedan en la b.1) y 12.000,01 estrenan la b.2); la cadena de `if` asigna cada límite al tramo
   inferior y no hace falta ninguna comparación negativa.

4. **El 25 por 100 se compone en `decimal` y la conversión a `money` es única por sumando (ADR 003
   §3.d.1 y `AGENTS.md` §5.4).** El porcentaje (`coefficient`) multiplica el gasto en `decimal` y la
   acotación por el límite se hace también en `decimal`, de modo que no hay dos redondeos
   encadenados sobre `money`: 25 por 100 de 800,02 euros son 200,005 y el límite de 300 euros no lo
   toca, así que la deducción es 200,01 y no 200,00.

5. **La minoración por ayudas del apartado 3 se aplica por descendiente, después del límite, y con
   suelo en `$0` en cada sumando (ADR 003 §4.1).** La ley minora «la deducción resultante» de cada
   descendiente en las ayudas que cubren esos mismos gastos, así que el orden es gasto, porcentaje,
   límite, ayuda y suelo; una ayuda superior a la deducción del descendiente deja ese sumando en
   `$0` y no descuenta nada de los demás.

6. **Los descendientes llegan ya depurados por el llamador.** El apartado 4 remite al mínimo por
   descendientes del art. 58 LIRPF, el art. 110-22.1 exige minoría de edad y discapacidad igual o
   superior al 65 por 100, y el apartado 6 (consorcio conyugal aragonés) atribuye el gasto. Son
   hechos acreditados y reglas del mínimo estatal que la spec congelada sitúa fuera del módulo: la
   lista `descendants` trae solo los descendientes con derecho y con el gasto y la ayuda ya
   atribuidos a este declarante, y el módulo no los revalida (ADR 003 §4.2). Por eso los umbrales
   de 65 % y 18 años del backlog no se prueban aquí: no son entradas de estos dos *scope*.

7. **Sin acceso a la deducción, importe cero: regla base y excepción positiva.** Cada *scope* tiene
   una regla base de `$0` y la concesión como `exception` de la anterior bajo la condición positiva
   de `access_limit_met`, así que ni el límite de base imponible ni la falta de familia numerosa se
   escriben con un `not` (`AGENTS.md` §1.2 y `docs/CATALA_1X_SPEC.md` §3.3). Una lista vacía de
   descendientes da `$0` por la propia suma.

8. **Ninguno de los dos artículos lleva incremento por el régimen de fiscalidad diferenciada del
   medio rural**, porque no figuran en el art. 160-2 de la norma aragonesa; el límite por
   descendiente es el del apartado 2 y nada más.

## Artículo 110-21. Deducción de la cuota íntegra autonómica por gastos en clases de apoyo o refuerzo.

###### Artículo 110-21. Deducción de la cuota íntegra autonómica por gastos en clases de apoyo o refuerzo.

1\. Los contribuyentes podrán deducirse las cantidades destinadas al pago de las clases de apoyo o refuerzo recibidas por sus descendientes, en horario extraescolar, de las materias objeto de enseñanza en Educación Infantil, Educación Básica Obligatoria y Formación Profesional Básica, desarrolladas o impartidas tanto en los propios centros educativos como en centros externos, sean públicos o privados, así como las cantidades abonadas a personas físicas, dadas de alta en el correspondiente epígrafe del Impuesto sobre Actividades Económicas (IAE), en contraprestación por las clases particulares impartidas sobre dichas materias.

2\. El importe de la deducción será el 25 % de las cantidades satisfechas con los siguientes límites y condiciones:

2.1 En las declaraciones conjuntas:

a) En el supuesto de contribuyentes que formen parte de una “familia numerosa” y la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro no supere los 40.000 euros: hasta un máximo de 300 euros por descendiente.

b) En el supuesto de contribuyentes no integrados en una “familia numerosa” y la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro no supere los 25.000 euros:

b.1) Cuando la suma de bases imponibles no supere los 12.000 euros: hasta un máximo de 200 euros por descendiente.

b.2) Cuando la suma de bases imponibles se sitúe entre 12.000,01 y 20.000,00 euros: hasta un máximo de 100 euros por descendiente.

b.3) Cuando la suma de bases imponibles se sitúe entre 20.000,01 y 25.000,00 euros: hasta un máximo de 80 euros por descendiente

2.2 En las declaraciones individuales:

a) En el supuesto de contribuyentes que formen parte de una “familia numerosa” y la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro no supere los 30.000 euros: hasta un máximo de 300 euros por descendiente.

b) En el supuesto de contribuyentes no integrados en una “familia numerosa” y la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro no supere los 12.500 euros:

b.1) Cuando la suma de bases imponibles no supere los 6.500 euros: hasta un máximo de 100 euros por descendiente.

b.2) Cuando la suma de bases imponibles se sitúe entre 6.500,01 y 10.000,00 euros: hasta un máximo de 80 euros por descendiente.

b.3) Cuando la suma de bases imponibles se sitúe entre 10.000,01 y 12.500,00 euros: hasta un máximo de 50 euros por descendiente.

3\. La deducción resultante de la aplicación de los apartados anteriores deberá minorarse, por cada descendiente, en la cantidad correspondiente a las ayudas percibidas, en el período impositivo de que se trate, de la Administración de la Comunidad Autónoma de Aragón o de cualquier otra Administración pública que cubran la totalidad o parte de los gastos señalados en el apartado 1.

4\. Para la aplicación de la presente deducción, solo se tendrán en cuenta aquellos descendientes que den derecho a la aplicación del mínimo por descendientes en el artículo 58 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de otras leyes reguladoras de impuestos.

5\. A los efectos de lo dispuesto en este artículo, el concepto de familia numerosa es el establecido por la Ley 40/2003, de 18 de noviembre, de Protección a las Familias Numerosas.

6\. La deducción corresponderá a quien haya satisfecho las cantidades destinadas al pago de las clases de apoyo o refuerzo. No obstante, si se trata de matrimonios con el régimen económico del consorcio conyugal aragonés o análogo, las cantidades satisfechas se atribuirán a ambos cónyuges por partes iguales.

7\. La acreditación documental del gasto deberá realizarse mediante factura o cualquier otro medio del tráfico jurídico o económico admitido en Derecho.

El apartado 1 delimita el gasto —clases de apoyo o refuerzo en horario extraescolar de las materias
de Educación Infantil, Educación Básica Obligatoria y Formación Profesional Básica, con clases
particulares de personas físicas dadas de alta en el IAE incluidas—; el apartado 2 fija el 25 por
100 del gasto con dos tablas de límites por descendiente, una por modalidad de declaración y otra
según el título de familia numerosa; el apartado 3 manda minorar la deducción de cada descendiente en
las ayudas públicas que cubran esos gastos; y los apartados 4 a 7 remiten al mínimo por descendientes
del art. 58 LIRPF, al concepto de familia numerosa de la Ley 40/2003, a la atribución del gasto y a
la acreditación documental.

```catala
scope AragonSupportClassesDeduction:
  # Art. 110-21.2: «la cantidad resultante de la suma de la base imponible general y de la base
  # imponible del ahorro». Se conserva el signo de cada base (arts. 48.a y 50.3 LIRPF, ADR 003
  # §4.1): una base general negativa no se recorta para comparar.
  definition income_sum equals general_tax_base + savings_tax_base

  # Arts. 110-21.2.1.a) y b) y 2.2.a) y b): el acceso a la deducción exige que la suma de las bases
  # imponibles «no supere» 40.000 euros con familia numerosa en conjunta, 25.000 sin ella en
  # conjunta, 30.000 con ella en individual y 12.500 sin ella en individual. «No supere» es `<=`
  # (ADR 003 §1.1): el importe exacto da derecho y un céntimo más lo quita.
  definition access_limit_met equals
    if large_family_title then
      (if filing_mode = Individual then income_sum <= $30,000.00
       else income_sum <= $40,000.00)
    else
      (if filing_mode = Individual then income_sum <= $12,500.00
       else income_sum <= $25,000.00)

  # Art. 110-21.2: «el 25 % de las cantidades satisfechas». Es un coeficiente de la cadena, no un
  # importe, así que se declara en `decimal`.
  definition coefficient equals 0.25

  # Arts. 110-21.2.1.a) y b.1) a b.3) y 2.2.a) y b.1) a b.3): límite máximo por descendiente según
  # el título de familia numerosa, la modalidad y el tramo de la suma de bases imponibles. Con
  # familia numerosa el tope es único —300 euros— y la renta solo decide el acceso; sin ella hay
  # tres tramos por modalidad. Los límites se encadenan del tramo inferior al superior: 12.000,00 y
  # 6.500,00 euros exactos se quedan en la letra b.1), y 12.000,01 y 6.500,01 estrenan la b.2)
  # (ADR 003 §1.2). Fuera de los tramos y del acceso el tope es cero.
  definition maximum_deduction_per_descendant equals
    if large_family_title then $300.00
    else
      (if filing_mode = Individual then
         (if income_sum <= $6,500.00 then $100.00
          else if income_sum <= $10,000.00 then $80.00
          else if income_sum <= $12,500.00 then $50.00
          else $0)
       else
         (if income_sum <= $12,000.00 then $200.00
          else if income_sum <= $20,000.00 then $100.00
          else if income_sum <= $25,000.00 then $80.00
          else $0))

  # Arts. 110-21.2 y 110-21.3: sin acceso por la suma de las bases imponibles no hay deducción.
  label no_right_to_support_classes_deduction_art_110_21
  definition support_classes_deduction equals $0

  # Arts. 110-21.2 y 110-21.3: suma de los sumandos de cada descendiente. Por cada uno, el 25 por
  # 100 del gasto se compone en `decimal`, se acota en `decimal` con el límite del apartado 2 y se
  # convierte a `money` una sola vez (ADR 003 §3.d.1); después se minora la ayuda del apartado 3 y el
  # sumando se acota en `$0`, de modo que la deducción nunca es negativa (ADR 003 §4.1). El límite se
  # agota por descendiente y no globalmente (ADR 004 §8).
  label support_classes_deduction_art_110_21
  exception no_right_to_support_classes_deduction_art_110_21
  definition support_classes_deduction
  under condition access_limit_met
  consequence equals
    Money.sum of
      (map each descendant among descendants to
        Money.max of $0,
          (($1.00 * (Decimal.min of
                       ((decimal of descendant.deductible_expense) * coefficient),
                       (decimal of maximum_deduction_per_descendant)))
           - descendant.public_aid_for_same_expenses))
```

## Artículo 110-22. Deducción de la cuota íntegra autonómica por gastos en formación para la autonomía y la vida independiente de menores con discapacidad.

###### Artículo 110-22. Deducción de la cuota íntegra autonómica por gastos en formación para la autonomía y la vida independiente de menores con discapacidad.

1\. Los contribuyentes podrán deducirse las cantidades destinadas al pago de actividades de formación dirigidas al fomento de la autonomía y de la vida independiente de los descendientes menores de edad con una discapacidad igual o superior al 65 por 100.

2\. El importe de la deducción será el 25 % de las cantidades satisfechas con los siguientes límites y condiciones:

2.1 En las declaraciones conjuntas:

a) En el supuesto de contribuyentes que formen parte de una “familia numerosa” y la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro no supere los 40.000 euros: hasta un máximo de 300 euros por descendiente.

b) En el supuesto de contribuyentes no integrados en una “familia numerosa” y la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro no supere los 25.000 euros:

b.1) Cuando la suma de bases imponibles no supere los 12.000 euros: hasta un máximo de 200 euros por descendiente.

b.2) Cuando la suma de bases imponibles se sitúe entre 12.000,01 y 20.000,00 euros: hasta un máximo de 100 euros por descendiente.

b.3) Cuando la suma de bases imponibles se sitúe entre 20.000,01 y 25.000,00 euros: hasta un máximo de 80 euros por descendiente

2.2 En las declaraciones individuales:

a) En el supuesto de contribuyentes que formen parte de una “familia numerosa” y la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro no supere los 30.000 euros: hasta un máximo de 300 euros por descendiente.

b) En el supuesto de contribuyentes no integrados en una “familia numerosa” y la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro no supere los 12.500 euros:

b.1) Cuando la suma de bases imponibles no supere los 6.500 euros: hasta un máximo de 100 euros por descendiente.

b.2) Cuando la suma de bases imponibles se sitúe entre 6.500,01 y 10.000,00 euros: hasta un máximo de 80 euros por descendiente.

b.3) Cuando la suma de bases imponibles se sitúe entre 10.000,01 y 12.500,00 euros: hasta un máximo de 50 euros por descendiente.

3\. La deducción resultante de la aplicación de los apartados anteriores deberá minorarse, por cada descendiente, en la cantidad correspondiente a las ayudas percibidas, en el período impositivo de que se trate, de la Administración de la Comunidad Autónoma de Aragón o de cualquier otra Administración pública que cubran la totalidad o parte de los gastos señalados en el apartado 1.

4\. Para la aplicación de la presente deducción, solo se tendrán en cuenta aquellos descendientes que den derecho a la aplicación del mínimo por descendientes en el artículo 58 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de otras leyes reguladoras de impuestos.

5\. A los efectos de lo dispuesto en este artículo, el concepto de familia numerosa es el establecido por la Ley 40/2003, de 18 de noviembre, de Protección a las Familias Numerosas.

6\. La deducción corresponderá a quien haya satisfecho las cantidades destinadas al pago de la formación. No obstante, si se trata de matrimonios con el régimen económico del consorcio conyugal aragonés o análogo, las cantidades satisfechas se atribuirán a ambos cónyuges por partes iguales.

7\. La acreditación documental del gasto deberá realizarse mediante factura o cualquier otro medio del tráfico jurídico o económico admitido en Derecho.

El artículo reproduce la estructura del art. 110-21 para un gasto distinto —actividades de formación
dirigidas al fomento de la autonomía y de la vida independiente— y para un colectivo concreto, los
descendientes menores de edad con discapacidad igual o superior al 65 por 100; el porcentaje, las dos
tablas de límites por descendiente, la minoración por ayudas y el resto de remisiones son idénticos,
así que el segundo *scope* repite la cadena con el nombre de su salida.

```catala
scope AragonAutonomyTrainingDeduction:
  # Art. 110-22.2, que reproduce el art. 110-21.2: «la cantidad resultante de la suma de la base
  # imponible general y de la base imponible del ahorro», con el signo de cada base (ADR 003 §4.1).
  definition income_sum equals general_tax_base + savings_tax_base

  # Arts. 110-22.2.1.a) y b) y 2.2.a) y b), con los mismos importes que el art. 110-21.2: 40.000
  # euros con familia numerosa en conjunta, 25.000 sin ella en conjunta, 30.000 con ella en
  # individual y 12.500 sin ella en individual, todos con «no supere» y por tanto `<=` (ADR 003
  # §1.1).
  definition access_limit_met equals
    if large_family_title then
      (if filing_mode = Individual then income_sum <= $30,000.00
       else income_sum <= $40,000.00)
    else
      (if filing_mode = Individual then income_sum <= $12,500.00
       else income_sum <= $25,000.00)

  # Art. 110-22.2: «el 25 % de las cantidades satisfechas», el mismo coeficiente que el art.
  # 110-21.2.
  definition coefficient equals 0.25

  # Arts. 110-22.2.1.a) y b.1) a b.3) y 2.2.a) y b.1) a b.3): los límites por descendiente de la
  # tabla del art. 110-21, con la misma lectura de los tramos contiguos (ADR 003 §1.2) y el tope
  # único de 300 euros con familia numerosa.
  definition maximum_deduction_per_descendant equals
    if large_family_title then $300.00
    else
      (if filing_mode = Individual then
         (if income_sum <= $6,500.00 then $100.00
          else if income_sum <= $10,000.00 then $80.00
          else if income_sum <= $12,500.00 then $50.00
          else $0)
       else
         (if income_sum <= $12,000.00 then $200.00
          else if income_sum <= $20,000.00 then $100.00
          else if income_sum <= $25,000.00 then $80.00
          else $0))

  # Arts. 110-22.2 y 110-22.3: sin acceso por la suma de las bases imponibles no hay deducción.
  label no_right_to_autonomy_training_deduction_art_110_22
  definition autonomy_training_deduction equals $0

  # Arts. 110-22.2 y 110-22.3: suma de los sumandos de cada descendiente, con el 25 por 100
  # compuesto en `decimal`, la acotación por el límite del apartado 2 en `decimal` y una sola
  # conversión a `money` por sumando (ADR 003 §3.d.1); la ayuda del apartado 3 minora el sumando y el
  # suelo en `$0` lo deja no negativo (ADR 003 §4.1). El límite se agota por descendiente.
  label autonomy_training_deduction_art_110_22
  exception no_right_to_autonomy_training_deduction_art_110_22
  definition autonomy_training_deduction
  under condition access_limit_met
  consequence equals
    Money.sum of
      (map each descendant among descendants to
        Money.max of $0,
          (($1.00 * (Decimal.min of
                       ((decimal of descendant.deductible_expense) * coefficient),
                       (decimal of maximum_deduction_per_descendant)))
           - descendant.public_aid_for_same_expenses))
```
