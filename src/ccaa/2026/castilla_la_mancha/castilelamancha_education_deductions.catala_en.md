> Module CastileLaMancha_education_deductions
> Using Fiscal_types

# W2-CM-03 — Deducciones por gastos educativos y por gastos de guardería (arts. 3 y 3 bis)

Texto literal copiado sin modificar de `sources/ccaa/2026/castilla_la_mancha/BOE-A-2014-1368.md`
(`BOE-A-2014-1368`, commit `48d5294f256160c6c3bca73b014a17696f623da0`, fijado en
`sources/MANIFEST.json`): Ley 8/2013, de 21 de noviembre, de Medidas Tributarias de Castilla-La
Mancha. El art. 3 son las líneas 165-216 y el art. 3 bis las líneas 219-236; el límite de base
imponible de la deducción por guardería se cita del art. 13.2 (línea 673) de la misma norma.

La Ley 9/2008 está derogada por la Ley 8/2013 y las deducciones vigentes son las de sus arts. 1 a 12
nonies (`sources/README.md`, `AGENTS.md` §5.10). Las notas de consolidación «Se modifica…» del
fichero fijado quedan excluidas de la transcripción: el texto transcrito es el vigente en 2026.

El *scope* del módulo es la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/castilla_la_mancha.json`, ticket `W2-CM-03`, huella
`7cab0255a49923085276cabbe1fdf02fdba6695c8372afdc9de75ebc09b044ca`) y se reproduce aquí sin cambios:

```catala-metadata
declaration scope CastileLaManchaEducationExpensesDeduction:
  # Art. 3.1.a): el 100 por 100 de las cantidades satisfechas en la adquisición de libros de
  # texto editados para las enseñanzas del art. 3.2 de la Ley Orgánica 2/2006.
  input textbook_amounts_paid content money
  # Art. 3.1.b): el 15 por 100 de las cantidades satisfechas por cada una de las actividades
  # de las letras 1.º a 4.º (idiomas extraescolares, refuerzo, acceso a nuevas tecnologías y
  # estudios y residencia fuera del municipio).
  input educational_activity_amounts_paid content money
  # Art. 3.4: solo generan derecho los hijos o descendientes escolarizados que den derecho al
  # mínimo por descendientes del art. 58 LIRPF.
  input children_generating_deduction content integer
  # Art. 3.2: la base de comparación es «la suma de la base imponible general y de la base
  # imponible del ahorro menos el mínimo por descendientes» (casillas [0435], [0460] y [0514]).
  input general_tax_base content money
  input savings_tax_base content money
  input descendants_allowance content money
  # Art. 3.2.a) y b): los tramos dependen de que la declaración sea individual o conjunta.
  input filing_mode content Fiscal_types.FilingMode
  # Art. 3.2.a).2.º y b).2.º: la condición legal de familia numerosa cambia el tramo aplicable.
  input large_family_title content boolean
  # Art. 3.3: las deducciones se minoran en las becas y ayudas de cualquier Administración
  # Pública que cubran la totalidad o parte de esos gastos, y la minoración es global para
  # todos los hijos (Manual de Renta 2025).
  input scholarships_and_grants_received content money
  internal income_after_descendants_allowance content money
  internal per_child_limit content money
  # Art. 3.2, límite conjunto del Manual de Renta 2025: el límite individual se multiplica por
  # el número de hijos con derecho y se aplica a la deducción de todos ellos.
  internal aggregate_limit content money
  internal deduction_coefficient content decimal
  internal gross_deduction content money
  internal net_deduction content money
  output education_expenses_deduction content money

declaration scope CastileLaManchaChildcareDeduction:
  # Art. 3 bis.1: el 30 por 100 de las cantidades satisfechas por la custodia de hijas o hijos
  # menores de 3 años en guarderías o centros de educación infantil autorizados.
  input childcare_expenses_paid content money
  # Art. 3 bis.1: «De las cantidades satisfechas se deben minorar el importe de las becas o
  # ayudas obtenidas de cualquier Administración Pública que cubran todos o parte de los gastos
  # de custodia».
  input childcare_scholarships_received content money
  # Art. 3 bis.1: el máximo es de 500 euros por cada hija o hijo inscrito.
  input children_in_childcare content integer
  # Art. 3 bis.3: en el período impositivo en que la hija o el hijo cumpla los 3 años el límite
  # es de 250 euros.
  input children_reaching_three_years content integer
  # Art. 3 bis.2: el importe se prorratea por partes iguales cuando los hijos convivan con más
  # de un contribuyente con derecho al mínimo por descendientes.
  input taxpayers_sharing_deduction content integer
  # Art. 13.2: suma de las bases imponibles general y del ahorro.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal net_expenses content money
  internal per_child_limit content money
  internal aggregate_limit content money
  internal sharing_share content decimal
  internal deduction_coefficient content decimal
  internal deduction_before_limit content money
  output childcare_deduction content money
