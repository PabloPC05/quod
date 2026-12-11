> Module Andalucia_care_deductions
> Using Fiscal_types
> Using Minimo_personal

# Ley 5/2021, de 20 de octubre (Andalucía) — Artículos 18 y 19: deducciones por asistencia a
# personas con discapacidad y por ayuda doméstica

Las tres deducciones de la cuota íntegra autonómica andaluza que dependen de una persona con
discapacidad a cargo o de una persona empleada del hogar: la de 100 euros por persona con
discapacidad (art. 18.1 y 18.2), la del 20 % de la cuota fija de Empleados del Hogar satisfecha por
una persona con discapacidad que necesita ayuda de terceras personas (art. 18.3) y la del 20 % de la
cotización de un empleado o empleada del hogar (art. 19.1). Cada `scope` calcula y publica su propio
importe; la incompatibilidad del art. 19.3, la aplicación a la cuota líquida autonómica y su suma son
del ticket de cierre de la comunidad (ADR 004 §2).

Texto literal copiado sin modificar de `sources/ccaa/2026/andalucia/BOE-A-2021-17915.md`
(`BOE-A-2021-17915`, commit `feeb17585f1e3df312b83aae43ad8f81ce6f41f2`, fijado en
`sources/MANIFEST.json`): Ley 5/2021, de 20 de octubre, de Tributos Cedidos de la Comunidad Autónoma
de Andalucía. Se copia la redacción vigente en 2026 y se omiten las notas `<small>` de consolidación,
que no forman parte del texto articulado; `sources/README.md` confirma que el fichero está consolidado
a 2026-01-01 y que la norma no contiene redacción con efectos 1 de enero de 2027.

Los tres *scope* del módulo son la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/andalucia.json`, ticket `W2-AN-08`, huella
`bcb1ac3f51650fcf0192cb86c54dd363715ca64951ccb7e085bc5518f57c215a`) y se reproducen aquí sin
cambios:

```catala-metadata
declaration scope AndaluciaDisabledPersonAssistanceDeduction:
  # Arts. 60 y 61 LIRPF y art. 18.1: 100 euros por persona con discapacidad que genere
  # derecho al mínimo por discapacidad de descendientes o ascendientes. Las listas llegan
  # depuradas por Minimo_personal (W1-11).
  input allowance_generating_descendants content list of Minimo_personal.Descendant
  input allowance_generating_ascendants content list of Minimo_personal.Ascendant
  # Art. 18.1, párrafo segundo: suma de las bases imponibles general y del ahorro.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 18.2: reglas de prorrateo, convivencia y demás límites de los arts. 61 y 82
  # LIRPF: número de contribuyentes con derecho.
  input taxpayers_sharing_deduction content integer
  internal disabled_persons_generating_allowance content integer
  internal income_limit_met content boolean
  internal amount_per_disabled_person content money
  internal sharing_share content decimal
  output disabled_person_assistance_deduction content money

declaration scope AndaluciaDependentCareContributionsDeduction:
  # Art. 18.3: 20 % del importe satisfecho a la Seguridad Social en concepto de cuota fija
  # por cuenta del empleador o empleadora, con el límite de 500 euros anuales por
  # contribuyente.
  input social_security_household_employee_contributions content money
  # Art. 18.3: personas con discapacidad que necesitan ayuda de terceras personas y
  # generan derecho al mínimo por gastos de asistencia (art. 60.1, párrafo segundo,
  # LIRPF).
  input disabled_person_requires_third_party_assistance content boolean
  # Art. 18.3, último párrafo: titular del hogar familiar con afiliación en Andalucía al
  # Sistema Especial de Empleados del Hogar (hecho acreditado del llamador).
  input household_family_title_holder_registered_in_andalusia content boolean
  internal coefficient content decimal
  internal maximum_deduction content money
  output dependent_care_contributions_deduction content money

