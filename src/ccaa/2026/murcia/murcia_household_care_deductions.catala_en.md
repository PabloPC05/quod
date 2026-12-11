> Module Murcia_household_care_deductions
> Using Fiscal_types

# Decreto Legislativo 1/2010 (Murcia) — Artículo 1.Once: deducción autonómica por conciliación

Deducciones de la cuota íntegra autonómica murciana del 20 por 100 de las cuotas ingresadas al
Sistema Especial de Empleados de Hogar del Régimen General de la Seguridad Social, con el límite de
400 euros anuales, en los dos supuestos que fija el art. 1.Once: la contratación de una persona para
atender o cuidar a descendientes menores por razones de conciliación (apartado 1) y la contratación
de una persona para atender o cuidar a mayores de sesenta y cinco años (apartado 3). El apartado 4
fija un tope conjunto de 800 euros anuales cuando un mismo contribuyente aplica las dos deducciones
con personas distintas contratadas para cada función.

Texto literal copiado sin modificar de `sources/ccaa/2026/murcia/BOE-A-2011-10542.md`
(`BOE-A-2011-10542`, commit `902fb303105ff498f4a69fb57d09f814e1c0e1d5`, fijado en
`sources/MANIFEST.json`), líneas 395-420, que es el único `source_lines` del ticket
(`once_conciliacion`). Se copia la redacción vigente en 2026 y se omiten las notas `<small>` de
consolidación, que no forman parte del texto articulado y que el intérprete de Catala 1.3.2 no
admite fuera de los bloques de código porque empiezan por `>`. El art. 1.Once no figura en la tabla
de redacciones con efectos 1 de enero de 2027 de `sources/README.md`, así que el texto copiado es el
vigente en el ejercicio 2026.

`docs/ADR/006-dudas-planner-oleada-2b-norte-islas.md` §7 y §8 citan también Murcia, pero resuelven
los prorrateos de la deducción por hijo a cargo del art. 1.Cuatro y el tramo autonómico de la
deducción por inversión en vivienda habitual de la disposición transitoria cuarta, que no son los
artículos de este ticket: aquí mandan el texto del art. 1.Once y las convenciones generales del
ADR 003.

Decisiones de modelado que la letra del artículo no cierra y que se aplican aquí:

1. **«no debe superar» es `<=` (ADR 003 §1.1).** La suma de las bases imponibles general y del ahorro
   tiene que *no superar* 34.000,00 euros, de modo que el importe exacto del umbral sí da derecho y el
   céntimo siguiente lo quita. El apartado 2.b) mide esa suma «en la unidad familiar» y el apartado
   3.b) la mide «del contribuyente», y por eso la primera entrada es una sola suma ya compuesta por el
   llamador (`family_unit_tax_bases_sum`) y la segunda llega como las dos bases separadas
   (`general_tax_base` y `savings_tax_base`), que el módulo suma. La comparación se hace en `money`
   con `money`, que es exacta (ADR 003 §3.b), y las bases se conservan con el signo que traigan
   (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1): una base general negativa no se recorta antes de
   comparar y el límite se cumple igual.
2. **El 20 por 100 es un coeficiente `decimal` y el tope de 400 euros es el único importe legal en
   `money` de la cadena.** El porcentaje multiplica una sola vez las cuotas ingresadas y el resultado
   se acota con `Money.min` antes de devolverlo, de modo que hay un único redondeo al céntimo
   (ADR 003 §3.c.1 y §3.d.1): 2.000,00 euros de cuotas dan 400,00 y 2.000,05 dan 400,01, que el tope
   deja en 400,00. No se encadenan dos productos ni dos divisiones sobre `money`.
