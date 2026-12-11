> Module Cantabria_health_expense_deductions
> Using Fiscal_types

# W2-CB-06 — Deducciones por gastos de enfermedad: honorarios sanitarios, enfermedades raras y esclerosis lateral amiotrófica (art. 2.7)

Las tres deducciones de la cuota íntegra autonómica cántabra que se calculan sobre gastos de
enfermedad: el 10 % de los honorarios profesionales sanitarios del art. 2.7.1, con sus topes de 500
y 700 euros incrementados en 100 euros por cada contribuyente con discapacidad igual o superior al
65 %; el 20 % de los gastos de diagnóstico y tratamiento de enfermedades raras del art. 2.7.2, con
topes de 1.000 y 1.200 euros; y el 50 % de los gastos de la esclerosis lateral amiotrófica del art.
2.7.3, con un tope único de 2.000 euros. Los tres comparten la base del art. 2.7.4 y el prorrateo
por partes iguales entre los contribuyentes declarantes con derecho de los apartados 2 y 3. Cada
`scope` calcula y publica su propio importe; la suma de las deducciones y su aplicación a la cuota
líquida autonómica son del ticket de cierre de la comunidad.

Texto literal copiado sin modificar de `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md`
(`BOCT-c-2008-90028`, commit `b0a707d5bcda0b0fbd8c44276ecee5cce047b603`, fijado en
`sources/MANIFEST.json`): Ley de Cantabria 6/2008, de 26 de diciembre, de medidas fiscales y de
contenido financiero. Se copian los cuatro apartados del art. 2.7 —líneas 208 a 216 para el
apartado 1, 218 a 222 para el 2, 224 a 226 para el 3 y 228 a 232 para la base común del 4— en la
redacción vigente en el ejercicio 2026, sin resumir ni parafrasear.

Decisiones de modelado que la letra no cierra y que se aplican aquí:

1. **«Inferior a» es `<` en los dos umbrales de base liquidable (ADR 003 §1.1).** Los 22.946,00
   euros de la individual y los 31.485,00 de la conjunta quedan fuera del derecho a la deducción:
   el caso exacto vale `$0`, y solo por debajo se practica.
2. **El incremento de 100 euros del art. 2.7.1 es único en tributación individual.** El párrafo
   tercero lo liga al propio contribuyente («cuando el contribuyente sea una persona con
   discapacidad»), de modo que una entrada mayor que uno no multiplica el tope individual; en
   conjunta, en cambio, el incremento es «por cada contribuyente que se encuentre en dicha
   situación» y sí se multiplica por el número de declarantes con el grado acreditado.
3. **La suma del incremento es una suma en `money` sobre el límite legal, no un segundo
   redondeo.** `$500.00 + $100.00 * n` opera sobre importes exactos al céntimo, así que la
   advertencia de redondeo único del ADR 003 §3.d no se toca.
4. **Los topes de los tres apartados se aplican a la magnitud ya calculada y antes del
   prorrateo.** El art. 2.7.2 fija el límite «anual» de la deducción y después ordena repartir «su
   importe»; topar la parte de cada declarante dejaría dos topes enteros por el mismo gasto y el
   total podría duplicar el límite legal. El tope, el producto y el reparto se arrastran en
   `decimal` y se convierten a `money` una sola vez (ADR 003 §3.d.1 y ADR 004 §7).
5. **La fracción del reparto se acota en `(0, 1]` con `Integer.max` (ADR 003 §3.e.2).** El divisor
   `taxpayers_with_right_for_same_expenses` es una precondición del llamador (`>= 1`, ADR 003 §4.4)
   y el módulo la protege con `Integer.max of (…, 1)`: un cero no rompe el cálculo y deja la
   deducción entera en manos de un único declarante.
6. **Suelo `$0` en cada base y en cada deducción (ADR 003 §4.1).** Un gasto o un honorario
   negativo es una entrada fuera de dominio y no resta: la base se acota con `Money.max of $0, (…)`
   y el resultado nunca es negativo.