declaration scope AndaluciaHouseholdEmploymentDeduction:
  # Art. 19.1: 20 % del importe satisfecho a la Seguridad Social por la cotización de un
  # empleado o empleada del hogar, con un límite máximo de 500 euros anuales.
  input social_security_household_employee_contributions content money
  # Art. 19.1.a): hijos que den derecho al mínimo por descendientes y rendimientos del
  # trabajo o de actividades económicas del titular y, en su caso, de su cónyuge o pareja
  # (ambos deben percibirlos).
  input children_entitled_to_descendants_allowance content boolean
  input title_holder_work_or_business_income content boolean
  input spouse_or_partner_work_or_business_income content boolean
  # Art. 19.1.b) y art. 61.3.ª LIRPF: edad igual o superior a 75 años del titular o de su
  # cónyuge o pareja a la fecha de devengo.
  input title_holder_birth_date content date
  input spouse_or_partner_birth_date content optional of date
  input accrual_date content date
  # Art. 19.1: titular del hogar familiar con afiliación en Andalucía al Sistema Especial
  # de Empleados del Hogar, y que la vivienda constituya su vivienda habitual.
  input household_family_title_holder_registered_in_andalusia content boolean
  internal title_holder_age content integer
  internal spouse_or_partner_age content optional of integer
  internal work_income_requirement_met content boolean
  internal age_requirement_met content boolean
  internal coefficient content decimal
  internal maximum_deduction content money
  output household_employment_deduction content money
