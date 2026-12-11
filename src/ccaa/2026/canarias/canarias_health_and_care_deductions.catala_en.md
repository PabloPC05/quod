> Module Canarias_health_and_care_deductions
> Using Fiscal_types

# W2-CA-17 — Deducciones por gasto de enfermedad, por familiares dependientes con discapacidad y por cuotas de empleados del hogar

Texto literal copiado sin modificar de `sources/ccaa/2026/canarias/BOC-j-2009-90008.md`
(`BOC-j-2009-90008`, commit `7951aeec6dd13c96af46133e271ba20e790e01e2`, fijado en
`sources/MANIFEST.json`): Decreto-Legislativo 1/2009, de 21 de abril, por el que se aprueba el Texto
Refundido de las disposiciones legales vigentes dictadas por la Comunidad Autónoma de Canarias en
materia de tributos cedidos. Se transcriben los tres bloques que el ticket fija para este módulo
—los artículos 16 ter, 16 quater y 16 quinquies— con la redacción vigente en 2026 y se omiten las
notas `<small>` de consolidación del BOE, que no forman parte del texto articulado y que se resumen
aquí por artículo: el art. 16 ter.1 y 4 se deben, con efectos de 1 de enero de 2025, a la
disposición final 11.15 de la Ley 9/2025, de 23 de diciembre, con efectos desde el 1 de enero de 2024
a la disposición final 10.19 de la Ley 5/2024, de 26 de diciembre, su apartado 3 a la disposición
final 7.5 de la Ley 19/2019, de 30 de diciembre, y el artículo entero se añadió, con efectos desde el
1 de enero de 2017, por la disposición final 8.13 de la Ley 7/2017, de 27 de diciembre; el art. 16
quater, con efectos de 1 de enero de 2025, a la disposición final 11.16 de la Ley 9/2025, con efectos
desde el 1 de enero de 2024 al art. 1.3 del Decreto-ley 1/2025, de 3 de febrero y a la disposición
final 10.20 de la Ley 5/2024, y se añadió, con los mismos efectos de 2017, por la disposición final
8.14 de la Ley 7/2017; y el art. 16 quinquies se añadió, con efectos desde el 1 de enero de 2024, por
la disposición final 10.21 de la Ley 5/2024. La norma no tiene redacción con efectos 1 de enero de
2027 en el cuerpo: `source_effective_date` es 2026-01-01 y la última actualización del `MANIFEST` es
de 2026-08-14.

Los tres *scopes* del módulo son la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/canarias.json`, ticket `W2-CA-17`; artículos: Canarias 16 ter, Canarias 16
quater, Canarias 16 quinquies; huella
`d5b438711cd0381640ee244fbdd5e525f651d54f443bca81d1f06fb56d9750af`) y se reproducen aquí sin
cambios:

```catala-metadata
declaration scope CanariasIllnessExpenseDeduction:
  # Art. 16 ter.1: el 12 % de los gastos y honorarios profesionales médicos o sanitarios y el
  # 12 % de los gastos en aparatos y complementos que suplan deficiencias físicas.
  input medical_expenses content money
  input medical_devices_expenses content money
  # Art. 16 ter.1, párrafo cuarto: límite anual de 500 euros en tributación individual y 700
  # en conjunta, incrementado en 100 euros en individual si el contribuyente es mayor de 65
  # años o tiene una discapacidad igual o superior al 65 %.
  input taxpayer_completed_age content integer
  input taxpayer_disability_level content Fiscal_types.DisabilityLevel
  input filing_mode content Fiscal_types.FilingMode
  # Art. 16 ter.4: por encima de 46.455 euros en individual o 61.770 en conjunta «el importe
  # de la deducción tendrá un límite anual de 150 euros».
  input general_tax_base content money
  input savings_tax_base content money
  internal income_limit_met content boolean
  internal annual_limit content money
  internal deduction_before_limit content decimal
  output illness_expense_deduction content money