7. **La base del art. 2.7.4 la aplica el llamador.** Las exclusiones —primas de seguros médicos,
   prestaciones reintegrables por la Seguridad Social o la mutua y cantidades satisfechas a
   asociaciones sin ánimo de lucro que disfruten de la deducción por donativos del art. 68.3
   LIRPF— y la exigencia de pago por medios distintos del efectivo son acotaciones del importe
   satisfecho que el módulo recibe ya depuradas; el requisito de factura y de medio de pago se
   documenta en el contrato de cada entrada (ADR 003 §4.2).
8. **El prorrateo se activa por el número de declarantes con derecho, no por la modalidad.** El
   art. 2.7.2 y el art. 2.7.3 hablan de «dos contribuyentes declarantes» que incluyen en su mínimo
   familiar a la misma persona; el módulo recibe el número por la entrada homónima y reparte por
   partes iguales sin mirar la modalidad de tributación, que solo decide el tope del art. 2.7.2.
9. **El art. 2.7.3 no tiene límite de base liquidable.** El párrafo final que impone el requisito
   de base liquidable aparece en los apartados 1 y 2 y no en el 3, así que el `scope` de la ELA no
   recibe `taxpayer_income_minus_allowance` ni lo comprueba.

Esta es la `catala-metadata` congelada por el Planner (`docs/wave2_backlog/cantabria.json`,
ticket `W2-CB-06`, huella
`7b9bdf9ceefe806dad3032364e98e8bd357a54ebc319b54a3a6763d441346e6d`). No se modifica sin pasar
por el Planner, y el Coder la reproduce completa y sin cambios.

```catala-metadata
declaration scope CantabriaHealthExpenseDeduction:
  # Art. 2.7.1: «El contribuyente se podrá deducir un 10 % de los honorarios profesionales
  # abonados durante el año por la prestación de servicios sanitarios por motivo de enfermedad,
  # salud dental, embarazo y nacimiento de hijos, accidentes e invalidez, tanto propios como de
  # las personas que se incluyan en el mínimo familiar».
  input health_service_fees_paid content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 2.7.1, párrafos segundo y tercero: límite de 500 euros en individual y 700 en conjunta,
  # «incrementad[o]s en 100 euros [...] cuando el contribuyente sea una persona con discapacidad y
  # acredite un grado de discapacidad igual o superior al 65 %. En el caso de tributación conjunta
  # el incremento será de 100 euros por cada contribuyente que se encuentre en dicha situación».
  input declarants_with_disability_at_least_65 content integer
  # Art. 2.7.1, párrafo final: «Que la base liquidable del periodo, después de las reducciones por
  # mínimo personal y familiar sea inferior a 22.946 euros en tributación individual o a 31.485
  # euros en tributación conjunta».
  input taxpayer_income_minus_allowance content money
  internal applicable_cap content money
  internal income_limit_met content boolean
  internal deduction_before_cap content decimal
  output health_expense_deduction content money

declaration scope CantabriaRareDiseaseExpenseDeduction:
  # Art. 2.7.2: «El contribuyente se podrá deducir un 20 % de los gastos [...] relacionados con el
  # diagnóstico y tratamiento de una enfermedad de las denominadas «raras»», con un límite anual
  # de 1.000 euros en individual y 1.200 en conjunta y prorrateo por partes iguales entre los dos
  # contribuyentes declarantes con derecho.
  input rare_disease_expenses_paid content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 2.7.2: «Cuando dos contribuyentes declarantes tengan derecho a la aplicación de esta
  # deducción [...] su importe se prorrateará entre ellos por partes iguales». Precondición: >= 1.
  input taxpayers_with_right_for_same_expenses content integer
  # Art. 2.7.2, párrafo final: mismo requisito de base liquidable que el apartado 1.
  input taxpayer_income_minus_allowance content money
  internal applicable_cap content money
  internal income_limit_met content boolean
  internal prorated_deduction content decimal
  output rare_disease_expense_deduction content money

declaration scope CantabriaAlsExpenseDeduction:
  # Art. 2.7.3: «El contribuyente se podrá deducir un 50 % de los gastos [...] relacionados con el
  # diagnóstico y tratamiento de la esclerosis lateral amiotrófica», con un límite anual de 2.000
  # euros y prorrateo por partes iguales entre los dos contribuyentes declarantes con derecho. El
  # apartado no exige límite de base liquidable.
  input als_expenses_paid content money
  # Art. 2.7.3: «Cuando dos contribuyentes declarantes tengan derecho [...] su importe se
  # prorrateará entre ellos por partes iguales». Precondición: >= 1.
  input taxpayers_with_right_for_same_expenses content integer
  internal prorated_deduction content decimal
  output als_expense_deduction content money
```