```

Decisiones de modelado que la letra de los dos artículos no cierra y que se aplican aquí:

1. **El límite de base imponible del art. 18.1, párrafo segundo, es `<=` y depende de la modalidad.**
   «cuando la suma de las bases imponibles general y del ahorro no sea superior a 80.000 euros, en
   tributación individual, o a 100.000 euros en caso de tributación conjunta»: «no sea superior» es
   `<=` en la tabla del ADR 003 §1.1, así que 80.000,00 euros exactos en individual y 100.000,00 en
   conjunta dan derecho y un céntimo más lo quita. El precepto fija dos umbrales según la modalidad,
   de modo que se aplica el que corresponde a `filing_mode` y no un tope único de declaración. La suma
   se hace con el signo que traigan las bases (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1): una base general
   negativa no se recorta para comparar.

2. **La persona con discapacidad se cuenta, no se recalifica, y se exige que la tenga.** El art. 18.1
   concede 100 euros «por persona con discapacidad» que genere el mínimo por discapacidad de
   descendientes o ascendientes de los arts. 60 y 61 LIRPF. Las listas de entrada son las de
   `Minimo_personal` (W1-11), que filtra por los arts. 58.1 y 59 —derecho al mínimo por descendientes
   y por ascendientes— **pero no por discapacidad**: un descendiente sin discapacidad que conviva y
   esté por debajo del umbral de renta entra en `allowance_generating_descendants`. Por eso el módulo
   no cuenta los elementos de la lista tal cual, sino las personas con `disability_level` distinto de
   `None`, que es el grado igual o superior al 33 por ciento del art. 60.3 LIRPF
   (`disabled_persons_generating_allowance`). La cuenta es la suma de las dos estructuras, porque un
   descendiente y un ascendiente son tipos distintos y ninguna persona puede contarse dos veces.

3. **El prorrateo del art. 18.2 se compone en `decimal` y el divisor se blinda.** El apartado 2 remite
   a «las reglas del prorrateo, convivencia y demás límites previstos en la normativa estatal», y el
   contrato congelado las recibe como número de contribuyentes con derecho:
   `sharing_share = 1 / taxpayers_sharing_deduction`. El divisor es una precondición del llamador
   (entero >= 1, ADR 003 §4.4) y el módulo lo acota con `Integer.max of (…, 1)` para que un valor
   fuera de contrato no divida por cero (clase `zero_divisor` del ticket). La cuantía por persona y la
   parte del prorrateo se multiplican en una sola cadena: el único producto sobre `money` redondea una
   vez al céntimo (ADR 003 §3.c.1 y §3.d.1), de modo que 300 euros entre dos contribuyentes son 150,00
   y 100 euros entre tres son 33,33, no 33,34.

4. **El 20 % de los arts. 18.3 y 19.1 es un coeficiente `decimal` y el tope de 500 euros es el único
   importe legal en `money` de la cadena.** El porcentaje multiplica una sola vez el importe satisfecho
   a la Seguridad Social y el resultado se acota con `Money.min` antes de convertir a céntimos (ADR 003
   §3.b, §3.c.1 y §3.d.1). No se encadenan dos productos ni dos divisiones sobre `money`.

5. **El tope de 500 euros es anual y por contribuyente, no por persona empleada.** El art. 18.3 dice
   «con el límite de 500 euros anuales por contribuyente» y el art. 19.1 «con un límite máximo de 500
   euros anuales»: los dos son un tope único sobre la deducción del contribuyente, y por eso no se
   prorratean por el número de personas empleadas ni se multiplican por meses.

6. **La afiliación en Andalucía al Sistema Especial de Empleados del Hogar, el título del hogar
   familiar y la vivienda habitual son hechos acreditados del llamador.** El art. 18.3, último
   párrafo, y el art. 19.1 los exigen y el módulo no los puede comprobar (ADR 003 §4.2): llegan en
   `household_family_title_holder_registered_in_andalusia`, que cubre las dos condiciones del art. 19.1
   —la afiliación y que la vivienda constituya la vivienda habitual— porque la spec congelada publica un
   solo booleano para ambas.

7. **La edad del art. 19.1.b) se calcula dentro del módulo con `Fiscal_types.CompletedAge` a la fecha
   de devengo.** «sea de edad igual o superior a 75 años» es `completed_age >= 75` (ADR 002 y ADR 003
   §1.3), medida a la fecha de devengo por el art. 61.3.ª LIRPF (ADR 003 §2.4), que es el
   `accrual_date` del contrato. El aniversario del 29 de febrero se recorta al 28 en los años no
   bisiestos, como fija `CompletedAge` (ADR 003 §2.2). `spouse_or_partner_age` es `optional of integer`
   porque la letra b) alcanza al cónyuge o pareja «en su caso»: sin cónyuge ni pareja inscrita no hay
   edad que computar.

8. **El requisito de rendimientos de la letra a) exige los del cónyuge o pareja solo cuando existe.**
   El párrafo segundo del art. 19.1.a) dice que «en el supuesto de cónyuges o miembros integrantes de la
   pareja … ambos deberán percibir rendimientos del trabajo o de actividades económicas»; el párrafo
   primero solo pide que los perciba el titular «o, en su caso, su cónyuge o pareja». La existencia del
   cónyuge o pareja se lee en `spouse_or_partner_birth_date`: si llega `Absent` no hay cónyuge ni pareja
   y el requisito se agota en el titular; si llega `Present` se exigen los dos rendimientos. Es la
   única señal de existencia que publica la spec congelada y la duda queda anotada en el cierre.

9. **Sin derecho, importe cero: regla base y una única excepción positiva.** Las tres deducciones se
   modelan como las del resto de la comunidad: una regla base de importe `$0` para el supuesto en que no
   se cumplen los requisitos y la concesión como excepción de la anterior bajo una condición positiva.
   Así ningún requisito se expresa con un `not` en `under condition` (AGENTS.md §1.2 y
   `docs/CATALA_1X_SPEC.md` §3.3) y el importe se acota con `Money.max of $0, …` porque una deducción en
   cuota nunca es negativa (ADR 003 §4.1), aunque el llamador entregue una base o una cotización
   negativa.

10. **La incompatibilidad del art. 19.3 y la elección de titular del art. 19.4 se declaran fuera del
    módulo.** El art. 19.3 hace incompatible la deducción por ayuda doméstica con la del art. 18.3
    «cuando se trate de la misma persona empleada la que dé derecho a la aplicación de ambas
    deducciones»; el art. 19.4 permite aplicarla indistintamente al titular del hogar familiar o a su
    cónyuge o pareja. Cada `scope` calcula la suya y el llamador entrega `$0` en la que no aplique y las
    cotizaciones de quien la aplica, como en `Andalucia_family_deductions` (ADR 004 §2). Las deducciones
    de este módulo no son incompatibles entre sí por el texto.

## Artículo 18. Deducción autonómica por asistencia a personas con discapacidad.

###### Artículo 18. Deducción autonómica por asistencia a personas con discapacidad.

1\. Los contribuyentes que tengan derecho a la aplicación del mínimo por discapacidad de descendientes o ascendientes conforme a la normativa estatal del impuesto sobre la renta de las personas físicas podrán deducirse de la cuota íntegra autonómica la cantidad de 100 euros por persona con discapacidad.

Tendrán derecho a aplicar esta deducción aquellos contribuyentes cuando la suma de las bases imponibles general y del ahorro no sea superior a 80.000 euros, en tributación individual, o a 100.000 euros en caso de tributación conjunta.

2\. Cuando varios contribuyentes tengan derecho a la aplicación de la deducción prevista en el apartado 1 de este artículo, se estará a las reglas del prorrateo, convivencia y demás límites previstos en la normativa estatal del impuesto sobre la renta de las personas físicas.

3\. Asimismo, cuando se acredite que las personas con discapacidad necesitan ayuda de terceras personas y generen derecho a la aplicación del mínimo en concepto de gastos de asistencia, conforme a la normativa estatal reguladora del impuesto sobre la renta de las personas físicas, el contribuyente podrá deducirse de la cuota íntegra autonómica la cantidad resultante de aplicar el 20% del importe satisfecho a la Seguridad Social, en concepto de cuota fija que sea por cuenta del empleador o empleadora, de conformidad con lo establecido en el Sistema Especial del Régimen General de la Seguridad Social de Empleados del Hogar, con el límite de 500 euros anuales por contribuyente.

Únicamente tendrá derecho a esta deducción el contribuyente titular del hogar familiar que conste como tal en la Tesorería General de la Seguridad Social, por la afiliación en Andalucía al Sistema Especial del Régimen General de la Seguridad Social de Empleados del Hogar, de acuerdo con lo previsto en la normativa de aplicación.

El apartado 1 concede 100 euros por cada persona con discapacidad que genere el mínimo estatal de
discapacidad de descendientes o ascendientes y somete el derecho a la suma de las dos bases
imponibles; el apartado 2 remite al prorrateo, la convivencia y los límites de la normativa estatal; y
el apartado 3 concede el 20 % de la cuota fija de Empleados del Hogar satisfecha por el titular del
hogar familiar, con el tope de 500 euros anuales.

```catala
scope AndaluciaDisabledPersonAssistanceDeduction:
  # Arts. 60 y 61 LIRPF y art. 18.1: las listas llegan de `Minimo_personal` (W1-11) filtradas por los
  # arts. 58.1 y 59, que no miran la discapacidad, así que se cuentan solo las personas con
  # `disability_level` distinto de `None` (art. 60.3: grado igual o superior al 33 por ciento). La
  # cuenta suma las dos estructuras, porque un descendiente y un ascendiente son tipos distintos y
  # ninguna persona puede contarse dos veces (nota 2).
  definition disabled_persons_generating_allowance equals
    (number of
      (list of d among allowance_generating_descendants such that
         d.disability_level != None))
    + (number of
        (list of a among allowance_generating_ascendants such that
           a.disability_level != None))

  # Art. 18.1, párrafo segundo: «cuando la suma de las bases imponibles general y del ahorro no sea
  # superior a 80.000 euros, en tributación individual, o a 100.000 euros en caso de tributación
  # conjunta». «No sea superior» es `<=` (ADR 003 §1.1): 80.000,00 euros exactos en individual y
  # 100.000,00 en conjunta dan derecho, y un céntimo más lo quita. Una base negativa se conserva con
  # su signo (ADR 003 §4.1) y el límite se cumple igual.
  definition income_limit_met equals
    if filing_mode = Individual
    then (general_tax_base + savings_tax_base) <= $80,000.00
    else (general_tax_base + savings_tax_base) <= $100,000.00

  # Art. 18.1: «la cantidad de 100 euros por persona con discapacidad». Es una cuantía legal en
  # `money`, no un umbral de comparación (ADR 003 §3.c.2).
  definition amount_per_disabled_person equals $100.00

  # Art. 18.2: prorrateo por partes iguales entre los contribuyentes con derecho, compuesto en
  # `decimal` para no redondear dos veces (ADR 003 §3.c.1). El número de contribuyentes es una
  # precondición (entero >= 1, ADR 003 §4.4) y se acota a 1 para que un valor fuera de contrato no
  # divida por cero (clase `zero_divisor` del ticket).
  definition sharing_share equals
    1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))

  # Arts. 60 y 61 LIRPF y art. 18.1, párrafo segundo: sin ninguna persona con discapacidad que genere
  # el mínimo, o con la suma de las bases imponibles por encima del límite de la modalidad, no hay
  # derecho a la deducción.
  label no_right_to_disabled_person_assistance_deduction_art_18
  definition disabled_person_assistance_deduction equals $0

  # Art. 18.1 y 18.2: 100 euros por persona con discapacidad, en la parte que corresponda a cada
  # contribuyente con derecho. La cuantía y la parte del prorrateo se componen en una sola cadena
  # `decimal` y el único producto sobre `money` redondea una vez al céntimo (ADR 003 §3.c.1 y §3.d.1);
  # el importe nunca es negativo (ADR 003 §4.1).
  label disabled_person_assistance_deduction_art_18_1
  exception no_right_to_disabled_person_assistance_deduction_art_18
  definition disabled_person_assistance_deduction
  under condition disabled_persons_generating_allowance >= 1 and income_limit_met
  consequence equals
    Money.max of $0,
      (amount_per_disabled_person
        * ((decimal of disabled_persons_generating_allowance) * sharing_share))