declaration scope CanariasDisabledDependentDeduction:
  # Art. 16 quater.1: 600 euros por cada ascendiente o descendiente con discapacidad igual o
  # superior al 65 % que genere el derecho al mínimo por discapacidad.
  input disabled_dependants_count content integer
  # Art. 16 quater.4: el 20 % de las cuotas a la Seguridad Social de la persona empleada del
  # hogar, con el límite de 500 euros anuales por contribuyente, cuando la persona con
  # discapacidad necesita ayuda de terceras personas y genera el mínimo por ese concepto.
  # El tope es propio de esta deducción y no se comparte con el del art. 16 quinquies.1: las
  # dos son compatibles sobre las mismas cuotas (ADR 006 §3).
  input household_employee_contributions content money
  input disabled_dependant_requires_assistance content boolean
  # Art. 16 quater.2: renta no superior a 46.455 euros (61.770 en conjunta).
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal dependants_deduction content decimal
  internal assistance_contributions_deduction content decimal
  output disabled_dependent_deduction content money

declaration scope CanariasHouseholdEmployeeContributionsDeduction:
  # Art. 16 quinquies.1: el 20 % de las cuotas a la Seguridad Social de la persona empleada
  # del hogar, con un máximo de 500 euros anuales con independencia del número de personas
  # contratadas (y, según el Manual de Renta 2025, por contribuyente).
  input household_employee_contributions content money
  # Art. 16 quinquies.2: derecho al mínimo por descendientes con rendimientos del trabajo o
  # de actividades económicas, edad igual o superior a 75 años, o más de 65 años con
  # discapacidad.
  input entitled_to_descendants_allowance content boolean
  input receives_employment_or_business_income content boolean
  input taxpayer_completed_age content integer
  input taxpayer_disability_level content Fiscal_types.DisabilityLevel
  internal requirements_met content boolean
  internal contributions_deduction content decimal
  output household_employee_contributions_deduction content money