## Artículo 2.7. Deducciones por gastos de enfermedad

7\. Deducciones por gastos de enfermedad.

1\. El contribuyente se podrá deducir un 10 % de los honorarios profesionales abonados durante el año por la prestación de servicios sanitarios por motivo de enfermedad, salud dental, embarazo y nacimiento de hijos, accidentes e invalidez, tanto propios como de las personas que se incluyan en el mínimo familiar, siempre y cuando estos honorarios no estén cubiertos por la Seguridad Social o en su caso por la Mutua o entidad aseguradora correspondiente del contribuyente.

Esta deducción tendrá un límite anual de 500 euros en tributación individual y 700 en tributación conjunta.

Estos límites se incrementarán en 100 euros en tributación individual cuando el contribuyente sea una persona con discapacidad y acredite un grado de discapacidad igual o superior al 65 %. En el caso de tributación conjunta el incremento será de 100 euros por cada contribuyente que se encuentre en dicha situación.

Requisito para la deducción: Que la base liquidable del periodo, después de las reducciones por mínimo personal y familiar sea inferior a 22.946 euros en tributación individual o a 31.485 euros en tributación conjunta.

Los honorarios profesionales abonados por servicios sanitarios por motivo de enfermedad, salud
dental, embarazo y nacimiento de hijos, accidentes e invalidez —propios o de las personas incluidas
en el mínimo familiar— se deducen al 10 %, con un límite anual de 500 euros en tributación
individual y 700 en conjunta, incrementados en 100 euros por cada contribuyente con un grado de
discapacidad igual o superior al 65 % acreditado, y solo si la base liquidable del periodo tras las
reducciones por mínimo personal y familiar queda por debajo de 22.946 euros en individual o de
31.485 en conjunta. El tope y el umbral se resuelven por modalidad (notas 1 y 2) y la cadena se
cierra en `decimal` con una sola conversión a `money` (nota 4).

2\. El contribuyente se podrá deducir un 20 % de los gastos tanto propios como de las personas que se incluyan en el mínimo familiar relacionados con el diagnóstico y tratamiento de una enfermedad de las denominadas «raras», incluidas en el Registro Estatal de enfermedades raras creado por Real Decreto 1091/2015, de 4 de diciembre, siempre y cuando estos gastos no estén cubiertos por la Seguridad Social o en su caso por la Mutua o entidad aseguradora correspondiente del contribuyente.

Esta deducción tendrá un límite anual de 1.000 euros en tributación individual y 1.200 en tributación conjunta. Cuando dos contribuyentes declarantes tengan derecho a la aplicación de esta deducción por corresponder a gastos relacionados con personas que ambos incluyan en su mínimo familiar su importe se prorrateará entre ellos por partes iguales.

Requisito para la deducción: Que la base liquidable del periodo, después de las reducciones por mínimo personal y familiar sea inferior a 22.946 euros en tributación individual o a 31.485 euros en tributación conjunta.

El 20 % de los gastos de diagnóstico y tratamiento de una enfermedad de las denominadas «raras»
incluidas en el Registro Estatal creado por el Real Decreto 1091/2015, con un límite anual de 1.000
euros en individual y 1.200 en conjunta, prorrateado por partes iguales cuando dos contribuyentes
declarantes tienen derecho por los gastos de una misma persona que ambos incluyen en su mínimo
familiar, y con el mismo requisito de base liquidable que el apartado 1 (notas 1, 4 y 5).

