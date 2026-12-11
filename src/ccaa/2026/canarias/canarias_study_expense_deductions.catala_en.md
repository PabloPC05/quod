> Module Canarias_study_expense_deductions
> Using Fiscal_types

# W2-CA-14 — Deducciones por gastos de estudios de educación superior y por gastos de estudios no superiores

Texto literal copiado sin modificar de `sources/ccaa/2026/canarias/BOC-j-2009-90008.md`
(`BOC-j-2009-90008`, commit `7951aeec6dd13c96af46133e271ba20e790e01e2`, fijado en
`sources/MANIFEST.json`): Decreto Legislativo 1/2009, de 21 de abril, por el que se aprueba el Texto
Refundido de las disposiciones legales vigentes dictadas por la Comunidad Autónoma de Canarias en
materia de tributos cedidos. Se copian las líneas 227 a 269 (art. 7) y 271 a 291 (art. 7 bis), que
son el cuerpo vigente en 2026. Las once notas `<small>` de consolidación se transcriben como viñetas
—`>` al principio de línea es una directiva de Catala y no se puede reproducir tal cual—, conforme a
`sources/README.md`: son historial de reformas y no forman parte del texto articulado. El fichero
fijado no contiene redacción con efectos 1 de enero de 2027 (`AGENTS.md` §5.10).

Los dos *scope* del módulo son la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/canarias.json`, ticket `W2-CA-14`, huella
`a365a524175d0b06157e2a429cd361c0e1541ab283fa8c72b91814714921abc9`) y se reproducen aquí sin
cambios:

```catala-metadata
declaration structure CanariasHigherEducationStudent:
  # Art. 7.1.a): «cuando cursen los estudios de educación superior fuera de la isla en la que
  # se encuentre la residencia habitual de la contribuyente»; art. 7.1.b): cuando los cursen
  # en la misma isla trasladando su domicilio a una vivienda arrendada, colegio mayor o
  # residencia de estudiantes.
  data studies_outside_residence_island content boolean
  data moved_domicile_within_the_island content boolean
  # Art. 7.3.a) y b): «los estudios no abarquen un curso académico completo o un mínimo de 30
  # créditos» y «en la isla de residencia del contribuyente exista oferta educativa pública
  # ... para la realización de los estudios que determinen el traslado».
  data full_course_or_minimum_30_credits content boolean
  data public_offering_on_residence_island content boolean
  # Art. 7.3.d): rentas del descendiente no superiores a 8.000 euros, entendidas como la base
  # imponible general y del ahorro.
  data student_income content money
  # Art. 7.1 y Manual de Renta 2025: descendiente o adoptado soltero, menor de 25 años a la
  # fecha de devengo y que dependa económicamente del contribuyente.
  data completed_age content integer
  data single content boolean
  data economically_dependent content boolean
  # Art. 7.4: «la deducción se prorrateará entre ellos» los contribuyentes con derecho.
  data taxpayers_sharing_deduction content integer

declaration structure CanariasSchoolExpense:
  # Art. 7 bis.1: libros de texto y material didáctico, transporte, uniforme y comedores
  # escolares de los descendientes escolarizados que dan derecho al mínimo por
  # descendientes.
  data deductible_expenses content money
  # Art. 7 bis.2: la deducción «y el límite de la deducción» se prorratean por partes iguales.
  data taxpayers_sharing_deduction content integer

declaration scope CanariasHigherEducationDeduction:
  # Art. 7.1: 1.800 euros con carácter general en el supuesto de la letra a) y 900 euros en
  # el de la letra b); art. 7.2: la cuantía de la letra a) es de 1.920 euros para los
  # contribuyentes cuya base liquidable sea inferior a 37.062 euros.
  input students content list of CanariasHigherEducationStudent
  # Art. 7.2: la base liquidable que se compara con 37.062 euros es la suma de la base
  # liquidable general y la del ahorro de la declaración (en conjunta, la de la unidad
  # familiar); el umbral se compara con `<`, de modo que 37.062,00 exactos no dan la cuantía
  # de 1.920 euros (ADR 006 §6).
  input taxpayer_taxable_base content money
  # Art. 7.3.c): renta del contribuyente no superior a 46.455 euros (61.770 en conjunta).
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 7.2: «tendrán como límite el 40 % de la cuota íntegra autonómica».
  input regional_gross_tax content money
  internal income_limit_met content boolean
  internal student_deductions content list of decimal
  internal study_deduction_before_limit content decimal
  internal quota_limit content money
  output higher_education_deduction content money