```

## Artículo 16 ter. Deducción por gasto de enfermedad.

## Artículo 16 ter. Deducción por gasto de enfermedad.

1\. Los contribuyentes podrán deducir un 12% de los gastos y honorarios profesionales abonados durante el periodo impositivo por la prestación de servicios realizada por quienes tengan la condición de profesionales médicos o sanitarios, excepto farmacéuticos, conforme a lo dispuesto en los artículos 2 y 3 de la Ley 44/2003, de 21 de noviembre, de ordenación de las profesiones sanitarias, por motivo de la prevención, diagnóstico y tratamiento de enfermedades, salud dental, embarazo y nacimiento de hijos, accidentes e invalidez, tanto propios como de las personas que se incluyan en el mínimo familiar.

En ningún caso se incluye la asistencia con fines estéticos, excepto cuando constituyan la reparación de daños causados por accidentes o intervenciones que afecten a las personas y los tratamientos destinados a la identidad sexual. Tampoco se integrarán en la base de la deducción las primas satisfechas por seguros médicos ni el importe de las prestaciones médicas que sean reintegrables por la Seguridad Social o las entidades que la sustituyan.

Los contribuyentes podrán deducir un 12% de los gastos en la adquisición de aparatos y complementos, incluidas las gafas graduadas y las lentillas, que por sus características objetivas solo puedan destinarse a suplir las deficiencias físicas de las personas.

Esta deducción tendrá un límite anual de 500 euros en tributación individual y 700 euros en tributación conjunta. Estos límites se incrementarán en 100 euros en tributación individual cuando el contribuyente sea una persona mayor de 65 años o con discapacidad y acredite un grado de discapacidad igual o superior al 65%.

2\. La base de esta deducción estará constituida por las cantidades justificadas con factura.

La factura deberá cumplir todas las condiciones establecidas en el reglamento por el que se regulan las obligaciones de facturación, aprobado por el Real Decreto 1619/2012, de 30 de noviembre. La factura recibida por el contribuyente deberá conservarse durante el plazo de prescripción.

3\. Cuando se trate de gastos y honorarios abonados a profesionales médicos o sanitarios, la aplicación de la deducción queda condicionada a la declaración por parte del contribuyente del número de identificación fiscal del prestador de cada servicio y de su importe anual.

4\. Tendrán derecho a la aplicación de esta deducción los contribuyentes que no hayan obtenido rentas en el periodo impositivo en el que se origina el derecho a la deducción por importe superior a 46.455 euros; y, en el supuesto de tributación conjunta, cuando la unidad familiar no haya obtenido rentas por importe superior a 61.770 euros.

Para contribuyentes que hayan obtenido rentas superiores a 46.455 en tributación individual o superiores a 61.770 euros en el supuesto de tributación conjunta, el importe de la deducción tendrá un límite anual de 150 euros.

El apartado 1 fija dos bases distintas —«los gastos y honorarios profesionales» y «los gastos en la
adquisición de aparatos y complementos»—, cada una al 12 %, y un solo tope anual para el conjunto del
artículo: 500 euros en tributación individual, 700 en conjunta y 100 euros más en la individual
cuando el contribuyente es mayor de 65 años o tiene un grado de discapacidad igual o superior al
65 % (nota 1). El apartado 4 añade un tope de 150 euros para quien supera los umbrales de renta, que
sustituye al del apartado 1 y no se le suma (nota 2). La base llega con factura y sin las
exclusiones del párrafo segundo; el módulo no las recalcula (ADR 003 §4.2).

```catala
scope CanariasIllnessExpenseDeduction:
  # Contrato de las entradas. Las entrega el llamador y el módulo no las recalcula (ADR 003 §4.2):
  # -- medical_expenses: gastos y honorarios profesionales abonados en el periodo a quienes tienen la
  #    condición de profesionales médicos o sanitarios —excepto farmacéuticos— por prevención,
  #    diagnóstico y tratamiento de enfermedades, salud dental, embarazo y nacimiento de hijos,
  #    accidentes e invalidez, propios o del mínimo familiar, justificados con factura y sin la
  #    asistencia estética, las primas de seguros médicos ni las prestaciones reintegrables
  #    (art. 16 ter.1, párrafos primero a tercero, y .2).
  # -- medical_devices_expenses: gastos en aparatos y complementos —gafas graduadas y lentillas
  #    incluidas— que por sus características objetivas solo puedan destinarse a suplir deficiencias
  #    físicas de las personas (art. 16 ter.1, párrafo tercero).
  # -- taxpayer_completed_age: edad cumplida a la fecha de devengo, calculada por el llamador con
  #    `Fiscal_types.CompletedAge` (art. 61.3.ª LIRPF y ADR 002). «Mayor de 65 años» es `>= 65`
  #    (ADR 003 §1.3): quien cumple 65 años el 31 de diciembre ya suma el incremento.
  # -- taxpayer_disability_level: grado reconocido del contribuyente; «igual o superior al 65%» es el
  #    nivel `AtLeast65` de `Fiscal_types.DisabilityLevel` (art. 16 ter.1, párrafo cuarto).
  # -- filing_mode: `Individual` o `Joint`; el texto fija 500 euros en individual y 700 en conjunta.
  # -- general_tax_base y savings_tax_base: las bases imponibles general y del ahorro que el art. 17
  #    del texto refundido llama «renta» (arts. 48 y 49 LIRPF, W1-13), con su signo.

  # Art. 16 ter.1: «podrán deducir un 12%» de los gastos y honorarios y «un 12%» de los aparatos y
  # complementos. Cada sumando se acota en `$0` por separado —una cantidad abonada negativa es una
  # entrada fuera de dominio, clase `negative_money` del ticket— y la suma y el tipo se componen en
  # `decimal`, de modo que el único redondeo sea la conversión final a `money` (ADR 003 §4.1 y §3.d).
  definition deduction_before_limit equals
    12% * ((decimal of (Money.max of $0, medical_expenses))
           + (decimal of (Money.max of $0, medical_devices_expenses)))

  # Art. 16 ter.4 y art. 17: el derecho se conserva mientras el contribuyente «no hayan obtenido
  # rentas ... por importe superior a 46.455 euros» y, «en el supuesto de tributación conjunta,
  # cuando la unidad familiar no haya obtenido rentas por importe superior a 61.770 euros». La renta
  # es la base imponible general más la del ahorro (art. 17) y la comparación es exacta en `money`
  # (ADR 003 §3.b): «no ... superior a» es `<=`, así que el umbral exacto conserva el tope del
  # apartado 1 y el céntimo de más pasa al de 150 euros (ADR 003 §1.1). Las bases no se recortan: una
  # base negativa cumple el límite y la ley no manda acotarla (ADR 003 §4.1).
  definition income_limit_met equals
    (general_tax_base + savings_tax_base)
      <= (if filing_mode = Individual then $46,455.00 else $61,770.00)

  # Art. 16 ter.1, párrafo cuarto: «un límite anual de 500 euros en tributación individual y 700 euros
  # en tributación conjunta», con «100 euros» más «en tributación individual cuando el contribuyente
  # sea una persona mayor de 65 años o con discapacidad y acredite un grado de discapacidad igual o
  # superior al 65%». El incremento es solo de la individual —la conjunta se queda en 700 euros
  # aunque el contribuyente supere los 65 años— y su condición es disyuntiva: basta la edad o el
  # grado (nota 1). El art. 16 ter.4 rebaja el tope a «150 euros» cuando la renta supera el umbral y
  # ese tope sustituye al del apartado 1.
  definition annual_limit equals
    if income_limit_met then
      if filing_mode = Joint then $700.00
      else
        if taxpayer_completed_age >= 65 or taxpayer_disability_level = AtLeast65 then $600.00
        else $500.00
    else $150.00

  # Art. 16 ter.1 y .4: el 12 % de la base, acotado en el tope anual que resulte. La deducción en
  # cuota se acota en `$0` (ADR 003 §4.1) y la conversión de la cadena `decimal` a `money` es única,
  # antes del tope (ADR 003 §3.d).
  definition illness_expense_deduction equals
    Money.max of $0, (Money.min of annual_limit, ($1.00 * deduction_before_limit))