3\. El contribuyente se podrá deducir un 50 % de los gastos tanto propios como de las personas que se incluyan en el mínimo familiar relacionados con el diagnóstico y tratamiento de la esclerosis lateral amiotrófica, siempre y cuando estos gastos no estén cubiertos por la Seguridad Social o en su caso por la Mutua o entidad aseguradora correspondiente del contribuyente.

Esta deducción tendrá un límite anual de 2.000 euros. Cuando dos contribuyentes declarantes tengan derecho a la aplicación de esta deducción por corresponder a gastos relacionados con personas que ambos incluyan en su mínimo familiar su importe se prorrateará entre ellos por partes iguales.

El 50 % de los gastos de diagnóstico y tratamiento de la esclerosis lateral amiotrófica, con un
límite anual de 2.000 euros y el mismo prorrateo por partes iguales entre los dos contribuyentes
declarantes con derecho. Este apartado no exige límite de base liquidable (notas 4, 5 y 9).

4\. En los tres supuestos anteriores de deducciones por gastos de enfermedad la base de esta deducción estará constituida por las cantidades justificadas con factura y satisfechas, mediante tarjeta de crédito o débito, transferencia bancaria, cheque nominativo o ingreso en cuentas en entidades de crédito, a las personas o entidades que presten los servicios. En ningún caso, darán derecho a practicar esta deducción las cantidades satisfechas mediante entregas de dinero en efectivo.

No se integrarán en la base de la deducción las primas satisfechas por seguros médicos ni el importe de las prestaciones médicas que sean reintegrables por la seguridad social o las entidades que la sustituyan.

Tampoco se incluirán en la base de la deducción las cantidades satisfechas a asociaciones sin ánimo de lucro declaradas de utilidad pública que disfruten de la deducción por donativos y otras aportaciones reguladas en el apartado 3 del artículo 68 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio.

Las tres bases se forman con cantidades justificadas con factura y satisfechas por tarjeta, cheque
nominativo, transferencia o ingreso en cuenta, nunca en efectivo, y excluyen las primas de seguros
médicos, las prestaciones reintegrables y las cantidades satisfechas a asociaciones sin ánimo de
lucro que disfruten de la deducción por donativos del art. 68.3 LIRPF. Son acotaciones del importe
que el módulo recibe ya depurado (nota 7).