3. **Las cotizaciones que entran son solo las de los meses con derecho, y eso lo resuelve el
   llamador.** El apartado 1 limita la deducción a «las cotizaciones efectuadas en los meses del
   periodo impositivo en los que el contribuyente tenga, al menos, un hijo menor de 12 años por el que
   se aplique el mínimo por descendientes» y el apartado 3 al importe pagado por el cuidado de un
   mayor de sesenta y cinco años que genere el mínimo por ascendientes; el Manual 2025 precisa además
   que solo cuentan «las cotizaciones pagadas a partir del momento en que el ascendiente cumple los 65
   años» (duda D-3 del Planner). La `catala-metadata` congelada no publica ni fechas de nacimiento ni
   meses, así que `household_employee_contributions` llega ya depurada por el llamador: son las cuotas
   ingresadas en los meses y por las personas que dan derecho, un hecho acreditado (ADR 003 §4.2) que
   el módulo no reconstruye.
4. **Los requisitos de las letras a) a d) llegan resueltos en un solo booleano.** El alta como
   empleador titular del hogar familiar en el Sistema Especial de Empleados de Hogar, el hijo menor de
   12 años con derecho al mínimo por descendientes, la condición de madre o padre del titular y de su
   cónyuge o pareja y la percepción de rendimientos del trabajo o de actividades económicas son
   circunstancias de hecho que la spec congelada entrega en `requirements_met` (ADR 003 §4.2). El
   módulo no puede distinguir cuál falló ni comprueba las edades de 12 y 65 años, que quedan dentro de
   ese booleano y no son fronteras ejecutables.
5. **El tope de 800 euros es del supuesto de contratación simultánea de personas distintas.** El
   apartado 4 lo condiciona expresamente —«con un límite máximo en total en ese caso de 800 euros
   anuales»— y el Manual 2025 admite la doble aplicación también «por la contratación de una única
   persona que preste los servicios de cuidado de forma sucesiva, no simultánea». Por eso la regla
   base devuelve la suma de las dos deducciones sin tope conjunto y la acotación en 800 euros es una
   excepción encadenada bajo `has_contracted_distinct_persons`, no una hermana de la anterior
   (ADR 003 §4.3 y AGENTS.md §1.2). Con una única persona cada deducción ya está acotada en 400 euros,
   así que su suma tampoco puede pasar de 800: el módulo no añade un tope que la ley no manda en ese
   caso y no silencia el conflicto con ninguna condición negativa.
6. **Sin derecho, importe cero y suelo en `$0` en cada deducción.** Las dos deducciones se modelan con
   una regla base de `$0` —el supuesto en que no se cumplen los requisitos de las letras a) a d) o en
   que la suma de las bases supera el umbral— y la concesión como excepción bajo una condición
   positiva, sin ningún `not` en `under condition` (AGENTS.md §1.2). El importe se acota además con
   `Money.max of $0, …` porque una deducción en cuota nunca es negativa (ADR 003 §4.1), aunque el
   llamador entregue cuotas o bases fuera de dominio.
7. **Umbrales del ticket.** 34.000,00, 400,00 y 800,00 euros son fronteras con céntimos y se prueban
   en `u - 0,01`, `u` y `u + 0,01`. El 20 por 100 se prueba por su valor exacto. Los 12 y los 65 años
   no son fronteras ejecutables porque llegan dentro de `requirements_met` (nota 4).

## Artículo 1.Once

###### Artículo 1.Once. Deducción autonómica por conciliación.

Once. Deducción autonómica por conciliación.

1\. Los contribuyentes que tengan contratada a una persona para atender o cuidar a descendientes menores por razones de conciliación por la que se efectúen cotizaciones por el Sistema Especial de Empleados de Hogar del Régimen General de la Seguridad Social podrán deducir el 20 por ciento de las cuotas ingresadas por tales cotizaciones con el límite de deducción de 400 euros anuales.

La deducción resultará aplicable por las cotizaciones efectuadas en los meses del periodo impositivo en los que el contribuyente tenga, al menos, un hijo menor de 12 años por el que se aplique el mínimo por descendientes.

2\. Para la aplicación de la presente deducción deben cumplirse los siguientes requisitos:

a) El contribuyente debe estar en situación de alta en la Seguridad Social como empleador titular de un hogar familiar, tener contratada y cotizar por una o varias personas por el Sistema Especial de Empleados de Hogar del Régimen General de la Seguridad Social durante el periodo en que se pretenda aplicar la deducción.

b) La cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro no debe superar la cantidad de 34.000 euros, en la unidad familiar

c) Que el titular del hogar familiar y, en su caso, su cónyuge o pareja de hecho, sean madres o padres de hijos que formen parte de la unidad familiar.

d) Que el titular del hogar familiar y, en su caso, el cónyuge o pareja de hecho que formen parte de la unidad familiar, perciban rendimientos del trabajo o de actividades económicas.

3\. Los contribuyentes que tengan contratada a una persona para atender o cuidar a mayores de sesenta y cinco años que estén a su cuidado y por los que se apliquen el mínimo por ascendientes podrán deducir el 20 por ciento de las cuotas ingresadas por tales cotizaciones con el límite de deducción de 400 euros anuales, siempre que se cumplan los siguientes requisitos:

a) El contribuyente debe estar en situación de alta en la Seguridad Social como empleador y tener contratada y cotizar por una o varias personas por el Sistema Especial de Empleados de Hogar del Régimen General de la Seguridad Social durante el periodo en que se pretenda aplicar la deducción.

b) La cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro del contribuyente no debe superar la cantidad de 34.000 euros.

c) Que el contribuyente perciba rendimientos del trabajo o de actividades económicas.

4\. Para la aplicación simultánea por un mismo contribuyente de las deducciones previstas en los apartados anteriores se requerirá que se haya contratado a personas distintas para las funciones citadas, con un límite máximo en total en ese caso de 800 euros anuales.

El apartado 1 concede el 20 por 100 de las cuotas ingresadas por el cuidado de descendientes menores con
el tope de 400 euros y condiciona el importe a los meses con un hijo menor de 12 años; el apartado 2
añade los requisitos de alta como empleador, límite de bases de la unidad familiar, condición de madre o
padre y rendimientos. El apartado 3 repite la estructura para el cuidado de mayores de sesenta y cinco
años con el límite de bases del contribuyente, y el apartado 4 acota la aplicación conjunta en 800 euros
cuando se contrata a personas distintas para cada función.

## La `catala-metadata` congelada

Esta es la `catala-metadata` congelada por el Planner (`docs/wave2_backlog/murcia.json`, ticket
`W2-MU-12`, huella `7ea9a328d3174d543bd4800cdb605d73f01fc53f3dae5ac2bde32b21cec47f2c`). No se
modifica sin pasar por el Planner.