```

## Artículo 16 quater. Deducción por familiares dependientes con discapacidad.

## Artículo 16 quater. Deducción por familiares dependientes con discapacidad.

1\. Los contribuyentes que tengan derecho a la aplicación del mínimo por discapacidad de descendientes o ascendientes conforme a la normativa estatal del impuesto sobre la renta de las personas físicas, siempre que tales descendientes o ascendientes tuvieran una discapacidad igual o superior al 65%, podrán deducirse de la cuota íntegra autonómica la cantidad de 600 euros por persona con discapacidad.

2\. Esta deducción no se aplicará cuando el contribuyente haya obtenido rentas en el periodo impositivo en el que se origina el derecho a la deducción por importe superior a 46.455 euros; en el supuesto de tributación conjunta, cuando la unidad familiar haya obtenido rentas por importe superior a 61.770 euros.

3\. Cuando varios contribuyentes tengan derecho a la aplicación de la deducción prevista en el presente artículo, se estará a las reglas del prorrateo, convivencia y demás límites previstos en la normativa estatal del impuesto sobre la renta de las personas físicas.

4\. Asimismo, cuando se acredite que las personas con discapacidad necesitan ayuda de terceras personas y generen derecho a la aplicación del mínimo en concepto de gastos de asistencia, conforme a la normativa estatal reguladora del impuesto sobre la renta de las personas físicas, el contribuyente podrá deducirse de la cuota íntegra autonómica la cantidad resultante de aplicar el 20% de las cantidades satisfechas en el periodo impositivo por las cuotas a la Seguridad Social de un trabajador incluido en el Sistema Especial del Régimen General de la Seguridad Social de Empleados del Hogar, con el límite de 500 euros anuales por contribuyente.

Las cuotas satisfechas se atribuirán íntegramente al contribuyente que figure como empleador salvo que se trate de matrimonios en régimen de gananciales, en cuyo caso se atribuirán a los cónyuges por partes iguales. Se deberá consignar en la autoliquidación el número de identificación fiscal o número de identidad de extranjero del empleado que genera el derecho a esta deducción.

El artículo concede 600 euros por persona con discapacidad (apartado 1) y, además, el 20 % de las
cuotas a la Seguridad Social de la persona empleada del hogar con el tope propio de 500 euros
(apartado 4), sin que el capítulo declare las dos incompatibles: son acumulables sobre las mismas
cuotas y cada una lleva su tope (ADR 006 §3 y nota 3). El apartado 2 retira «esta deducción» —las
dos— cuando la renta supera los umbrales (nota 4). El prorrateo del apartado 3 llega resuelto en el
recuento de personas, que es un dato del llamador (nota 5).

```catala
scope CanariasDisabledDependentDeduction:
  # Contrato de las entradas (ADR 003 §4.2):
  # -- disabled_dependants_count: número de ascendientes o descendientes con discapacidad igual o
  #    superior al 65 % que generan el mínimo por discapacidad de los arts. 58, 59 y 60 LIRPF
  #    (art. 16 quater.1), con el prorrateo del apartado 3 ya aplicado por el llamador (nota 5).
  # -- household_employee_contributions: cuotas a la Seguridad Social del Sistema Especial del
  #    Régimen General de Empleados del Hogar satisfechas en el periodo, ya atribuidas al
  #    contribuyente conforme al párrafo segundo del art. 16 quater.4.
  # -- disabled_dependant_requires_assistance: acredita que la persona con discapacidad «necesitan
  #    ayuda de terceras personas y generen derecho a la aplicación del mínimo en concepto de gastos
  #    de asistencia» (art. 16 quater.4, párrafo primero).
  # -- general_tax_base y savings_tax_base: bases imponibles general y del ahorro (arts. 48 y 49
  #    LIRPF), que son la «renta» del art. 17.
  # -- filing_mode: `Individual` o `Joint`; fija el umbral de renta del art. 16 quater.2.

  # Art. 16 quater.2 y art. 17: la deducción «no se aplicará cuando el contribuyente haya obtenido
  # rentas ... por importe superior a 46.455 euros; en el supuesto de tributación conjunta, cuando la
  # unidad familiar haya obtenido rentas por importe superior a 61.770 euros». La renta es la suma de
  # las dos bases (art. 17), la comparación es exacta en `money` (ADR 003 §3.b) y «superior a» deja el
  # importe exacto dentro del derecho (ADR 003 §1.1). Las bases conservan su signo (ADR 003 §4.1).
  definition income_limit_met equals
    (general_tax_base + savings_tax_base)
      <= (if filing_mode = Individual then $46,455.00 else $61,770.00)

  # Art. 16 quater.1: «la cantidad de 600 euros por persona con discapacidad». El recuento se acota
  # en 0 —un número negativo de personas es una entrada fuera de dominio— y el producto se arrastra
  # en `decimal` para que la conversión a `money` sea única (ADR 003 §3.d).
  definition dependants_deduction equals
    600.0 * (decimal of (Integer.max of (disabled_dependants_count, 0)))

  # Art. 16 quater.4: «la cantidad resultante de aplicar el 20% de las cantidades satisfechas en el
  # periodo impositivo por las cuotas a la Seguridad Social». La cuota se acota en `$0` (entrada fuera
  # de dominio, clase `negative_money` del ticket) y el producto se arrastra en `decimal`; el tope de
  # 500 euros y la condición de ayuda de terceras personas se aplican al convertir, para que el
  # porcentaje no pierda céntimos por el camino (ADR 003 §3.d y §4.1). Sin la acreditación del
  # párrafo primero no hay importe que sumar.
  definition assistance_contributions_deduction equals
    if disabled_dependant_requires_assistance then
      20% * (decimal of (Money.max of $0, household_employee_contributions))
    else 0.0

  # Art. 16 quater.1 y .4: la deducción del artículo suma dos magnitudes legales distintas —600 euros
  # por persona y el 20 % de las cuotas con su tope de 500 euros—, cada una convertida a `money` una
  # sola vez y acotada en `$0` por separado (ADR 003 §3.c.2 y §4.1). El tope de 500 euros es propio de
  # esta deducción y no se comparte con el del art. 16 quinquies.1: el capítulo no las declara
  # incompatibles y el art. 18.2 habla de «un mismo bien», que no son unas cuotas (ADR 006 §3). Cuando
  # la renta supera el umbral del apartado 2 no queda ninguna de las dos, porque el precepto retira
  # «esta deducción» (nota 4).
  definition disabled_dependent_deduction equals
    if income_limit_met then
      (Money.min of $500.00, (Money.max of $0, ($1.00 * assistance_contributions_deduction)))
      + (Money.max of $0, ($1.00 * dependants_deduction))
    else $0.00