```catala
scope CantabriaHealthExpenseDeduction:
  # Art. 2.7.1, párrafos segundo y tercero: 500 euros en individual y 700 en conjunta, «incrementad[o]s
  # en 100 euros» —en individual cuando el propio contribuyente acredita el 65 %, una sola vez
  # (nota 2); en conjunta «por cada contribuyente que se encuentre en dicha situación»—. La suma
  # opera sobre importes exactos al céntimo (nota 3) y el `Integer.max` acota una entrada negativa
  # fuera de dominio en cero.
  definition applicable_cap equals
    if filing_mode = Joint
    then $700.00
         + $100.00
           * (decimal of (Integer.max of (declarants_with_disability_at_least_65, 0)))
    else if declarants_with_disability_at_least_65 >= 1 then $600.00
    else $500.00

  # Art. 2.7.1, párrafo final: «Que la base liquidable del periodo, después de las reducciones por
  # mínimo personal y familiar sea inferior a 22.946 euros en tributación individual o a 31.485
  # euros en tributación conjunta». «Inferior a» es `<` (ADR 003 §1.1): el valor exacto queda fuera
  # del derecho a la deducción.
  definition income_limit_met equals
    if filing_mode = Joint
    then taxpayer_income_minus_allowance < $31,485.00
    else taxpayer_income_minus_allowance < $22,946.00

  # Art. 2.7.1: «un 10 % de los honorarios profesionales abonados durante el año». La base se acota
  # en `$0` —un honorario negativo es una entrada fuera de dominio y la deducción nunca resta
  # (ADR 003 §4.1)— y el producto se queda en `decimal` para que el único redondeo sea el de la
  # conversión final a `money` (ADR 003 §3.d.1).
  definition deduction_before_cap equals
    (decimal of (Money.max of $0, (health_service_fees_paid))) * 10%

  # Art. 2.7.1, párrafo final: fuera del límite de base liquidable no se practica la deducción. Es
  # la regla base del importe y la concede la excepción positiva de abajo, sin ningún `not`
  # (AGENTS.md §1.2).
  label no_right_to_health_expense_deduction_art_2_7_1
  definition health_expense_deduction equals $0

  # Art. 2.7.1, párrafos primero a tercero: el 10 % de los honorarios con el límite anual de 500,
  # 600, 700 u 800 euros que fija `applicable_cap`. El tope —importe legal en `money`— se aplica
  # sobre la magnitud ya convertida una sola vez (ADR 003 §3.d.1).
  label health_expense_deduction_art_2_7_1
  exception no_right_to_health_expense_deduction_art_2_7_1
  definition health_expense_deduction
  under condition income_limit_met
  consequence equals Money.min of applicable_cap, ($1.00 * deduction_before_cap)

scope CantabriaRareDiseaseExpenseDeduction:
  # Art. 2.7.2, párrafo segundo: «un límite anual de 1.000 euros en tributación individual y 1.200
  # en tributación conjunta».
  definition applicable_cap equals
    if filing_mode = Joint then $1,200.00
    else $1,000.00

  # Art. 2.7.2, párrafo final: el mismo requisito de base liquidable que el apartado 1 —22.946 euros
  # en individual y 31.485 en conjunta, «inferior a», es decir `<` (ADR 003 §1.1)—.
  definition income_limit_met equals
    if filing_mode = Joint
    then taxpayer_income_minus_allowance < $31,485.00
    else taxpayer_income_minus_allowance < $22,946.00

  # Art. 2.7.2: el 20 % de los gastos, topado por el límite anual y repartido por partes iguales
  # entre los contribuyentes declarantes con derecho (nota 4). Toda la cadena —producto, tope y
  # reparto— se arrastra en `decimal` y se convierte a `money` una sola vez (ADR 003 §3.d.1 y
  # ADR 004 §7); el divisor entra protegido en `(0, 1]` (ADR 003 §3.e.2 y nota 5) y la base se
  # acota en `$0` (ADR 003 §4.1).
  definition prorated_deduction equals
    Decimal.min of
      ((decimal of applicable_cap),
       (decimal of (Money.max of $0, (rare_disease_expenses_paid))) * 20%)
    / (decimal of (Integer.max of (taxpayers_with_right_for_same_expenses, 1)))

  # Art. 2.7.2, párrafo final: sin base liquidable por debajo del umbral no hay deducción. Regla
  # base del importe y excepción positiva de abajo (AGENTS.md §1.2).
  label no_right_to_rare_disease_expense_deduction_art_2_7_2
  definition rare_disease_expense_deduction equals $0

  # Art. 2.7.2: el importe prorrateado y ya topado, con la única conversión a `money` (nota 4).
  label rare_disease_expense_deduction_art_2_7_2
  exception no_right_to_rare_disease_expense_deduction_art_2_7_2
  definition rare_disease_expense_deduction
  under condition income_limit_met
  consequence equals $1.00 * prorated_deduction

scope CantabriaAlsExpenseDeduction:
  # Art. 2.7.3: el 50 % de los gastos con «un límite anual de 2.000 euros» y el reparto por partes
  # iguales entre los contribuyentes declarantes con derecho, en una sola cadena `decimal` con una
  # única conversión a `money` (ADR 003 §3.d.1 y ADR 004 §7). El apartado no exige límite de base
  # liquidable (nota 9); el divisor entra protegido (ADR 003 §3.e.2) y la base se acota en `$0`
  # (ADR 003 §4.1).
  definition prorated_deduction equals
    Decimal.min of
      ((decimal of $2,000.00),
       (decimal of (Money.max of $0, (als_expenses_paid))) * 50%)
    / (decimal of (Integer.max of (taxpayers_with_right_for_same_expenses, 1)))

  # Art. 2.7.3: el importe prorrateado y ya topado en 2.000 euros, con la única conversión a `money`.
  definition als_expense_deduction equals $1.00 * prorated_deduction
```
