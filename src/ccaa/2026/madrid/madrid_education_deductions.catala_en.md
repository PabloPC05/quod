> Module Madrid_education_deductions

# W2-M-11 — Deducción por gastos educativos y por cuidado de hijos menores de tres años, mayores dependientes y personas con discapacidad (arts. 11 y 11 bis)

Texto literal copiado sin modificar de `sources/ccaa/2026/madrid/BOCM-m-2010-90068.md`
(`BOCM-m-2010-90068`, commit `3541f55f01fc55603cde3709eb2757139a51af09`, fijado en
`sources/MANIFEST.json`): Decreto Legislativo 1/2010, de 21 de octubre, del Consejo de Gobierno, por
el que se aprueba el Texto Refundido de las Disposiciones Legales de la Comunidad de Madrid en
materia de tributos cedidos por el Estado. Se copia la redacción vigente en 2026 y se omiten las
notas `<small>` de consolidación (historial de reformas), que no forman parte del texto articulado.
La última modificación de los dos artículos es la del art. único. 13 (art. 11) y del art. único. 14
(art. 11 bis) de la Ley 13/2023, de 15 de diciembre, y el fichero no contiene texto posterior en el
cuerpo (`sources/README.md`).

Los dos *scope* del módulo son la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/madrid.json`, ticket `W2-M-11`, huella
`24d3820ff8840273a66c6517a939a0ee4980b7445941d919a106c3ae866b3fd5`) y se reproducen aquí sin
cambios:

```catala-metadata
declaration structure MadridStudentEducationExpenses:
  data schooling_and_languages_amount content money
  data school_uniform_amount content money
  data first_cycle_infant_education content boolean
  data grants_covering_expenses content money
  data taxpayers_sharing_deduction content integer

declaration scope MadridEducationExpensesDeduction:
  # Art. 11: 15 % de los gastos de escolaridad y de enseñanza de idiomas y 5 %
  # del vestuario escolar, con los límites de 412,40, 927,90 y 1.031 euros por
  # cada hijo o descendiente.
  input students content list of MadridStudentEducationExpenses
  input articles_10_to_13_bis_income_limit_met content boolean
  internal amount_per_student content list of decimal
  output education_expenses_deduction content money

declaration scope MadridHouseholdEmployeeContributionsDeduction:
  # Art. 11 bis: 25 % de las cuotas ingresadas del Sistema Especial de
  # Empleados de Hogar (40 % si el contribuyente es titular de una familia
  # numerosa), con los límites de 463,95 y 618,60 euros anuales.
  input household_employee_contributions content money
  input large_family_titleholder content boolean
  input articles_10_to_13_bis_income_limit_met content boolean
  internal deduction_amount content decimal
  output household_employee_contributions_deduction content money