```

## Artículo 16 quinquies. Deducción por cuotas satisfechas a la Seguridad Social por la contratación de empleados o empleadas de hogar.

## Artículo 16 quinquies. Deducción por cuotas satisfechas a la Seguridad Social por la contratación de empleados o empleadas de hogar.

1\. Los contribuyentes podrán deducir un 20 % de las cantidades satisfechas en el periodo impositivo por las cuotas a la Seguridad Social de un trabajador incluido en el Sistema Especial para Empleados del Hogar del Régimen General de la Seguridad Social, correspondiente a la cotización anual de un empleado o empleada del hogar familiar, que constituya la vivienda habitual del empleador o empleadora.

El importe máximo de la deducción no podrá superar los 500 euros anuales, con independencia del número de personas contratadas.

2\. Solo tendrán derecho a la aplicación de esta deducción cualquiera de los siguientes contribuyentes:

a) Los contribuyentes que a la fecha de devengo del impuesto tengan derecho a la aplicación del mínimo por descendientes regulado en la normativa del impuesto sobre la renta de las personas físicas, siempre que perciban rendimientos del trabajo o de actividades económicas.

b) Los contribuyentes que tengan una edad igual o superior a 75 años.

c) Los contribuyentes mayores de 65 años si tienen la consideración de personas con discapacidad física, orgánica o sensorial con un grado igual o superior al 65 por 100 o con discapacidad cognitiva, psicosocial, intelectual o del desarrollo con un grado igual o superior al 33 %.

3\. Las cuotas satisfechas se atribuirán íntegramente al contribuyente que figure como empleador salvo que se trate de matrimonios en régimen de gananciales, en cuyo caso se atribuirán a los cónyuges por partes iguales.

4\. La aplicación de la deducción queda condicionada a la declaración por parte del contribuyente del número de identificación fiscal o número de identidad de extranjero del trabajador incluido en el Sistema Especial para Empleados del Hogar del Régimen General de la Seguridad Social que genera el derecho a esta deducción.

El apartado 1 concede el 20 % de las cuotas con un tope de 500 euros anuales «con independencia del
número de personas contratadas» —y, según el Manual de Renta 2025, por contribuyente—. El apartado 2
enumera las tres vías de acceso: la letra a) acumula dos requisitos con `and` y las letras b) y c) son
alternativas, de modo que la condición es una disyuntiva de tres ramas (nota 6). Este artículo no
tiene límite de renta: el tope es la cuantía y nada más (nota 3).

```catala
scope CanariasHouseholdEmployeeContributionsDeduction:
  # Contrato de las entradas (ADR 003 §4.2):
  # -- household_employee_contributions: cuotas a la Seguridad Social del Sistema Especial para
  #    Empleados del Hogar del Régimen General correspondientes a la cotización anual de la persona
  #    empleada del hogar familiar que constituya la vivienda habitual del empleador o empleadora, ya
  #    atribuidas al contribuyente conforme al apartado 3.
  # -- entitled_to_descendants_allowance: derecho a la aplicación del mínimo por descendientes a la
  #    fecha de devengo (art. 16 quinquies.2.a).
  # -- receives_employment_or_business_income: percibe rendimientos del trabajo o de actividades
  #    económicas (art. 16 quinquies.2.a).
  # -- taxpayer_completed_age: edad cumplida a la fecha de devengo, calculada por el llamador con
  #    `Fiscal_types.CompletedAge` (art. 61.3.ª LIRPF y ADR 002). «Igual o superior a 75 años» es
  #    `>= 75` y «mayores de 65 años» es `>= 65` (ADR 003 §1.3).
  # -- taxpayer_disability_level: grado reconocido; la letra c) exige «igual o superior al 65 por 100»
  #    en la discapacidad física, orgánica o sensorial y «igual o superior al 33 %» en la cognitiva,
  #    psicosocial, intelectual o del desarrollo, que son los niveles `AtLeast65` y `Between33And65`
  #    de `Fiscal_types.DisabilityLevel` (nota 6).

  # Art. 16 quinquies.2: «Solo tendrán derecho a la aplicación de esta deducción cualquiera de los
  # siguientes contribuyentes». La letra a) acumula sus dos requisitos con `and`; las letras b) y c)
  # son vías alternativas y dan acceso a la misma deducción, así que la condición es una disyuntiva
  # de tres ramas y no tres `exception` hermanas, que saltarían en `Conflict` cuando concurren dos
  # (AGENTS.md §1.2). La discapacidad de la letra c) se reconoce por el nivel del grado: cualquiera
  # de los dos niveles de `DisabilityLevel` alcanza el 33 % que la letra pide como mínimo.
  definition requirements_met equals
    (entitled_to_descendants_allowance and receives_employment_or_business_income)
    or taxpayer_completed_age >= 75
    or (taxpayer_completed_age >= 65
        and (taxpayer_disability_level = AtLeast65
             or taxpayer_disability_level = Between33And65))

  # Art. 16 quinquies.1: «podrán deducir un 20 % de las cantidades satisfechas en el periodo
  # impositivo por las cuotas a la Seguridad Social». La cuota se acota en `$0` (clase
  # `negative_money` del ticket) y el porcentaje se arrastra en `decimal` para que el único redondeo
  # sea la conversión a `money` (ADR 003 §3.d y §4.1).
  definition contributions_deduction equals
    20% * (decimal of (Money.max of $0, household_employee_contributions))

  # Art. 16 quinquies.1: el 20 % de la cuota, «con un máximo de 500 euros anuales, con independencia
  # del número de personas contratadas». El tope es propio de esta deducción y no se comparte con el
  # del art. 16 quater.4: las dos son compatibles sobre las mismas cuotas y su suma queda solo sujeta
  # al límite de la cuota íntegra autonómica del art. 18.1 (ADR 006 §3). Sin ninguno de los supuestos
  # del apartado 2 no hay derecho y la deducción es `$0` (ADR 003 §4.1).
  definition household_employee_contributions_deduction equals
    if requirements_met then
      Money.min of $500.00, (Money.max of $0, ($1.00 * contributions_deduction))
    else $0.00