declaration scope CanariasNonHigherEducationDeduction:
  # Art. 7 bis.1: el 100 por 100 de las cantidades satisfechas, con el límite de 133 euros
  # por el primer descendiente o adoptado y 66 euros adicionales por cada uno de los
  # restantes.
  input school_expenses content list of CanariasSchoolExpense
  # Art. 7 bis.1, párrafo segundo: renta no superior a 46.455 euros (61.770 en conjunta).
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal entitled_descendants_count content integer
  internal taxpayers_sharing_limit content integer
  internal deduction_limit content decimal
  internal school_expense_deduction content decimal
  output non_higher_education_deduction content money
```

Decisiones de modelado que la letra de los artículos no cierra y que se aplican aquí:

1. **La letra a) y la letra b) del art. 7.1 son hipótesis excluyentes y se ordenan, no se niegan.** La
   letra a) exige cursar los estudios «fuera de la isla en la que se encuentre la residencia habitual»
   y la letra b) cursarlos «en la misma isla» trasladando el domicilio; una misma persona no puede
   estar en las dos. El módulo las encadena —primero la a), después la b)— en lugar de escribir la
   exclusión con un `not` sobre una de las dos condiciones, que es lo que `AGENTS.md` §1.2 prohíbe
   cuando sirve para silenciar un conflicto.

2. **Los requisitos de las letras a) y b) del art. 7.3 solo alcanzan a la letra a) del art. 7.1.** El
   último párrafo del apartado 3 dice que «la deducción prevista en la letra b) del apartado 1
   anterior no se aplicará cuando concurran los supuestos previstos en las citadas letras c) y d)», de
   modo que `full_course_or_minimum_30_credits` y `public_offering_on_residence_island` gobiernan solo la
   cuantía de 1.800/1.920 euros, mientras que los límites de renta de las letras c) y d) valen para las
   dos cuantías. La única negación del módulo —`not (s.public_offering_on_residence_island)`— va dentro
   de la definición de la cuantía, porque la letra b) del apartado 3 describe el supuesto en que
   *existe* oferta educativa pública y la deduce del derecho; no es un `not` en un `under condition`.

3. **La cuantía incrementada de 1.920 euros se compara con `<` sobre la base liquidable ya agregada.**
   «para los contribuyentes cuya base liquidable sea inferior a 37.062 euros» es `completed_base <
   $37,062.00` (ADR 006 §6): los 37.062,00 euros exactos no dan la cuantía incrementada y sí los
   37.061,99. La base que llega es la suma de la base liquidable general y de la del ahorro de la
   declaración —en conjunta, la de la unidad familiar—, tal como fija ADR 006 §6 y recuerda el
   comentario de la spec congelada; el *scope* no la recompone.

4. **Los límites de renta del art. 7.3.c) y del art. 7 bis.1, párrafo segundo, son `<=` y dependen de la
   modalidad.** «por importe superior a 46.455 euros; en el supuesto de tributación conjunta, cuando la
   unidad familiar haya obtenido rentas por importe superior a 61.770 euros» retira el derecho *por
   encima* del umbral, así que 46.455,00 euros exactos en individual y 61.770,00 en conjunta lo
   conservan y el céntimo siguiente lo quita (ADR 003 §1.1). La renta que se mide es la suma de la base
   imponible general y de la del ahorro, y una base negativa se conserva con su signo (arts. 48.a y
   50.3 LIRPF, ADR 003 §4.1).

5. **El límite de renta del descendiente del art. 7.3.d) también es `<=`.** «haya obtenido rentas … por
   importe superior a 8.000 euros» excluye la deducción por encima del umbral: 8.000,00 euros exactos
   dan derecho y 8.000,01 no (ADR 003 §1.1). La spec congelada recibe esa renta ya agregada en
   `student_income`.

6. **La edad del art. 7.1 es `completed_age < 25`.** «menor de 25 años» es `<` sobre los años cumplidos
   a la fecha de devengo (art. 61.3.ª LIRPF, ADR 002 y ADR 003 §1.3): 24 años dan derecho, 25 exactos
   ya no. La spec congelada recibe la edad ya calculada, de modo que el *scope* no reconstruye la fecha
   de nacimiento ni el aniversario.

7. **El prorrateo del art. 7.4 se compone en `decimal` y el divisor se blinda.** «Cuando dos o más
   contribuyentes tengan derecho a esta deducción y no opten o no puedan optar por la tributación
   conjunta, la deducción se prorrateará entre ellos»: la spec congelada entrega el número de
   contribuyentes con derecho en cada descendiente —una declaración conjunta pasa 1, porque el precepto
   solo reparte cuando no hay conjunta— y el módulo lo acota con `Integer.max of (…, 1)` para que un
   valor fuera de contrato no divida por cero (ADR 003 §4.4 y clase `zero_divisor` del ticket). La
   cuantía y la fracción se multiplican en una sola cadena `decimal` y la conversión a `money` es una
   sola, al cerrar la suma (ADR 003 §3.d.1).

8. **El límite del 40 % de la cuota íntegra autonómica es un tope sobre el total de la deducción, no por
   descendiente.** El art. 7.2 dice «las deducciones anteriores … tendrán como límite el 40 % de la
   cuota íntegra autonómica»: el porcentaje se aplica una vez sobre `regional_gross_tax` y el resultado
   acota la suma de las cuantías de todos los descendientes. Un `quota_limit` negativo se acota en `$0`
   (ADR 003 §4.1).

9. **El límite del art. 7 bis.1 es conjunto y se prorratea junto con la deducción.** «hasta un máximo de
   133 euros, por su primer descendiente o adoptado y 66 euros adicionales por cada uno de los
   restantes» fija un tope del declarante de `133 + 66 × (n − 1)` euros, que el apartado 2 reparte «por
   partes iguales» entre los contribuyentes con derecho —así lo recoge el comentario de la spec
   congelada, que prorratea «la deducción y el límite de la deducción»—. Por eso `deduction_limit` es el
   tope ya prorrateado y la deducción es `min(gastos; tope)`. Con la lista vacía el tope es 0,00 y no
   67,00 euros: sin descendientes no hay primer descendiente al que conceder los 133 euros.

10. **El número de contribuyentes del art. 7 bis.2 se toma como el máximo de los declarados en la
    lista.** La cuenta es una circunstancia de la declaración y el llamador la repite en cada
    descendiente; el módulo se queda con el mayor de los valores recibidos —recorriendo las posiciones
    con `List.nth_element` y una comparación universal, como `Canarias_home_works_deductions`— para
    que una lista mixta no multiplique la deducción, y lo acota en 1 para no dividir por cero
    (ADR 003 §4.4 y clase `zero_divisor` del ticket). Con la lista vacía el divisor es 1 y el tope cae
    a 0,00 por la nota 9.

11. **Un solo redondeo en cada *scope* (ADR 003 §3.d).** Las cuantías, los prorrateos y las sumas se
    arrastran en `decimal`; la conversión a `money` se hace una sola vez, al cerrar el resultado
    (`$1.00 * (…)`), de modo que no se encadenan dos productos ni dos divisiones sobre `money`. Cada
    sumando se acota en 0,00 por separado y el total en `$0` (ADR 003 §4.1): una deducción en cuota
    nunca resta.

12. **Sin derecho, importe cero: regla base y una única excepción positiva.** Cada *scope* tiene una
    regla base de `$0` con su etiqueta y concede la deducción como excepción de la anterior bajo una
    condición positiva —el límite de renta cumplido—, sin ningún `not` en el `under condition`
    (`AGENTS.md` §1.2).

## Artículo 7. Deducción por gastos de estudios de educación superior.

###### Artículo 7. Deducción por gastos de estudios de educación superior.

1\. Los contribuyentes podrán deducirse por cada descendiente o adoptado soltero menor de 25 años que dependa económicamente de ellas y que curse los estudios de educación superior previstos en el apartado 5 del artículo 3 de la Ley Orgánica 2/2006, de 3 de mayo, de Educación:

a) 1.800 euros con carácter general cuando cursen los estudios de educación superior fuera de la isla en la que se encuentre la residencia habitual de la contribuyente.

b) 900 euros cuando, cursando estudios de educación superior en la misma isla en la que se encuentre la residencia habitual del contribuyente, los descendientes o adoptados trasladen su domicilio a una vivienda arrendada, colegio mayor o menor o residencia de estudiantes, situado en el municipio donde radique el centro docente de educación superior o municipio limítrofe, pero, en todo caso, distinto al municipio de residencia habitual de contribuyente.

La aplicación de la presente deducción, recogida en la letra b), queda condicionada a la declaración por parte de contribuyente del número de identificación fiscal del arrendador, de la identificación catastral de la vivienda arrendada y del canon arrendaticio anual o, en su caso, del número de identificación fiscal del colegio mayor o menor o de la residencia de estudiantes.

2\. Las deducciones anteriores, que se aplicarán en la declaración correspondiente al periodo impositivo en que se inicie el curso académico, tendrán como límite el 40 % de la cuota íntegra autonómica. Se asimilan a descendientes aquellas personas vinculadas con el contribuyente por razón de tutela o acogimiento no remunerado, en los términos previstos en la legislación vigente.

La cuantía de la deducción prevista en la letra a) será de 1.920 euros para los contribuyentes cuya base liquidable sea inferior a 37.062 euros.

3\. La deducción prevista en la letra a) del apartado uno no se aplicará cuando concurra cualquiera de los siguientes supuestos:

a) Cuando los estudios no abarquen un curso académico completo o un mínimo de 30 créditos;

b) cuando en la isla de residencia del contribuyente exista oferta educativa pública, diferente de la virtual o a distancia, para la realización de los estudios que determinen el traslado a otro lugar para ser cursados;

c) cuando el contribuyente haya obtenido rentas en el periodo impositivo en el que se origina el derecho a la deducción por importe superior a 46.455 euros; en el supuesto de tributación conjunta, cuando la unidad familiar haya obtenido rentas por importe superior a 61.770 euros;

d) cuando la persona descendiente que origina el derecho a la deducción haya obtenido rentas en el periodo impositivo por importe superior a 8.000 euros.

La deducción prevista en la letra b) del apartado 1 anterior no se aplicará cuando concurran los supuestos previstos en las citadas letras c) y d).

4\. Cuando varios contribuyentes tengan distinto grado de parentesco con quien curse los estudios que originan el derecho a la deducción, solamente podrán practicar la deducción los del grado más cercano.

Cuando dos o más contribuyentes tengan derecho a esta deducción y no opten o no puedan optar por la tributación conjunta, la deducción se prorrateará entre ellos.

- <small>Se modifica, con efectos de 1 de enero de 2025, por la disposición final 11.1 de la Ley 9/2025, de 23 de diciembre. [Ref. BOE-A-2026-7560](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-7560)</small>

- <small>Se modifica, con efectos desde el 1 de enero de 2024, por la disposición final 10.1 de la Ley 5/2024, de 26 de diciembre. [Ref. BOE-A-2025-4913](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-4913)</small>

- <small>Se modifica, con efectos desde el 1 de enero de 2023, la letra d) del apartado 2 por la disposición final 10.1 de la Ley 7/2023, de 27 de diciembre. [Ref. BOE-A-2024-10011](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-10011)</small>

- <small>Se modifican, con efectos desde el 1 de enero de 2017, los apartados 1 y 2.d) por la disposición final 8.4 de la Ley 7/2017, de 27 de diciembre. [Ref. BOE-A-2018-1684](https://www.boe.es/buscar/doc.php?id=BOE-A-2018-1684)</small>

- <small>Se modifica por el art. 45.3 de la Ley 4/2012, de 25 de junio. [Ref. BOE-A-2012-9282](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-9282).</small>

- <small>Esta modificación tiene efectos desde el 1 de enero de 2012, según establece la disposición final 9.2.</small>

- <small>Se modifica por la disposición final 3 de la Ley 13/2009, de 28 de diciembre. [Ref. BOE-A-2010-3036](https://www.boe.es/buscar/doc.php?id=BOE-A-2010-3036).</small>

El apartado 1 concede 1.800 euros por cada descendiente o adoptado soltero menor de 25 años que dependa
económicamente del contribuyente cuando curse estudios superiores fuera de la isla de residencia y 900
cuando los curse en la misma isla trasladando su domicilio; el apartado 2 eleva la primera cuantía a
1.920 euros por debajo de 37.062 euros de base liquidable y limita el conjunto al 40 % de la cuota
íntegra autonómica; el apartado 3 enumera los supuestos que retiran la letra a) —curso incompleto,
oferta pública en la isla, rentas del contribuyente y rentas del descendiente— y declara que la letra b)
solo cede ante los dos límites de renta; y el apartado 4 prorratea la deducción entre los contribuyentes
con derecho cuando no hay tributación conjunta.

```catala
scope CanariasHigherEducationDeduction:
  # Art. 7.3.c) y art. 7 bis.1, párrafo segundo: «cuando el contribuyente haya obtenido rentas en el
  # periodo impositivo … por importe superior a 46.455 euros; en el supuesto de tributación conjunta,
  # cuando la unidad familiar haya obtenido rentas por importe superior a 61.770 euros». El precepto
  # retira la deducción por encima del umbral, así que los importes exactos la conservan (`<=`,
  # ADR 003 §1.1): 46.455,00 euros en individual y 61.770,00 en conjunta. La renta es la suma de la base
  # imponible general y de la del ahorro, y una base negativa se conserva con su signo (ADR 003 §4.1).
  definition income_limit_met equals
    if filing_mode = Individual then
      (general_tax_base + savings_tax_base) <= $46,455.00
    else
      (general_tax_base + savings_tax_base) <= $61,770.00

  # Arts. 7.1, 7.2, 7.3 y 7.4: cuantía de cada descendiente de la lista, ya prorrateada entre los
  # contribuyentes con derecho, y arrastrada en `decimal` para que el único redondeo sea el del cierre.
  #
  # Art. 7.1.a): 1.800 euros «con carácter general», y art. 7.2: 1.920 euros «para los contribuyentes
  # cuya base liquidable sea inferior a 37.062 euros». «Inferior a» es `<` (ADR 006 §6 y ADR 003 §1.1):
  # los 37.062,00 euros exactos dan 1.800,00 y los 37.061,99 dan 1.920,00. La base que llega es la suma
  # de la base liquidable general y la del ahorro de la declaración (ADR 006 §6).
  #
  # Art. 7.3.a) y b): la letra a) del apartado 1 exige un curso académico completo o 30 créditos y que
  # no exista oferta educativa pública en la isla de residencia; la única negación del módulo está aquí
  # y es la lectura directa de la letra b) del apartado 3 —el derecho cede cuando la oferta existe—, no
  # una negación en la condición de una excepción (AGENTS.md §1.2 y nota 2).
  #
  # Art. 7.1.b): 900 euros para quien cursa en su misma isla trasladando el domicilio; el apartado 3
  # último párrafo solo le opone las letras c) y d), que se aplican más abajo a las dos cuantías.
  #
  # Art. 7.1: el descendiente o adoptado ha de ser soltero, menor de 25 años —`completed_age < 25`
  # sobre los años cumplidos a la fecha de devengo (ADR 002 y ADR 003 §1.3)— y depender económicamente
  # del contribuyente.
  #
  # Art. 7.4: la cuantía se divide entre los contribuyentes con derecho; el divisor es una precondición
  # del llamador (entero >= 1, ADR 003 §4.4) que se acota en 1 para no dividir por cero (clase
  # `zero_divisor` del ticket).
  definition student_deductions equals
    map each s among students to
      let letter_a_amount equals
            if taxpayer_taxable_base < $37,062.00
            then (decimal of $1,920.00)
            else (decimal of $1,800.00) in
      let amount_before_sharing equals
            if s.studies_outside_residence_island then
              if s.full_course_or_minimum_30_credits
                 and not (s.public_offering_on_residence_island)
              then letter_a_amount
              else 0.0
            else if s.moved_domicile_within_the_island then (decimal of $900.00)
            else 0.0 in
      if s.completed_age < 25
         and s.single
         and s.economically_dependent
         and income_limit_met
         and s.student_income <= $8,000.00
      then amount_before_sharing
             / (decimal of (Integer.max of (s.taxpayers_sharing_deduction, 1)))
      else 0.0

  # Arts. 7.1 y 7.4: la suma de las cuantías de los descendientes se arrastra en `decimal` (ADR 003
  # §3.d.1). Una lista vacía suma cero sin regla aparte.
  definition study_deduction_before_limit equals
    Decimal.sum of student_deductions

  # Art. 7.2: «tendrán como límite el 40 % de la cuota íntegra autonómica». El porcentaje multiplica una
  # sola vez la cuota íntegra autonómica —un único redondeo de `money` (ADR 003 §3.d.1)— y el tope
  # nunca es negativo (ADR 003 §4.1).
  definition quota_limit equals
    Money.max of $0, (regional_gross_tax * 40%)

  # Art. 7.3.c) y d): con la renta del contribuyente o la del descendiente por encima de su umbral no
  # hay deducción. Es la regla base del importe y la concede la excepción positiva de abajo, sin ningún
  # `not` (AGENTS.md §1.2 y nota 12).
  label no_right_to_higher_education_deduction_art_7
  definition higher_education_deduction equals $0

  # Arts. 7.1, 7.2 y 7.4: con los límites de renta cumplidos, la deducción es la suma de las cuantías de
  # los descendientes acotada en el 40 % de la cuota íntegra autonómica. La suma y el tope se comparan
  # en `decimal` y la conversión a `money` es una sola, al cerrar el resultado (ADR 003 §3.d.1). Una
  # cuota íntegra autonómica negativa deja el tope en 0,00 y anula la deducción sin restar (ADR 003
  # §4.1).
  label higher_education_deduction_art_7_2
  exception no_right_to_higher_education_deduction_art_7
  definition higher_education_deduction
  under condition income_limit_met
  consequence equals
    Money.max of $0,
      ($1.00 * (Decimal.min of study_deduction_before_limit,
                 (decimal of quota_limit)))