```

## Artículo 3. Deducciones por gastos en la adquisición de libros de texto, por la enseñanza de idiomas y otros gastos relacionados con la educación.

###### Artículo 3. Deducciones por gastos en la adquisición de libros de texto, por la enseñanza de idiomas y otros gastos relacionados con la educación.

1\. Se establecen las siguientes deducciones por gastos de adquisición de libros de texto, por enseñanza de idiomas y por otros gastos relacionados con la educación:

a) Los contribuyentes podrán deducirse de la cuota íntegra autonómica las cantidades satisfechas por los gastos destinados a la adquisición de libros de texto editados para las enseñanzas que ofrece el sistema educativo conforme al artículo 3.2 de la Ley Orgánica 2/2006, de 3 de mayo, de Educación, o norma que la sustituya.

b) Los contribuyentes podrán deducirse el 15 por ciento de las cantidades satisfechas durante el período impositivo, por cada una de las actividades que se relacionan a continuación, desarrolladas por sus hijos o descendientes durante las etapas correspondientes a las enseñanzas que ofrece el sistema educativo conforme al artículo 3.2 de la Ley Orgánica 2/2006, de 3 de mayo, o norma que la sustituya:

1.º Por la enseñanza de idiomas recibida como actividad extraescolar.

2.º Por aquellas actividades relacionadas con el aprendizaje fuera de los centros educativos como refuerzo o apoyo de las enseñanzas en las que estén matriculados.

3.º Por los gastos de acceso a las nuevas tecnologías necesarios para las enseñanzas en las que estén matriculados los hijos o descendientes. A tal efecto, se considerarán únicamente las cuantías satisfechas como cuota de alta a internet y la cuota de línea del primer mes, siempre que no se trate de un cambio de compañía y la línea no esté vinculada a una actividad económica.

4.º Por los gastos de estudio y residencia de hijos o descendientes fuera del municipio de residencia de la unidad familiar, siempre que el municipio donde se cursen los estudios se encuentre en Castilla-La Mancha y que en el lugar de residencia de la unidad familiar no exista dicha oferta educativa. Igualmente será aplicable esta deducción cuando el municipio donde se realicen los estudios se encuentre fuera de Castilla-La Mancha y no exista en la región oferta educativa para los estudios cursados.

2\. La cantidad total a deducir por los gastos señalados en el apartado anterior no excederá de las cuantías máximas que se indican a continuación:

a) Declaraciones conjuntas:

1.º Los contribuyentes que no tengan la condición legal de familia numerosa, para los que la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro menos el mínimo por descendientes se encuentre comprendida en los tramos que se indican a continuación, podrán deducirse hasta las siguientes cuantías:

Hasta 12.000,00 euros: 200 euros por hijo.

Entre 12.000,01 y 20.000,00 euros: 100 euros por hijo.

Entre 20.000,01 y 25.000,00 euros: 75 euros por hijo.

2.º Los contribuyentes que tengan la condición legal de familia numerosa, para los que la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro menos el mínimo por descendientes se encuentre comprendida en el tramo que se indica a continuación, podrán deducirse hasta las siguientes cuantías:

Hasta 40.000 euros: 300 euros por hijo.

b) Declaraciones individuales:

1.º Los contribuyentes que no tengan la condición legal de familia numerosa, para los que la cantidad resultante de la suma de la base imponible general y la base imponible del ahorro menos el mínimo por descendientes se encuentre comprendida en los tramos que se indican a continuación, podrán deducirse hasta las siguientes cuantías:

Hasta 6.500 euros: 100 euros por hijo.

Entre 6.500,01 y 10.000,00 euros: 75 euros por hijo.

Entre 10.000,01 y 12.500,00 euros: 50 euros por hijo.

2.º Los contribuyentes que tengan la condición legal de familia numerosa, para los que la cantidad resultante de la suma de la base imponible general y la base imponible del ahorro menos el mínimo por descendientes se encuentre comprendida en el tramo que se indica a continuación, podrán deducirse la siguiente cuantía:

Hasta 30.000 euros: 150 euros por hijo.

3\. Las deducciones resultantes de la aplicación de los apartados anteriores se minorarán en el importe de las becas y ayudas concedidas en el periodo impositivo de que se trate por la Administración de la Junta de Comunidades de Castilla-La Mancha, o por cualquier otra Administración Pública, que cubran la totalidad o parte de los gastos señalados en el apartado 1 del presente artículo.

4\. A los efectos de la aplicación de estas deducciones, sólo tendrán derecho a practicar la deducción los padres o ascendientes respecto de aquellos hijos o descendientes escolarizados que den derecho a la reducción prevista, en concepto de mínimo por descendientes, en el artículo 58 de la Ley 35/2006, de 28 de noviembre.

5\. Los contribuyentes que deseen gozar de la deducción establecida en este artículo deberán estar en posesión de los justificantes acreditativos del pago de los conceptos objeto de deducción.

Decisiones de modelado del art. 3 que la letra de la ley no cierra y que se aplican aquí:

1. **La base de comparación del art. 3.2 conserva el signo.** «La cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro menos el mínimo por descendientes» es una base, no una deducción, y el precepto no manda acotarla: una suma de bases negativa se compara con su signo y cae en el tramo inferior de su modalidad, que es el que da la cuantía máxima (ADR 003 §4.1). El llamador entrega las tres casillas ([0435], [0460] y [0514]) y el módulo hace la resta.

2. **Los tramos del art. 3.2 se resuelven con `<=` y el límite pertenece al tramo inferior (ADR 003 §1.2).** «Hasta 12.000,00 euros» es `<= $12,000.00` y la frontera inferior del tramo siguiente no se compara: «Entre 12.000,01 y 20.000,00 euros» es `<= $20,000.00`, porque `money` tiene exactamente dos decimales y no existe ningún importe entre 12.000,00 y 12.000,01. El último tramo de cada rama cierra la escalera y, por encima de su límite superior, la cuantía es `$0`: el art. 3.2 dice que «la cantidad total a deducir […] no excederá de las cuantías máximas que se indican» y no fija cuantía por encima del último tramo. Los tramos son excluyentes entre sí por construcción (una sola base, una sola modalidad y un solo estatus de familia numerosa), de modo que la selección de la cuantía es una función determinista de las entradas y no se declara con `label`/`exception`: no hay dos supuestos legales que puedan concurrir sobre la misma definición y no puede haber `Conflict` (`AGENTS.md` §1.2, ADR 003 §4.3).

3. **El 100 por 100 de los libros y el 15 por 100 de las actividades se componen en `decimal` y se convierten a `money` una sola vez.** El precepto describe una sola magnitud —la deducción por los gastos del apartado 1, después acotada y minorada—, así que la suma de los dos sumandos se arrastra en `decimal` y el único redondeo es el de `gross_deduction` (ADR 003 §3.c.1 y §3.d.1). El 100 por 100 de los libros no necesita producto: el importe satisfecho entra en la suma tal cual, ya en céntimos por ser `money`; el único coeficiente que el módulo aplica es el 15 por 100 del art. 3.1.b), que es lo que guarda `deduction_coefficient`. El porcentaje del 100 por 100 no está en el texto fijado del art. 3.1.a) y lo concreta el Manual de Renta 2025, tal como recoge la congelación del Planner.

4. **El tope del art. 3.2 es un límite por hijo multiplicado por el número de hijos con derecho, aplicado al total.** «200 euros por hijo» fija la cuantía por hijo, y el Manual de Renta 2025 confirma que el límite individual se multiplica por el número de hijos con derecho y se aplica a la deducción de todos ellos: de ahí `aggregate_limit = per_child_limit × children_generating_deduction`. El contador de hijos se acota en `0` porque es una precondición del llamador (entero mayor o igual que cero) y un tope negativo no tiene encaje legal.

5. **El tope del apartado 2 se aplica antes de la minoración del apartado 3.** El apartado 2 acota «la cantidad total a deducir» y el apartado 3 minora «las deducciones resultantes de la aplicación de los apartados anteriores», es decir, lo que ya ha pasado por el tope. La minoración es global —una sola vez para todos los hijos—, como dice el propio apartado («las deducciones […] se minorarán en el importe de las becas y ayudas»), y su importe se acota en `$0`: una beca negativa es un dato fuera de dominio y no puede aumentar la deducción.

6. **Suelo en `$0` en cada sumando y en la deducción final.** Toda deducción en cuota es una minoración y su importe nunca es negativo (ADR 003 §4.1, regla de las deducciones de la Oleada 2): un gasto negativo —la clase de entrada `negative_money` del ticket— aporta `$0` en lugar de restar del otro sumando, y el suelo se aplica a cada sumando por separado, no solo al resultado.

7. **El art. 3 no está sometido al límite de base imponible del art. 13.2.** El art. 13.2 enumera las deducciones cuya aplicación exige que la suma de las bases no supere 27.000 euros en tributación individual o 36.000 en conjunta y su lista —arts. 1, 2, 2 bis, 3 bis, 4, 5 y 6— no incluye el art. 3, que sí aparece en el art. 13.4. Por eso este *scope* recibe las bases solo como base de comparación de sus tramos y no tiene límite de renta ni regla base que retirar.

8. **La calificación del gasto y el derecho al mínimo por descendientes son hechos del llamador (ADR 003 §4.2).** Que los libros sean los editados para las enseñanzas del art. 3.2 de la Ley Orgánica 2/2006, que la actividad sea una de las cuatro letras del art. 3.1.b) —incluidos el requisito de municipio y de ausencia de oferta educativa de la letra 4.ª y el de línea no vinculada a actividad económica de la 3.ª—, que el descendiente esté escolarizado y que genere el mínimo por descendientes del art. 58 LIRPF (art. 3.4) y que el contribuyente conserve los justificantes del art. 3.5 no son importes ni umbrales de `sources/`: el *scope* recibe cada importe ya calificado y atribuido a este declarante, y el número de hijos que generan derecho ya depurado.

```catala
scope CastileLaManchaEducationExpensesDeduction:
  # Art. 3.2, párrafos de las letras a) y b): «la cantidad resultante de la suma de la base imponible
  # general y de la base imponible del ahorro menos el mínimo por descendientes». Es una base de
  # comparación, no una deducción, y el precepto no manda acotarla en cero: la suma conserva su
  # signo y una base negativa cae en el tramo inferior de su modalidad, que es el de cuantía máxima
  # (ADR 003 §4.1).
  definition income_after_descendants_allowance equals
    general_tax_base + savings_tax_base - descendants_allowance

  # Art. 3.2.a) y b): las seis tablas del precepto, con «hasta» como `<=` y el límite en el tramo
  # inferior (ADR 003 §1.1 y §1.2). «Entre 12.000,01 y 20.000,00 euros» es `<= $20,000.00` porque
  # `money` tiene dos decimales exactos y no hay importe entre 12.000,00 y 12.000,01. Por encima del
  # último tramo de cada rama la cuantía es `$0`: el apartado 2 no fija cuantía más allá de su último
  # tramo. Los tramos son excluyentes por construcción (una sola base, una sola modalidad y un solo
  # estatus de familia numerosa), así que la escalera es determinista y no necesita `label` ni
  # `exception`: no hay dos supuestos que puedan concurrir sobre esta definición (ADR 003 §4.3).
  definition per_child_limit equals
    if filing_mode = Joint then
      (if large_family_title then
         (if income_after_descendants_allowance <= $40,000.00 then $300.00 else $0)
       else if income_after_descendants_allowance <= $12,000.00 then $200.00
       else if income_after_descendants_allowance <= $20,000.00 then $100.00
       else if income_after_descendants_allowance <= $25,000.00 then $75.00
       else $0)
    else
      (if large_family_title then
         (if income_after_descendants_allowance <= $30,000.00 then $150.00 else $0)
       else if income_after_descendants_allowance <= $6,500.00 then $100.00
       else if income_after_descendants_allowance <= $10,000.00 then $75.00
       else if income_after_descendants_allowance <= $12,500.00 then $50.00
       else $0)

  # Art. 3.2, apartado 2 y Manual de Renta 2025: la cuantía es «por hijo», de modo que el tope que se
  # aplica a la deducción de todos los hijos es el límite por hijo multiplicado por el número de
  # hijos con derecho. El contador se acota en 0 porque es una precondición del llamador (entero
  # mayor o igual que cero). La cuantía por hijo es un número entero de euros, así que el producto no
  # tiene fracción de céntimo.
  definition aggregate_limit equals
    per_child_limit * (decimal of (Integer.max of (children_generating_deduction, 0)))

  # Art. 3.1.b): «el 15 por ciento de las cantidades satisfechas durante el período impositivo, por
  # cada una de las actividades que se relacionan a continuación». Es el único coeficiente del
  # artículo; el 100 por 100 de los libros del art. 3.1.a) entra en la suma sin producto (Manual de
  # Renta 2025, que concreta el porcentaje que la letra no fija).
  definition deduction_coefficient equals 15%

  # Art. 3.1.a), 3.1.b) y 3.4: el 100 por 100 de los libros más el 15 por 100 de las actividades de
  # las letras 1.ª a 4.ª de los hijos o descendientes con derecho al mínimo por descendientes. Los dos
  # sumandos se componen en `decimal` y se convierten a `money` una sola vez (ADR 003 §3.c.1 y
  # §3.d.1): el precepto describe una sola magnitud y encadenar dos productos sobre `money` la
  # apartaría del céntimo. El suelo en `$0` es por sumando, para que un gasto negativo —entrada fuera
  # de dominio, clase `negative_money` del ticket— no reste del otro (ADR 003 §4.1).
  definition gross_deduction equals
    $1.00
      * ((decimal of (Money.max of $0, textbook_amounts_paid))
         + (deduction_coefficient
            * (decimal of (Money.max of $0, educational_activity_amounts_paid))))

  # Art. 3.2 y 3.3: el apartado 2 acota «la cantidad total a deducir» y el apartado 3 minora las
  # deducciones «resultantes de la aplicación de los apartados anteriores», así que el tope se aplica
  # primero y la minoración después. Las becas y ayudas se minoran una sola vez para el conjunto de
  # los hijos —el apartado habla de «las deducciones»—, su importe se acota en `$0` porque una beca
  # negativa no puede aumentar la deducción, y el resultado se acota también en `$0` porque una
  # deducción en cuota nunca es negativa (ADR 003 §4.1).
  definition net_deduction equals
    Money.max of $0,
      ((Money.min of aggregate_limit, gross_deduction)
       - (Money.max of $0, scholarships_and_grants_received))

  # Art. 3: la deducción del artículo es la cantidad ya acotada por el apartado 2 y minorada por el
  # apartado 3.
  definition education_expenses_deduction equals net_deduction