```

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **Base de deducción por hijo y minoración por becas (art. 11.2).** La base es la suma de los tres
   conceptos —escolaridad, vestuario de uso exclusivo escolar y enseñanza de idiomas— minorada en las
   becas y ayudas «que cubran todos o parte de los gastos citados». Los tres conceptos y la beca
   entran por hijo en `MadridStudentEducationExpenses` y la minoración se aplica antes de los
   porcentajes. Si la minoración deja la base en cero o negativa, la deducción de ese hijo es cero: el
   precepto habla de una base de deducción, no de un importe que conserve el signo, así que la base se
   acota en cero con `Decimal.max of 0.00, (…)` (ADR 003 §4.1; nota del Planner en
   `docs/wave2_backlog/madrid.json`).
2. **Orden de la minoración: primero la escolaridad y los idiomas, después el vestuario.** Ni el
   art. 11.2 ni el Manual práctico de Renta 2025 de la AEAT (Parte 2, «Por gastos educativos»,
   Comunidad de Madrid) fijan cómo se reparte la beca entre los dos grupos de gastos, que llevan
   porcentajes distintos; el Manual se limita a reproducir la regla del precepto («la base de deducción
   se minorará en el importe de las becas y ayudas obtenidas de la Comunidad de Madrid o de cualquier
   otra Administración Pública que cubran todos o parte de los gastos citados») sin orden de
   imputación. Quod imputa la beca al bloque que se deduce al 15 % —escolaridad e idiomas— y solo el
   exceso al vestuario, por dos razones: las becas y ayudas educativas se conceden para cubrir la
   escolarización, que es el primero de los conceptos que cita el apartado, y así la base reducida
   sigue siendo la del precepto —la suma de los dos bloques menos las becas— sin introducir ningún
   coeficiente de reparto que la norma no prevé. La lectura alternativa —reparto proporcional entre
   los dos bloques— queda como duda abierta en el cierre del ticket.
3. **Primer ciclo de Educación Infantil (art. 11.2, párrafo segundo).** Para el hijo escolarizado en el
   primer ciclo la base «estará constituida exclusivamente por las cantidades satisfechas por el
   concepto de escolaridad que no se abonen mediante precios públicos ni mediante precios privados
   autorizados por la Administración». El *scope* ignora el vestuario de ese hijo y el llamador declara
   en `schooling_and_languages_amount` solo la escolaridad que cumple el requisito: ni la enseñanza de
   idiomas ni el vestuario forman parte de la base del primer ciclo. Es una precondición documentada
   del llamador (ADR 003 §4.4), no un cálculo que el módulo pueda reconstruir.
4. **Topes del art. 11.4, elegidos por hijo (nota del Planner: «los tres topes conviven»).** 412,40
   euros por defecto; 927,90 euros cuando el contribuyente tiene derecho a practicar la deducción por
   gastos de escolaridad —el Manual precisa que basta con tener derecho «además de por los gastos del
   párrafo anterior o exclusivamente, por gastos de escolaridad»—; y 1.031 euros para el hijo que curse
   el primer ciclo de Educación Infantil, que sustituye a los dos anteriores («el límite al que se
   refiere el párrafo anterior será de 1.031 euros»). El tope se aplica por hijo, antes del prorrateo
   del art. 11.5, y se compara en `decimal` sobre la propia cadena para no romper el redondeo único
   (ADR 003 §3.d.1); los tres importes son cotas legales en euros con dos decimales, así que la
   comparación es exacta.
   El campo `schooling_and_languages_amount` funde la escolaridad y la enseñanza de idiomas, que el
   art. 11.3.a) grava con el mismo 15 % pero que el art. 11.4 no trata igual: el aumento a 927,90
   exige «derecho a practicar deducción por gastos de escolaridad», no por idiomas. Con la spec
   congelada la única señal disponible es que el agregado quede positivo, de modo que un hijo con
   gastos solo de idiomas recibe el tope de 927,90 y no el de 412,40. Se deja como duda abierta en el
   cierre; separarlo exige partir el campo en dos, que es una decisión del Planner.
5. **Un solo redondeo (ADR 003 §3.c.1 y §3.d.1).** La base, los dos porcentajes, el tope y el prorrateo
   se componen en `decimal`; la lista `amount_per_student` —`decimal`, como fija la spec congelada— se
   suma con `Decimal.sum` en `decimal` y la conversión a `money` se hace **una sola vez** con
   `$1.00 * …`. Con tres hijos de 33,33 euros de vestuario el redondeo por hijo daría 1,67 × 3 = 5,01
   euros y la cadena de un solo redondeo da 5,00 (test `Test_Art11_Single_Rounding_Of_The_List`).
6. **Prorrateo del art. 11.5 y divisor protegido.** «Cuando un hijo o descendiente conviva con ambos
   padres o ascendientes el importe de la deducción se prorrateará por partes iguales en la declaración
   de cada uno de ellos, en caso de que optaran por tributación individual»:
   `taxpayers_sharing_deduction` es el número de contribuyentes entre los que se reparte la deducción
   de ese hijo (1 si tributa un solo progenitor o la tributación es conjunta, 2 cuando convive con
   ambos y tributan individualmente). El reparto se hace dividiendo la cadena en `decimal` y el
   divisor se acota con `Integer.max of (…, 1)`: un 0 o un negativo están fuera de contrato y no
   pueden dividir por cero (ADR 003 §4.4).
7. **El límite de base imponible del art. 18.2 llega resuelto.** El apartado 2 somete las deducciones
   de los arts. 10, 10 bis, 10 ter, 11, 11 bis, 13 y 13 bis a que «la base imponible … junto con la
   correspondiente al resto de miembros de su unidad familiar, no supere la cantidad en euros
   resultante de multiplicar por 30.930 el número de miembros de dicha unidad familiar». Esa base se
   forma fuera de estos dos artículos y entra como `articles_10_to_13_bis_income_limit_met` de
   `Madrid_deduction_limits.MadridDeductionsIncomeLimits` (ticket W2-M-17); el módulo no la
   recalcula (ADR 003 §4.2).
8. **Ninguna condición negativa (AGENTS.md §1.2).** Cada *scope* tiene una regla general —«sin el
   límite del art. 18.2 no hay deducción»— y una sola excepción que computa cuando el límite se
   cumple. Los requisitos son acumulativos y no hay dos supuestos legales que puedan concurrir sobre
   la misma salida, así que no hace falta ningún `not` que esquive un `Conflict`.
9. **Deducción en cuota nunca negativa (ADR 003 §4.1).** Las dos salidas se acotan en `$0` con
   `Money.max of $0, (…)`: una beca superior a los gastos o unas cuotas ingresadas negativas son datos
   fuera de dominio del llamador y no pueden producir una minoración mayor que cero.
10. **Art. 11 bis.1: el 25 % y el 40 % son alternativas, no sumandos.** «En el caso de contribuyentes
    que sean titulares de una familia numerosa la deducción será del 40 por ciento de las cuotas
    ingresadas, con el límite de deducción de 618,60 euros anuales»: la condición de titular de
    familia numerosa elige a la vez el porcentaje y el tope, y el precepto no permite escoger el par
    más favorable cuando es más baja la cuantía del 25 %.
11. **Art. 11 bis.2 a 11 bis.4: los requisitos de hecho son del llamador.** La deducción alcanza solo
    a las cotizaciones de los meses en que concurra alguna de las circunstancias de las letras a) a d)
    del apartado 2; el reparto mensual lo aporta el llamador ya resuelto y `household_employee_contributions`
    son las cuotas ingresadas de esos meses (ADR 003 §2.3). Los requisitos del apartado 3 —convivencia
    de más de 183 días, rentas anuales no superiores a 8.000 euros— y del apartado 4 —alta como
    empleador titular de un hogar familiar, 40 horas mensuales de servicios, 183 días de alta del
    contribuyente y de los progenitores y prestaciones o rentas del apartado 4.c)— son datos de hecho
    que `sources/` no contiene y que el *scope* no reconstruye (ADR 003 §4.2).
12. **No se modela la justificación documental del art. 18.4.d).** La exigencia de estar en posesión
    «de los correspondientes justificantes acreditativos del pago de los conceptos objeto de deducción»
    es un requisito de justificación del expediente del contribuyente, no un dato que module el
    importe.

## Artículo 11. Deducción por gastos educativos.

1\. Los contribuyentes podrán deducir los porcentajes que se indican en el apartado 3 de los gastos educativos a que se refiere el apartado siguiente, originados durante el período impositivo por los hijos o descendientes por los que tengan derecho al mínimo por descendientes regulado en el artículo 58 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas, y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de No Residentes y sobre el Patrimonio.

2\. La base de deducción estará constituida por las cantidades satisfechas por los conceptos de escolaridad y adquisición de vestuario de uso exclusivo escolar de los hijos o descendientes durante las etapas correspondientes a la Educación Infantil, la Educación Básica Obligatoria y la Formación Profesional Básica, a que se refieren los artículos 3.3, 3.10, 4 y 14.1 de la Ley Orgánica 2/2006, de 3 de mayo, de Educación, así como por la enseñanza de idiomas, tanto si esta se imparte como actividad extraescolar como si tiene el carácter de educación de régimen especial. En el caso de hijos o descendientes que estén escolarizados en el primer ciclo de Educación Infantil a que se refiere el artículo 14.1 de la Ley Orgánica 2/2006, de 3 de mayo, de Educación, la base de deducción estará constituida exclusivamente por las cantidades satisfechas por el concepto de escolaridad que no se abonen mediante precios públicos ni mediante precios privados autorizados por la Administración.

La base de deducción se minorará en el importe de las becas y ayudas obtenidas de la Comunidad de Madrid o de cualquier otra Administración Pública que cubran todos o parte de los gastos citados.

3\. Los porcentajes de deducción aplicables serán los siguientes:

a) El 15 por ciento de los gastos de escolaridad y de enseñanza de idiomas.

b) El 5 por ciento de los gastos de adquisición de vestuario de uso exclusivo escolar.

4\. La cantidad a deducir no excederá de 412,40 euros por cada uno de los hijos o descendientes que generen el derecho a la deducción. En el caso de que el contribuyente tuviese derecho a practicar deducción por gastos de escolaridad, el límite anterior se elevará a 927,90 euros por cada uno de los hijos o descendientes.

En el caso de hijos o descendientes que cursen durante el ejercicio estudios del primer ciclo de Educación Infantil el límite al que se refiere el párrafo anterior será de 1.031 euros por cada uno de ellos.

5\. Solo tendrán derecho a practicar la deducción los padres o ascendientes que convivan con sus hijos o descendientes escolarizados. Cuando un hijo o descendiente conviva con ambos padres o ascendientes, el importe de la deducción se prorrateará por partes iguales en la declaración de cada uno de ellos, en caso de que optaran por tributación individual.

El precepto fija dos grupos de porcentajes —el 15 por ciento de la escolaridad y de la enseñanza de
idiomas y el 5 por ciento del vestuario de uso exclusivo escolar (apartado 3)—, una base común que se
minora en las becas y ayudas (apartado 2), tres topes por hijo (apartado 4) y un prorrateo por partes
iguales entre los progenitores (apartado 5). El requisito de convivencia del apartado 5 y la condición
de que el hijo genere derecho al mínimo por descendientes del art. 58 LIRPF son datos del llamador: la
lista `students` solo lleva los hijos por los que el contribuyente tiene derecho a la deducción y con
los que convive. El límite de base imponible es el del art. 18.2 (nota 7) y la justificación
documental del art. 18.4.d) no se modela (nota 12).

```catala
scope MadridEducationExpensesDeduction:
  # Art. 11.2, párrafos primero y segundo, y art. 11.3: la base de cada hijo es la suma de
  # escolaridad, idiomas y vestuario, minorada en las becas y ayudas; el 15 % se aplica a la
  # escolaridad y a la enseñanza de idiomas y el 5 % al vestuario. Toda la cadena —base, porcentajes,
  # tope y prorrateo— se lleva en `decimal`; la conversión a `money` se hace una sola vez, sobre la
  # suma de la lista (ADR 003 §3.d.1, nota 5).
  definition amount_per_student equals
    map each student among students to
      (let schooling_amount equals decimal of student.schooling_and_languages_amount in
       let uniform_amount equals decimal of student.school_uniform_amount in
       let grants_amount equals decimal of student.grants_covering_expenses in
       # «La base de deducción se minorará en el importe de las becas y ayudas obtenidas de la
       # Comunidad de Madrid o de cualquier otra Administración Pública que cubran todos o parte de
       # los gastos citados»: la beca se imputa primero a la escolaridad y a los idiomas y solo el
       # exceso al vestuario (nota 2). La base es una base de deducción y no conserva el signo, así
       # que se acota en cero (ADR 003 §4.1, nota 1).
       let schooling_base equals
         Decimal.max of 0.00, (schooling_amount - grants_amount) in
       # Art. 11.2, párrafo segundo: en el primer ciclo de Educación Infantil la base es
       # «exclusivamente» la escolaridad, de modo que el vestuario no entra (nota 3).
       let uniform_base equals
         (if student.first_cycle_infant_education then 0.00
          else Decimal.max of 0.00,
            (uniform_amount
             - (Decimal.max of 0.00,
                (grants_amount - (Decimal.max of 0.00, schooling_amount))))) in
       # Art. 11.3: «a) El 15 por ciento de los gastos de escolaridad y de enseñanza de idiomas. b) El
       # 5 por ciento de los gastos de adquisición de vestuario de uso exclusivo escolar».
       let percentage_amount equals (15% * schooling_base) + (5% * uniform_base) in
       # Art. 11.4: los tres topes se eligen por hijo y el del primer ciclo de Educación Infantil
       # sustituye a los otros dos (nota 4).
       let per_student_limit equals
         (if student.first_cycle_infant_education then 1031.00
          else if schooling_base > 0.00 then 927.90
          else 412.40) in
       # Art. 11.5: «el importe de la deducción se prorrateará por partes iguales en la declaración de
       # cada uno de ellos»; el divisor se protege con `Integer.max of (…, 1)` (nota 6).
       (Decimal.min of per_student_limit, percentage_amount)
         / (decimal of (Integer.max of (student.taxpayers_sharing_deduction, 1))))

  # Regla general del art. 11: sin el límite de base imponible del art. 18.2 no hay deducción.
  label no_right_to_education_expenses_deduction_art_11
  definition education_expenses_deduction equals $0

  # Art. 11.1 a 11.5 con el límite del art. 18.2, párrafo segundo (notas 7 y 8): la deducción es la
  # suma de las cuantías de los hijos con derecho, con un solo redondeo al céntimo (ADR 003 §3.d.1).
  # La lista vacía —ningún hijo que genere derecho— da $0.00 sin regla aparte.
  label education_expenses_deduction_art_11
  exception no_right_to_education_expenses_deduction_art_11
  definition education_expenses_deduction
  under condition articles_10_to_13_bis_income_limit_met
  # Una deducción en cuota no puede ser negativa (ADR 003 §4.1, nota 9).
  consequence equals
    Money.max of $0, ($1.00 * (Decimal.sum of amount_per_student))