```catala-metadata
declaration scope MurciaChildcareReconciliationDeduction:
  # Art. 1.Once.1: el 20 por 100 «de las cuotas ingresadas por tales cotizaciones con el
  # límite de deducción de 400 euros anuales» del Sistema Especial de Empleados de Hogar,
  # por la contratación de una persona para atender o cuidar a descendientes menores.
  input household_employee_contributions content money
  # Art. 1.Once.2.b): «La cantidad resultante de la suma de la base imponible general y de
  # la base imponible del ahorro no debe superar la cantidad de 34.000 euros, en la unidad
  # familiar». El Manual 2025 lo aplica a las bases de ambos cónyuges o miembros de la
  # pareja (duda D-2), que es la suma que entra.
  input family_unit_tax_bases_sum content money
  # Art. 1.Once.2.a) a d): alta como empleador del hogar familiar, hijo menor de 12 años con
  # derecho al mínimo por descendientes, titular y cónyuge padres de los hijos de la unidad
  # familiar y percepción de rendimientos del trabajo o de actividades económicas.
  input requirements_met content boolean
  internal income_limit_met content boolean
  internal maximum_deduction content money
  internal coefficient content decimal
  output childcare_reconciliation_deduction content money

declaration scope MurciaAscendantCareReconciliationDeduction:
  # Art. 1.Once.3: el 20 por 100 «de las cuotas ingresadas por tales cotizaciones con el
  # límite de deducción de 400 euros anuales» por la contratación de una persona para
  # atender o cuidar a mayores de sesenta y cinco años con derecho al mínimo por
  # ascendientes. El Manual 2025 precisa que solo cuentan «las cotizaciones pagadas a partir
  # del momento en que el ascendiente cumple los 65 años» (duda D-3).
  input household_employee_contributions content money
  # Art. 1.Once.3.b): la suma de las bases imponibles del contribuyente no puede superar
  # 34.000 euros.
  input general_tax_base content money
  input savings_tax_base content money
  # Art. 1.Once.3.a) y c): alta como empleador del hogar familiar y rendimientos del trabajo
  # o de actividades económicas.
  input requirements_met content boolean
  internal income_limit_met content boolean
  internal maximum_deduction content money
  internal coefficient content decimal
  output ascendant_care_reconciliation_deduction content money

declaration scope MurciaHouseholdCareDeductionLimit:
  # Art. 1.Once.4: «Para la aplicación simultánea por un mismo contribuyente de las
  # deducciones previstas en los apartados anteriores se requerirá que se haya contratado a
  # personas distintas para las funciones citadas, con un límite máximo en total en ese caso
  # de 800 euros anuales». Manual 2025: la doble aplicación también procede «por la
  # contratación de una única persona que preste los servicios de cuidado de forma sucesiva,
  # no simultánea».
  input has_contracted_distinct_persons content boolean
  input childcare_reconciliation_deduction content money
  input ascendant_care_reconciliation_deduction content money
  internal combined_deduction content money
  output combined_household_care_deductions content money
```

## Implementación