```

```catala
scope AndaluciaDependentCareContributionsDeduction:
  # Art. 18.3: «aplicar el 20% del importe satisfecho a la Seguridad Social». El porcentaje es la
  # fracción 0,20 en `decimal` y multiplica una sola vez el importe (ADR 003 §3.a, §3.c.1 y §3.d.1).
  definition coefficient equals 20%

  # Art. 18.3: «con el límite de 500 euros anuales por contribuyente». Es un tope único sobre la
  # deducción del contribuyente y no se prorratea ni se multiplica por meses (nota 5).
  definition maximum_deduction equals $500.00

  # Art. 18.3: sin la persona con discapacidad que necesita ayuda de terceras personas y genera el
  # mínimo por gastos de asistencia, o sin el título del hogar familiar con afiliación en Andalucía
  # (último párrafo), no hay derecho a la deducción.
  label no_right_to_dependent_care_contributions_deduction_art_18_3
  definition dependent_care_contributions_deduction equals $0

  # Art. 18.3: el 20 % del importe satisfecho en concepto de cuota fija por cuenta del empleador o
  # empleadora, con el tope de 500 euros anuales. El tope pertenece a la magnitud del contribuyente y
  # se aplica después del único producto sobre `money` (ADR 003 §3.b y §3.d.1); el importe nunca es
  # negativo (ADR 003 §4.1).
  label dependent_care_contributions_deduction_art_18_3
  exception no_right_to_dependent_care_contributions_deduction_art_18_3
  definition dependent_care_contributions_deduction
  under condition disabled_person_requires_third_party_assistance
    and household_family_title_holder_registered_in_andalusia
  consequence equals
    Money.max of $0,
      (Money.min of (social_security_household_employee_contributions * coefficient),
        (maximum_deduction))