```

## Artículo 11 bis. Deducción por cuidado de hijos menores de tres años, mayores dependientes y personas con discapacidad.

1\. Los contribuyentes que tengan contratada a una persona por la que se efectúen cotizaciones por el Sistema Especial de Empleados de Hogar del Régimen General de la Seguridad Social podrán deducir, en las condiciones establecidas en el presente artículo, el 25 por ciento de las cuotas ingresadas por tales cotizaciones, con el límite de deducción de 463,95 euros anuales.

En el caso de contribuyentes que sean titulares de una familia numerosa la deducción será del 40 por ciento de las cuotas ingresadas, con el límite de deducción de 618,60 euros anuales.

2\. La deducción resultará aplicable por las cotizaciones correspondientes a los meses del periodo impositivo en los que concurra alguna de las circunstancias siguientes:

a) Que el contribuyente tenga, al menos, un hijo menor de 3 años por el que se aplique el mínimo por descendientes.

b) Que el contribuyente conviva con un ascendiente, descendiente, colateral por consanguinidad de segundo grado, o cónyuge, en todos los casos mayores de 65 años, que tenga reconocido alguno de los grados de dependencia de los previstos en el artículo 26 de la Ley 39/2006, de 14 de diciembre, de Promoción de la Autonomía Personal y Atención a las personas en situación de dependencia.

c) Que el contribuyente conviva con un ascendiente, descendiente, colateral por consanguinidad de segundo grado, o cónyuge que tenga reconocido un grado de discapacidad igual o superior al 33 por ciento.

A los efectos de lo dispuesto en esta letra, se considerará acreditado un grado de discapacidad igual o superior al 33 por ciento en el caso de los pensionistas de la Seguridad Social que tengan reconocida una pensión de incapacidad permanente total, absoluta o gran invalidez y en el caso de los pensionistas de clases pasivas que tengan reconocida una pensión de jubilación o retiro por incapacidad permanente para el servicio o inutilidad. Igualmente, se considerará acreditado un grado de discapacidad igual o superior al 65 por ciento, cuando se trate de personas cuya incapacidad sea declarada judicialmente, aunque no alcance dicho grado.

d) Que el contribuyente tenga reconocido alguno de los grados de dependencia o de discapacidad de los referidos en las letras b) y c) anteriores.

3\. A efectos de lo dispuesto en las letras b) y c) del apartado 2, solo se tendrán en consideración los ascendientes y descendientes por los que el contribuyente tenga derecho a la aplicación del mínimo por ascendientes y descendientes, así como el cónyuge y los colaterales hasta el segundo grado de parentesco por consanguinidad que convivan con el contribuyente durante más de 183 días del periodo impositivo y no tengan rentas anuales, excluidas las exentas, superiores a 8.000 euros.

4\. Para la aplicación de la deducción regulada en este artículo deben cumplirse los siguientes requisitos:

a) El contribuyente debe estar en situación de alta en la Seguridad Social como empleador titular de un hogar familiar, tener contratada y cotizar por una o varias personas por el Sistema Especial de Empleados de Hogar del Régimen General de la Seguridad Social durante el periodo en que se pretenda aplicar la deducción.

Asimismo, será necesario que la persona o personas contratadas presten servicios para el titular del hogar familiar durante, al menos, 40 horas mensuales.

b) En el caso de aplicarse la deducción por concurrir la circunstancia indicada en la letra a) del apartado 2 de este artículo, el contribuyente empleador y, en su caso, el otro progenitor del hijo menor de 3 años por el que se apliquen el mínimo por descendientes, deben realizar una actividad por cuenta propia o ajena por la que estén dados de alta en el régimen correspondiente de la Seguridad Social o mutualidad, al menos, durante 183 días dentro del periodo impositivo.

En caso de que el contribuyente tenga hijos menores de 3 años con diferentes progenitores, podrá aplicarse la deducción cuando se cumpla el requisito indicado en el párrafo anterior respecto de cualquiera de ellos.

c) En el caso de aplicarse la deducción por concurrir las circunstancias indicadas en las letras b) y c) del apartado 2 de este artículo, el contribuyente empleador debe encontrarse en alguna de las siguientes situaciones:

1.º Realizar una actividad por cuenta propia o ajena por la que esté dado de alta en el régimen correspondiente de la Seguridad Social o mutualidad, al menos, durante 183 días dentro del periodo impositivo.

2.º Percibir prestaciones contributivas y asistenciales del sistema de protección del desempleo, pensiones abonadas por el Régimen General y los Regímenes especiales de la Seguridad Social o por el Régimen de Clases Pasivas del Estado, o prestaciones análogas a las anteriores reconocidas a los profesionales no integrados en el régimen especial de la Seguridad Social de los trabajadores por cuenta propia o autónomos por las mutualidades de previsión social que actúen como alternativas al régimen especial de la Seguridad Social mencionado, siempre que se trate de prestaciones por situaciones idénticas a las previstas para la correspondiente pensión de la Seguridad Social.

No será exigible lo contenido en esta letra en caso de aplicarse la deducción por la circunstancia indicada en la letra d) del apartado 2.

El apartado 1 fija los dos pares de porcentaje y tope —el 25 por ciento con 463,95 euros anuales y el
40 por ciento con 618,60 euros anuales para el titular de una familia numerosa—, que son alternativas
y no sumandos (nota 10). Los apartados 2 a 4 determinan a qué cotizaciones alcanza la deducción y con
qué requisitos; el *scope* recibe ya resueltas las cuotas de los meses que cumplen alguna de las
circunstancias de las letras a) a d) y no reconstruye el resto (nota 11). El límite de base imponible
es el del art. 18.2 (nota 7).

```catala
scope MadridHouseholdEmployeeContributionsDeduction:
  # Art. 11 bis.1, párrafos primero y segundo: «el 25 por ciento de las cuotas ingresadas por tales
  # cotizaciones» y, para el titular de una familia numerosa, «la deducción será del 40 por ciento de
  # las cuotas ingresadas». El producto se queda en `decimal` hasta la única conversión a `money` de
  # la salida (ADR 003 §3.c.1 y §3.d.1); la condición elige a la vez el porcentaje y el tope, que son
  # alternativas (nota 10).
  definition deduction_amount equals
    (if large_family_titleholder then 40% else 25%)
      * decimal of household_employee_contributions

  # Regla general del art. 11 bis: sin el límite de base imponible del art. 18.2 no hay deducción.
  label no_right_to_household_employee_contributions_deduction_art_11_bis
  definition household_employee_contributions_deduction equals $0

  # Art. 11 bis.1 con el límite del art. 18.2, párrafo segundo (notas 7 y 8).
  label household_employee_contributions_deduction_art_11_bis
  exception no_right_to_household_employee_contributions_deduction_art_11_bis
  definition household_employee_contributions_deduction
  under condition articles_10_to_13_bis_income_limit_met
  # «con el límite de deducción de 463,95 euros anuales» y «con el límite de deducción de 618,60
  # euros anuales»: el tope se aplica con `Money.min` sobre el importe ya expresado en euros con dos
  # decimales (ADR 003 §3.b), y una deducción en cuota nunca es negativa (ADR 003 §4.1, nota 9).
  consequence equals
    Money.max of $0,
      (Money.min of (if large_family_titleholder then $618.60 else $463.95),
        ($1.00 * deduction_amount))
```