```catala
scope MurciaChildcareReconciliationDeduction:
  # Art. 1.Once.2.b): «La cantidad resultante de la suma de la base imponible general y de la base
  # imponible del ahorro no debe superar la cantidad de 34.000 euros, en la unidad familiar». «No
  # debe superar» es `<=` (nota 1 y ADR 003 §1.1): con 34.000,00 euros exactos hay derecho y con
  # 34.000,01 no. La suma llega ya compuesta por el llamador y con el signo que traigan las bases
  # (ADR 003 §4.1), así que el módulo no la recorta antes de comparar.
  definition income_limit_met equals
    family_unit_tax_bases_sum <= $34,000.00

  # Art. 1.Once.1: «con el límite de deducción de 400 euros anuales». Es un tope único del
  # contribuyente por el cuidado de descendientes, no por persona empleada ni por mes (nota 2).
  definition maximum_deduction equals $400.00

  # Art. 1.Once.1: «podrán deducir el 20 por ciento de las cuotas ingresadas por tales
  # cotizaciones», la fracción en `decimal` (ADR 003 §3.a y §3.c.1).
  definition coefficient equals 20%

  # Art. 1.Once.2: sin los requisitos de las letras a) a d), o con la suma de las bases de la unidad
  # familiar por encima de 34.000 euros, no procede la deducción. Es la regla base del importe y no
  # niega ninguna excepción: la concede la condición positiva de abajo (nota 6 y AGENTS.md §1.2).
  label no_right_to_childcare_reconciliation_deduction_art_once_2
  definition childcare_reconciliation_deduction equals $0

  # Art. 1.Once.1: el 20 por 100 de las cuotas ingresadas al Sistema Especial de Empleados de Hogar
  # en los meses con derecho, con el tope de 400 euros anuales (notas 2 y 3). Un solo producto sobre
  # `money`, acotado por arriba con el límite legal y por abajo en `$0` porque una deducción en cuota
  # nunca resta (ADR 003 §3.c.1, §3.d.1 y §4.1).
  label childcare_reconciliation_deduction_art_once_1
  exception no_right_to_childcare_reconciliation_deduction_art_once_2
  definition childcare_reconciliation_deduction
  under condition requirements_met and income_limit_met
  consequence equals
    Money.max of $0,
      (Money.min of (household_employee_contributions * coefficient),
        (maximum_deduction))

scope MurciaAscendantCareReconciliationDeduction:
  # Art. 1.Once.3.b): «La cantidad resultante de la suma de la base imponible general y de la base
  # imponible del ahorro del contribuyente no debe superar la cantidad de 34.000 euros». Aquí la
  # suma es la del contribuyente y llega en las dos bases separadas; se suman en `money`, que es
  # exacta (ADR 003 §3.b), y con el signo que traigan (ADR 003 §4.1).
  definition income_limit_met equals
    general_tax_base + savings_tax_base <= $34,000.00

  # Art. 1.Once.3: «con el límite de deducción de 400 euros anuales», tope único del contribuyente
  # por el cuidado de mayores de sesenta y cinco años (nota 2).
  definition maximum_deduction equals $400.00

  # Art. 1.Once.3: «podrán deducir el 20 por ciento de las cuotas ingresadas por tales
  # cotizaciones», la misma fracción `decimal` del apartado 1 (ADR 003 §3.a y §3.c.1).
  definition coefficient equals 20%

  # Art. 1.Once.3.a) y c): sin el alta como empleador del hogar familiar y los rendimientos del
  # trabajo o de actividades económicas, o por encima del límite de bases, no hay deducción.
  label no_right_to_ascendant_care_reconciliation_deduction_art_once_3
  definition ascendant_care_reconciliation_deduction equals $0

  # Art. 1.Once.3: el 20 por 100 de las cuotas ingresadas por el cuidado del ascendiente desde que
  # cumple los 65 años (nota 3), con el tope de 400 euros anuales, en una sola cadena y con un único
  # redondeo al céntimo (ADR 003 §3.c.1 y §3.d.1), y con suelo en `$0` (ADR 003 §4.1).
  label ascendant_care_reconciliation_deduction_art_once_3
  exception no_right_to_ascendant_care_reconciliation_deduction_art_once_3
  definition ascendant_care_reconciliation_deduction
  under condition requirements_met and income_limit_met
  consequence equals
    Money.max of $0,
      (Money.min of (household_employee_contributions * coefficient),
        (maximum_deduction))

scope MurciaHouseholdCareDeductionLimit:
  # Art. 1.Once.4: «las deducciones previstas en los apartados anteriores» son las dos que publican
  # los otros dos scopes del módulo, y su suma es la magnitud que el precepto acota (nota 5).
  definition combined_deduction equals
    childcare_reconciliation_deduction + ascendant_care_reconciliation_deduction

  # Art. 1.Once.4 y Manual 2025: con una única persona contratada que preste los servicios «de forma
  # sucesiva, no simultánea», la doble aplicación procede sin el tope conjunto de 800 euros, que el
  # precepto reserva al supuesto de personas distintas (nota 5). Cada deducción ya viene acotada en
  # 400 euros. El suelo en `$0` cubre cotizaciones o deducciones negativas del llamador (ADR 003
  # §4.1).
  label combined_household_care_deductions_without_simultaneous_contract
  definition combined_household_care_deductions equals
    Money.max of $0, (combined_deduction)

  # Art. 1.Once.4: «se requerirá que se haya contratado a personas distintas para las funciones
  # citadas, con un límite máximo en total en ese caso de 800 euros anuales». Es una excepción
  # encadenada a la regla base, en el orden de prelación del texto, y no una hermana suya (ADR 003
  # §4.3 y AGENTS.md §1.2).
  label combined_household_care_deductions_art_once_4
  exception combined_household_care_deductions_without_simultaneous_contract
  definition combined_household_care_deductions
  under condition has_contracted_distinct_persons
  consequence equals
    Money.max of $0, (Money.min of combined_deduction, ($800.00))
```