```

## Artículo 3 bis. Deducción por gastos de guardería.

###### Artículo 3 bis. Deducción por gastos de guardería.

1\. Los contribuyentes podrán deducirse de la cuota íntegra autonómica el 30 por ciento de las cantidades satisfechas en el periodo impositivo por los gastos de custodia de hijas o hijos menores de 3 años en guarderías o centros de educación infantil, con un máximo de 500 euros por cada hija o hijo inscrito en dichas guarderías o centros.

Para la aplicación de la presente deducción solo se tendrán en cuenta aquellas hijas o aquellos hijos que den derecho a la aplicación del mínimo por descendientes en el artículo 58 de la Ley 35/2006, de 28 de noviembre.

De las cantidades satisfechas se deben minorar el importe de las becas o ayudas obtenidas de cualquier Administración Pública que cubran todos o parte de los gastos de custodia. Esta minoración se aplicará de forma individual para cada hija o hijo que se beneficie de las becas o ayudas.

A estos efectos se entenderán por gastos de custodia las cantidades satisfechas a guarderías y centros de educación infantil por la preinscripción y matrícula de dichos menores, la asistencia, en horario general y ampliado, y la alimentación, siempre que se hayan producido por meses completos y no tuvieran la consideración de rendimientos del trabajo en especie exentos por aplicación de lo dispuesto en las letras b) o d) del apartado 3 del artículo 42 de la Ley 35/2006, de 28 de noviembre.

2\. Cuando las hijas o los hijos que den derecho a la deducción convivan con más de un contribuyente, el importe de la deducción se prorrateará conforme al hecho de que aquellas o aquellos den derecho al mínimo por descendientes a más de un contribuyente.

3\. El límite de la misma, en el período impositivo en el que la hija o el hijo cumpla los 3 años de edad, será de 250 euros.

4\. A los efectos de aplicación de esta deducción, se entenderá como guardería o centro de educación infantil todo centro autorizado por la consejería competente en materia de educación que tenga por objeto la custodia o el primer ciclo de educación infantil, de niñas y niños menores de 3 años.

El límite de base imponible de la deducción no está en el art. 3 bis sino en el art. 13.2 de la misma
norma, que sí la enumera, y se transcribe también literalmente
(`sources/ccaa/2026/castilla_la_mancha/BOE-A-2014-1368.md:673`):

###### Artículo 13. Normas comunes para la aplicación de las deducciones establecidas en los artículos anteriores.

2\. La aplicación de las deducciones a que se refieren los artículos 1, 2, 2 bis, 3 bis, 4, 5 y 6 de esta ley sólo podrá realizarse por aquellos contribuyentes cuya base imponible, entendiendo como tal la suma de la base imponible general y la del ahorro, no sea superior a 27.000 euros en tributación individual o a 36.000 euros en tributación conjunta.

Decisiones de modelado del art. 3 bis que la letra de la ley no cierra y que se aplican aquí:

1. **El derecho a la deducción está sometido al límite de base imponible del art. 13.2 y se modela con `label` y `exception`, no con una condición negativa.** «No sea superior a 27.000 euros en tributación individual o a 36.000 euros en tributación conjunta» es `<=`: 27.000,00 y 36.000,00 exactos dan derecho a la deducción y un céntimo más lo retira (ADR 003 §1.1). La regla base del importe es `$0` y la concede la excepción del supuesto con derecho, encadenada con `exception` y sin ningún `not` (`AGENTS.md` §1.2). Las bases conservan su signo: la suma se compara tal cual y una base general negativa no se recorta (ADR 003 §4.1).

2. **Los gastos netos de becas se acotan en `$0`.** «De las cantidades satisfechas se deben minorar el importe de las becas o ayudas […] que cubran todos o parte de los gastos de custodia»: la minoración no puede dejar un gasto negativo, y una beca negativa es un dato fuera de dominio que no puede aumentar los gastos de custodia (ADR 003 §4.1).

3. **El tope es por hijo y por eso se agrega al número de hijos.** «Con un máximo de 500 euros por cada hija o hijo inscrito» y, para el hijo que cumple 3 años en el período, «el límite […] será de 250 euros» (art. 3 bis.3). El tope que se aplica a la deducción del conjunto es 500 × los hijos que no cumplen 3 años más 250 × los que sí, que es lo que guarda `aggregate_limit`. El número de hijos en la situación del apartado 3 es una precondición del llamador —no puede exceder los inscritos— y se acota en `0` porque un contador negativo no tiene encaje legal (ADR 003 §4.4).

4. **El prorrateo del apartado 2 se aplica al importe ya acotado, no a los gastos.** «El importe de la deducción se prorrateará conforme al hecho de que aquellas o aquellos den derecho al mínimo por descendientes a más de un contribuyente»: el tope del apartado 1 y del apartado 3 es el de la deducción de todos los contribuyentes con derecho y se reparte después. La fracción es `1 / taxpayers_sharing_deduction`, con el divisor blindado con `Integer.max of (…, 1)` (clase `zero_divisor` del ticket) y acotada en `[0, 1]`, porque es una fracción que prorratea (ADR 003 §3.e.2 y §4.4).

5. **El 30 por 100, el tope y el reparto van en una sola cadena y se convierten a `money` una vez.** El precepto describe una sola magnitud —el importe de la deducción que corresponde a este declarante—, así que el porcentaje, el tope agregado y la fracción de reparto se componen en `decimal` y el único redondeo es el de `deduction_before_limit` (ADR 003 §3.c.1 y §3.d.1).

6. **La calificación de los gastos y el derecho a la deducción son hechos del llamador (ADR 003 §4.2).** Que el centro sea una guardería o centro de educación infantil autorizado por la consejería competente (art. 3 bis.4), que la custodia sea de un hijo menor de 3 años que genere el mínimo por descendientes del art. 58 LIRPF, que los gastos correspondan a preinscripción, matrícula, asistencia en horario general o ampliado y alimentación por meses completos (y no a rendimientos del trabajo en especie exentos de las letras b) o d) del art. 42.3 LIRPF) y que los hijos convivan con más de un contribuyente con derecho no son importes de `sources/`: el *scope* recibe los gastos ya depurados, los contadores ya contrastados y la beca ya imputada a cada hijo, que el llamador prorratea o suma antes de entregar `childcare_scholarships_received`.

```catala
scope CastileLaManchaChildcareDeduction:
  # Art. 13.2: «sólo podrá realizarse por aquellos contribuyentes cuya base imponible, entendiendo
  # como tal la suma de la base imponible general y la del ahorro, no sea superior a 27.000 euros en
  # tributación individual o a 36.000 euros en tributación conjunta». «No sea superior» es `<=`
  # (ADR 003 §1.1): el umbral exacto da derecho a la deducción y un céntimo más lo retira. La suma se
  # compara con su signo: una base general negativa no se recorta (ADR 003 §4.1).
  definition income_limit_met equals
    if filing_mode = Joint
    then (general_tax_base + savings_tax_base) <= $36,000.00
    else (general_tax_base + savings_tax_base) <= $27,000.00

  # Art. 3 bis.1: «De las cantidades satisfechas se deben minorar el importe de las becas o ayudas
  # obtenidas de cualquier Administración Pública que cubran todos o parte de los gastos de
  # custodia». La beca se acota en `$0` para que un dato fuera de dominio no aumente los gastos y el
  # gasto neto se acota también en `$0`, porque la minoración no puede volverlo negativo
  # (ADR 003 §4.1).
  definition net_expenses equals
    Money.max of $0,
      (childcare_expenses_paid - (Money.max of $0, childcare_scholarships_received))

  # Art. 3 bis.1: «con un máximo de 500 euros por cada hija o hijo inscrito en dichas guarderías o
  # centros».
  definition per_child_limit equals $500.00

  # Art. 3 bis.1 y 3 bis.3: el tope de la deducción de todos los hijos es 500 euros por cada hijo
  # inscrito que no cumpla 3 años en el período más 250 euros por cada uno de los que sí los cumple
  # («el límite de la misma […] será de 250 euros»). Los dos contadores son precondiciones del
  # llamador y se acotan en 0; las cuantías son enteras en euros, así que los productos no tienen
  # fracción de céntimo.
  definition aggregate_limit equals
    per_child_limit
      * (decimal of (Integer.max of ((children_in_childcare - children_reaching_three_years), 0)))
    + $250.00 * (decimal of (Integer.max of (children_reaching_three_years, 0)))

  # Art. 3 bis.2: «el importe de la deducción se prorrateará conforme al hecho de que aquellas o
  # aquellos den derecho al mínimo por descendientes a más de un contribuyente». El divisor se blinda
  # con `Integer.max of (…, 1)` —clase `zero_divisor` del ticket— y la fracción se acota en `[0, 1]`
  # porque es un porcentaje que prorratea (ADR 003 §3.e.2 y §4.4).
  definition sharing_share equals
    Decimal.min of 1.00,
      (Decimal.max of 0.00,
        (1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))))

  # Art. 3 bis.1: «el 30 por ciento de las cantidades satisfechas en el periodo impositivo por los
  # gastos de custodia».
  definition deduction_coefficient equals 30%

  # Art. 3 bis.1, 3 bis.2 y 3 bis.3: el 30 por 100 de los gastos netos de becas, acotado por el tope
  # agregado de los apartados 1 y 3 y repartido entre los contribuyentes con derecho del apartado 2.
  # Los tres factores se componen en `decimal` y se convierten a `money` una sola vez, con el único
  # redondeo del importe legal (ADR 003 §3.c.1 y §3.d.1). El tope se aplica al importe de todos los
  # contribuyentes y antes del reparto, que es el orden del precepto.
  definition deduction_before_limit equals
    $1.00
      * ((Decimal.min of (decimal of aggregate_limit),
                          (deduction_coefficient * (decimal of net_expenses)))
         * sharing_share)

  # Art. 13.2: por encima de 27.000 euros en tributación individual o de 36.000 en conjunta no hay
  # derecho a la deducción. Es la regla base del importe; se encadena como excepción de la regla con
  # derecho y no se silencia con una condición negativa (AGENTS.md §1.2).
  label no_right_to_childcare_deduction_art_13_2
  definition childcare_deduction equals $0

  # Art. 3 bis.1 a 3 bis.3 con el límite de base imponible del art. 13.2: la deducción es el importe
  # ya acotado y repartido, que no puede ser negativo porque los gastos netos, el tope agregado y la
  # fracción de reparto lo son (ADR 003 §4.1).
  label childcare_deduction_art_3_bis
  exception no_right_to_childcare_deduction_art_13_2
  definition childcare_deduction
  under condition income_limit_met
  consequence equals deduction_before_limit
```