```

## Artículo 19. Deducción autonómica por ayuda doméstica.

###### Artículo 19. Deducción autonómica por ayuda doméstica.

1\. La persona titular del hogar familiar, siempre que constituya su vivienda habitual, y que conste en la Tesorería General de la Seguridad Social por la afiliación en Andalucía al Sistema Especial del Régimen General de la Seguridad Social de Empleados del Hogar, podrá deducirse de la cuota íntegra autonómica del impuesto sobre la renta de las personas físicas la cantidad resultante de aplicar el 20 % del importe satisfecho en el periodo impositivo por cuenta del empleador o empleadora a la Seguridad Social correspondiente a la cotización de un empleado o empleada, con un límite máximo de 500 euros anuales, cuando concurra cualquiera de los siguientes requisitos en la fecha del devengo del impuesto:

a) Que la persona titular del hogar familiar, o, en su caso, su cónyuge o pareja inscrita en el Registro de Parejas de Hecho de la Comunidad Autónoma de Andalucía o en registros análogos de otras Administraciones públicas, sea madre o padre de hijos que den derecho al mínimo por descendientes y perciba rendimientos del trabajo o de actividades económicas.

En el supuesto de cónyuges o miembros integrantes de la pareja inscrita en el Registro de Parejas de Hecho de la Comunidad Autónoma de Andalucía o en registros análogos de otras Administraciones Públicas, ambos deberán percibir rendimientos del trabajo o de actividades económicas.

b) Que la persona titular del hogar familiar, o, en su caso, su cónyuge o pareja inscrita en el Registro de Parejas de Hecho de la Comunidad Autónoma de Andalucía o en registros análogos de otras Administraciones públicas, sea de edad igual o superior a 75 años.

2\. A los efectos de este artículo, se entenderá por titular del hogar familiar el previsto en la normativa reguladora del Sistema Especial del Régimen General de la Seguridad Social de Empleados del Hogar.

3\. Esta deducción será incompatible con la deducción autonómica regulada en el apartado 3 del artículo 18, cuando se trate de la misma persona empleada la que dé derecho a la aplicación de ambas deducciones.

4\. En el supuesto de cónyuges o miembros integrantes de la pareja inscrita en el Registro de Parejas de Hecho de la Comunidad Autónoma de Andalucía o en registros análogos de otras Administraciones públicas, se podrá aplicar la deducción indistintamente el titular del hogar familiar o su cónyuge o pareja de hecho.

El apartado 1 concede el 20 % de la cotización de un empleado o empleada del hogar, con el tope de 500
euros anuales, al titular del hogar familiar con afiliación en Andalucía y vivienda habitual, cuando
concurra la letra a) —hijos con derecho al mínimo por descendientes y rendimientos del trabajo o de
actividades económicas del titular y, si hay cónyuge o pareja, de los dos— o la letra b) —75 años o
más del titular o de su cónyuge o pareja a la fecha de devengo—; el apartado 3 la declara incompatible
con la deducción del art. 18.3 por la misma persona empleada y el apartado 4 permite aplicarla
indistintamente al titular o a su cónyuge o pareja.

```catala
scope AndaluciaHouseholdEmploymentDeduction:
  # Art. 19.1.b), art. 61.3.ª LIRPF y ADR 002: «de edad igual o superior a 75 años» se traduce en
  # `completed_age >= 75` en años cumplidos a la fecha de devengo (ADR 003 §1.3 y §2.4). El aniversario
  # del 29 de febrero se recorta al último día del mes (ADR 003 §2.2).
  definition title_holder_age equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: title_holder_birth_date
      -- reference_date: accrual_date
    }).completed_age

  # Art. 19.1.b): la edad del cónyuge o pareja solo existe si existe el cónyuge o la pareja, que es lo
  # que dice que `spouse_or_partner_birth_date` llegue con fecha (nota 7).
  definition spouse_or_partner_age equals
    match spouse_or_partner_birth_date with pattern
    -- Absent: Absent
    -- Present content partner_birth_date:
        Present content (output of Fiscal_types.CompletedAge with {
          -- birth_date: partner_birth_date
          -- reference_date: accrual_date
        }).completed_age

  # Art. 19.1.a), párrafo primero, y párrafo segundo: hijos con derecho al mínimo por descendientes y
  # rendimientos del trabajo o de actividades económicas del titular, y también los de su cónyuge o
  # pareja cuando lo haya («ambos deberán percibir», nota 8). Sin cónyuge ni pareja la fecha de
  # nacimiento llega `Absent` y el requisito se agota en el titular.
  definition work_income_requirement_met equals
    children_entitled_to_descendants_allowance
    and title_holder_work_or_business_income
    and (match spouse_or_partner_birth_date with pattern
         -- Absent: true
         -- Present content partner_birth_date: spouse_or_partner_work_or_business_income)

  # Art. 19.1.b): basta con que el titular o su cónyuge o pareja tenga 75 años o más a la fecha de
  # devengo.
  definition age_requirement_met equals
    title_holder_age >= 75
    or (match spouse_or_partner_age with pattern
        -- Absent: false
        -- Present content partner_age: partner_age >= 75)

  # Art. 19.1: «aplicar el 20 %», la fracción 0,20 en `decimal` sobre el importe satisfecho (ADR 003
  # §3.a y §3.c.1).
  definition coefficient equals 20%

  # Art. 19.1: «con un límite máximo de 500 euros anuales», tope único del contribuyente (nota 5).
  definition maximum_deduction equals $500.00

  # Art. 19.1: sin el título del hogar familiar con afiliación en Andalucía y vivienda habitual, o sin
  # ninguno de los dos requisitos de las letras a) y b), no hay derecho a la deducción.
  label no_right_to_household_employment_deduction_art_19
  definition household_employment_deduction equals $0

  # Art. 19.1: el 20 % de la cotización satisfecha por cuenta del empleador o empleadora, con el tope
  # de 500 euros anuales, cuando concurre la letra a) o la letra b). Un solo producto sobre `money`
  # redondea una vez al céntimo (ADR 003 §3.c.1 y §3.d.1) y el importe nunca es negativo (ADR 003
  # §4.1).
  label household_employment_deduction_art_19_1
  exception no_right_to_household_employment_deduction_art_19
  definition household_employment_deduction
  under condition household_family_title_holder_registered_in_andalusia
    and (work_income_requirement_met or age_requirement_met)
  consequence equals
    Money.max of $0,
      (Money.min of (social_security_household_employee_contributions * coefficient),
        (maximum_deduction))
```