```

## Notas de modelado

1. **Art. 16 ter.1: un solo tope para las dos bases del 12 %.** El párrafo cuarto enuncia «Esta
   deducción tendrá un límite anual» después de haber fijado los dos porcentajes, de modo que el
   tope de 500 o 700 euros es del conjunto y no de cada base. El incremento de 100 euros es solo de
   la tributación individual y su condición es disyuntiva (edad **o** grado): la conjunta se queda
   en 700 euros. `completed_age >= 65` es la lectura de «mayor de 65 años» del ADR 002 y del ADR 003
   §1.3.
2. **Art. 16 ter.4: el tope de 150 euros sustituye al del apartado 1.** El párrafo dice «el importe
   de la deducción tendrá un límite anual de 150 euros» para quien supera los umbrales de renta, no
   que se le sume nada: el módulo devuelve el menor entre el 12 % de la base y ese tope, sin aplicar
   el de 500, 600 o 700 euros, que ya no rige para él.
3. **Arts. 16 quater.4 y 16 quinquies.1: dos deducciones del 20 % compatibles sobre las mismas
   cuotas.** Ninguna de las dos es alternativas de la otra, el capítulo no las declara incompatibles
   y el art. 18.2 se refiere a «un mismo bien», que no son unas cuotas a la Seguridad Social. Cada
   *scope* calcula el 20 % de las cuotas con su propio tope de 500 euros y el módulo no reparte un
   tope común (ADR 006 §3, pendiente de contraste con Renta WEB).
4. **Art. 16 quater.2: el límite de renta retira la deducción del artículo entero.** El apartado 2
   dice «Esta deducción no se aplicará» y el artículo contiene las dos cuantías —los 600 euros por
   persona del apartado 1 y el 20 % de las cuotas del apartado 4—, así que la renta alta deja la
   salida en `$0` para las dos. A diferencia del art. 16 ter.4, aquí no hay tope reducido: no hay
   derecho.
5. **Art. 16 quater.3: el prorrateo entra como recuento del llamador.** Las «reglas del prorrateo,
   convivencia y demás límites previstos en la normativa estatal» son los arts. 61 y 81 a 83 del
   RIRPF, que no están fijados para este ticket: el módulo recibe `disabled_dependants_count` ya
   prorrateado y documenta el contrato (ADR 003 §4.2). Un recuento negativo es una entrada fuera de
   dominio y se acota en 0.
6. **Art. 16 quinquies.2: tres vías alternativas y una sola deducción.** La letra a) exige derecho
   al mínimo por descendientes **y** rendimientos del trabajo o de actividades económicas; las
   letras b) y c) no exigen nada más que la edad —y, en la c), el grado de discapacidad junto a los
   65 años—. Las tres abren la misma deducción, por eso se modelan como una disyuntiva y no como
   `exception` encadenadas (AGENTS.md §1.2). Los grados del `DisabilityLevel` cubren los dos umbrales
   de la letra c) —33 % y 65 %— sin necesidad de un tipo nuevo.
7. **Art. 16 quinquies: no hay límite de renta.** El artículo no tiene cláusula de renta como el
   art. 16 ter.4 o el art. 16 quater.2, y el módulo no la inventa: la deducción solo depende de las
   cuotas satisfechas y de los requisitos del apartado 2.
8. **Redondeo.** El porcentaje, la suma de bases y los topes se componen en `decimal` y se convierten
   a `money` una sola vez, por magnitud legal (ADR 003 §3.c.2 y §3.d). Las dos magnitudes del
   art. 16 quater —los 600 euros por persona y el 20 % de las cuotas— son importes legales distintos,
   cada uno con su conversión.