```

## Artículo 7 bis. Deducción por gastos de estudios no superiores.

###### Artículo 7 bis. Deducción por gastos de estudios no superiores.

1\. Los contribuyentes podrán deducirse las cantidades satisfechas en el periodo impositivo por la adquisición de libros de texto y materiales didácticos, cualquiera que sea su soporte, incluido el digital, transporte, uniforme y comedores escolares, hasta un máximo de 133 euros, por su primer descendiente o adoptado y 66 euros adicionales por cada uno de los restantes, que den lugar a la aplicación del mínimo por descendiente y que se encuentre escolarizado, que cursen estudios de primer y segundo grado de educación infantil, educación básica y educación secundaria posobligatoria previstos en los apartados 3 y 4 del artículo 3 de la Ley Orgánica 2/2006, de 3 de mayo, de Educación.

Esta deducción no se aplicará cuando el contribuyente haya obtenido rentas en el periodo impositivo en el que se origina el derecho a la deducción por importe superior a 46.455 euros; en el supuesto de tributación conjunta, cuando la unidad familiar haya obtenido rentas por importe superior a 61.770 euros.

Se asimilan a descendientes aquellas personas vinculadas con el contribuyente por razón de tutela o acogimiento no remunerado, en los términos previstos en la legislación vigente.

El gasto se deberá justificar a través de factura, que debe cumplir todas las condiciones establecidas en el reglamento por el que se regulan las obligaciones de facturación, aprobado por el Real Decreto 1619/2012, de 30 de noviembre. La factura recibida por el contribuyente deberá conservarse durante el plazo de prescripción, admitiéndose copia de esta en el supuesto de que dos o más contribuyentes tengan derecho a la deducción y no opten, o no puedan optar, por la tributación conjunta.

2\. Cuando varios contribuyentes tengan distinto grado de parentesco con quien curse los estudios que originan el derecho a la deducción, solamente podrán practicar la deducción los de grado más cercano.

Cuando dos o más contribuyentes tengan derecho a esta deducción, la deducción se prorrateará entre ellos por partes iguales.

- <small>Se modifica, con efectos de 1 de enero de 2025, por la disposición final 11.2 de la Ley 9/2025, de 23 de diciembre. [Ref. BOE-A-2026-7560](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-7560)</small>

- <small>Se modifica, con efectos desde el 1 de enero de 2024, por la disposición final 10.2 de la Ley 5/2024, de 26 de diciembre. [Ref. BOE-A-2025-4913](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-4913)</small>

- <small>Se modifica el apartado 1 por la disposición final 7.2 de la Ley 19/2019, de 30 de diciembre. [Ref. BOE-A-2020-1566](https://www.boe.es/buscar/doc.php?id=BOE-A-2020-1566)</small>

- <small>Se añade, con efectos desde el 1 de enero de 2017, por la disposición final 8.5 de la Ley 7/2017, de 27 de diciembre. [Ref. BOE-A-2018-1684](https://www.boe.es/buscar/doc.php?id=BOE-A-2018-1684)</small>

El apartado 1 deduce el 100 % de las cantidades satisfechas por libros de texto y material didáctico,
transporte, uniforme y comedores escolares, con un tope de 133 euros por el primer descendiente y 66
euros por cada uno de los restantes, y lo retira por encima de 46.455 euros de renta —61.770 en
conjunta—; el apartado 2 prorratea por partes iguales la deducción entre los contribuyentes con derecho,
que es también el reparto de su límite.

```catala
scope CanariasNonHigherEducationDeduction:
  # Art. 7 bis.1, párrafo segundo: el mismo límite de renta del art. 7.3.c), con los dos umbrales por
  # modalidad y `<=` sobre la suma de la base imponible general y de la del ahorro (ADR 003 §1.1 y
  # §4.1, nota 4).
  definition income_limit_met equals
    if filing_mode = Individual then
      (general_tax_base + savings_tax_base) <= $46,455.00
    else
      (general_tax_base + savings_tax_base) <= $61,770.00

  # Art. 7 bis.1: «por su primer descendiente o adoptado y 66 euros adicionales por cada uno de los
  # restantes». La lista llega con un elemento por descendiente con derecho al mínimo por descendientes
  # y escolarizado —la depuración es del llamador (ADR 004 §2)—, de modo que el número de descendientes
  # con derecho es el tamaño de la lista.
  definition entitled_descendants_count equals
    number of school_expenses

  # Art. 7 bis.2: la deducción «se prorrateará entre ellos por partes iguales». El número de
  # contribuyentes es una circunstancia de la declaración que el llamador repite en cada descendiente;
  # se toma el mayor de los declarados y se acota en 1 para no dividir por cero (nota 10, ADR 003 §4.4
  # y clase `zero_divisor` del ticket).
  definition taxpayers_sharing_limit equals
    match (List.nth_element of
             (list of s among school_expenses such that
                for all other among school_expenses we have
                  other.taxpayers_sharing_deduction <= s.taxpayers_sharing_deduction),
             1) with pattern
    -- Absent: 1
    -- Present content winner: Integer.max of (1, winner.taxpayers_sharing_deduction)

  # Art. 7 bis.1 y 7 bis.2: el tope es `133 + 66 × (n − 1)` euros para el declarante y se prorratea
  # «por partes iguales» junto con la deducción (nota 9). Con la lista vacía el tope es 0,00 y no los 67
  # euros que daría la fórmula: sin descendientes no hay primer descendiente. La cadena va en `decimal`
  # y el divisor ya está acotado en 1 (ADR 003 §3.d.1 y §4.4).
  definition deduction_limit equals
    if entitled_descendants_count >= 1 then
      ((decimal of $133.00)
       + ((decimal of $66.00) * (decimal of (entitled_descendants_count - 1))))
      / (decimal of taxpayers_sharing_limit)
    else 0.0

  # Art. 7 bis.1: el 100 % de las cantidades satisfechas, acotado en el tope de la nota 9. Cada sumando
  # se acota en 0,00 por separado para que un gasto negativo no reste de los demás descendientes (ADR
  # 003 §4.1) y la suma se arrastra en `decimal` hasta el único redondeo del cierre (ADR 003 §3.d.1).
  definition school_expense_deduction equals
    Decimal.min of deduction_limit,
      (Decimal.sum of
         (map each e among school_expenses to
            Decimal.max of 0.0, (decimal of e.deductible_expenses)))

  # Art. 7 bis.1, párrafo segundo: con la renta por encima del umbral de la modalidad no hay deducción.
  # Es la regla base del importe y la concede la excepción positiva de abajo, sin ningún `not`
  # (AGENTS.md §1.2 y nota 12).
  label no_right_to_non_higher_education_deduction_art_7_bis_1
  definition non_higher_education_deduction equals $0

  # Art. 7 bis.1 y 7 bis.2: con la renta dentro del límite, la deducción es el gasto acotado en el tope
  # prorrateado. El resultado se convierte a `money` una sola vez (ADR 003 §3.d.1) y se acota en `$0`
  # (ADR 003 §4.1).
  label non_higher_education_deduction_art_7_bis_1
  exception no_right_to_non_higher_education_deduction_art_7_bis_1
  definition non_higher_education_deduction
  under condition income_limit_met
  consequence equals
    Money.max of $0, ($1.00 * school_expense_deduction)
```
