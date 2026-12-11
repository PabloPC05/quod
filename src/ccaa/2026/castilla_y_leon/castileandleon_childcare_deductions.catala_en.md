> Module CastileAndLeon_childcare_deductions
> Using Fiscal_types

# W2-CL-06 — Deducción por cuidado de hijos menores: persona empleada del hogar y guarderías

El art. 5.1 de la Ley de Castilla y León ofrece al contribuyente que deja a sus hijos menores al
cuidado de una persona empleada del hogar o en guarderías o centros escolares **dos alternativas**
—el 30 por 100 de lo satisfecho a la persona empleada, con el tope de 322 euros, o el 100 por 100
de los gastos de las escuelas y guarderías inscritas en el registro de conciliación, con el tope de
1.320 euros— y cada una tiene su `scope`, porque la letra a) no lleva ningún concepto que la letra
b) reciba (la persona empleada del hogar frente al centro inscrito) y la letra b) tiene una
minoración por el incremento de la deducción estatal por maternidad que la letra a) no menciona. El
`scope` calcula y publica el importe de su letra; la opción por una u otra, la aplicación a la cuota
líquida autonómica y la suma con el resto de deducciones son del ticket de cierre de la comunidad.

Texto literal copiado sin modificar de `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md`
(norma `CCAA_CASTILLA_Y_LEON` del `sources/MANIFEST.json`, commit
`fc8b325b6bc25f43f1be19f97fd7af0dec512274`), líneas 274 a 290 para el art. 5.1 y 474, 500 y 504
para los apartados 1 y 3.a) y 3.c) del art. 10. Se omiten las notas `<small>` de consolidación
(historial de reformas), que no forman parte del texto articulado (`sources/README.md`).

Decisiones de modelado que la letra no cierra y que se aplican aquí:

1. **Los requisitos del párrafo cuarto son derecho a la deducción, no datos del importe.** La edad
   menor de cuatro años a la fecha de devengo, el alta de los progenitores en el régimen
   correspondiente de la Seguridad Social o Mutualidad —con la actividad por cuenta propia o ajena
   que la motiva— y el alta de la persona empleada del hogar en el Sistema Especial de Empleados de
   Hogar son circunstancias personales que el art. 61.3.ª LIRPF ancla al devengo y que el
   `sources/` fijado no convierte en datos calculables: entran como hechos acreditados del llamador
   y el contrato de cada entrada dice con qué cita los resuelve (ADR 003 §4.2).
2. **La incompatibilidad del art. 10.3.c) apaga el derecho, no el importe.** El precepto excluye
   de las deducciones de los arts. 4 y 5 a quien optó por las ayudas de la Junta de Castilla y León
   de análoga naturaleza y las obtuvo, y el «Bono Concilia» y las ayudas por reducción de jornada y
   excedencia no son de análoga naturaleza (Manual de Renta 2025): el dato booleano entra ya
   depurado y no hay aquí una regla que niegue a otra ni un `Conflict` que silenciar (`AGENTS.md`
   §1.2).
3. **El límite de renta del art. 10.1 es una condición de derecho y se calcula aquí.** El precepto
   da la fórmula —«base imponible total, menos el mínimo personal y familiar»—, y el art. 10.2.h) e
   i) dicen qué es cada término: base imponible general más base imponible del ahorro, y el mínimo
   estatal. Las dos bases pueden ser negativas y el módulo las conserva (ADR 003 §4.1); una resta
   negativa se comporta como cualquier importe por debajo del techo. «Supere» es `>` (ADR 003 §1.1),
   así que los 18.900 euros exactos —31.500 en conjunta— conservan el derecho y el céntimo
   siguiente lo pierde.
4. **El art. 10.3.a) prorratea las cantidades satisfechas, y el tope legal no se reparte.** La
   spec congelada lo dice con esas palabras —«las cantidades satisfechas se prorratean por partes
   iguales entre los contribuyentes con derecho, respetando en todo caso el límite máximo»—, de modo
   que el reparto se aplica a la base (lo que cada declarante pagó) y el tope de 322 o de 1.320
   euros se aplica al resultado de cada declaración. El divisor se acota con
   `Integer.max of (n, 1)` para que un cero o un negativo fuera de la precondición no lleguen al
   denominador (ADR 003 §4.4), y la fracción resultante está en `[0, 1]` por construcción (ADR 003
   §3.e.2).
5. **El párrafo último del art. 5.1 se lee como un tope del gasto efectivo.** La deducción, el
   incremento estatal por maternidad y las ayudas públicas percibidas «no podrá superar, para el
   mismo ejercicio, el importe total del gasto efectivo del mismo», y si lo supera «se minorará el
   importe máximo de la deducción en la cuantía necesaria»: el tope se aplica a la parte del gasto
   que corresponde a este declarante, que es el gasto que su declaración puede acreditar, y el
   importe no baja de cero.
6. **El incremento del art. 81.2 LIRPF minora el importe y reduce el tope en la misma cuantía.** El
   párrafo segundo del art. 5.1 dice las dos cosas —«el importe de la misma minorará la cuantía
   determinada conforme al párrafo anterior» y «el límite de 1.320 euros se verá reducido en la
   cantidad a que el contribuyente tuviera derecho por la deducción estatal»—, y las dos se cumplen
   a la vez: `min(100 % del gasto, 1.320) − incremento` es idéntico a
   `min(100 % del gasto − incremento, 1.320 − incremento)` en todo el dominio, de modo que no hay
   aquí dos lecturas en conflicto sino una sola magnitud con su tope ya minorado.
7. **Una sola conversión a `money` por magnitud legal (ADR 003 §3.d.1).** El reparto, el porcentaje
   del 30 o del 100 por 100, la minoración del incremento estatal y el tope del gasto efectivo se
   componen en `decimal` y se convierten a `money` una única vez. Los topes legales de 322 y 1.320
   euros y el importe del incremento estatal son importes que la ley nombra, así que se restan en
   `money`, que es exacto al céntimo (ADR 003 §3.b).
8. **El suelo en `$0` cubre los datos fuera de dominio.** Una cantidad satisfecha, un incremento
   estatal, la deducción del otro progenitor o unas ayudas públicas negativas no están en el dominio
   del llamador (ADR 003 §4.4) y no pueden ni inflar la deducción ni volverla negativa: los
   sustraendos se acotan en `$0` y la salida también, porque una deducción en cuota es una
   minoración (ADR 003 §4.1).

## Texto literal

### Artículo 5. Deducciones por cuidado de hijos menores. Apartado 1.

1\. Los contribuyentes que por motivos de trabajo, por cuenta propia o ajena, tengan que dejar a sus hijos menores al cuidado de una persona empleada de hogar o en guarderías o centros escolares, podrán optar por deducirse una de las siguientes cantidades:

a) El 30 por 100 de las cantidades satisfechas en el período impositivo a la persona empleada del hogar, con el límite máximo de 322 euros.

b) El 100 por 100 de los gastos satisfechos de preinscripción y de matrícula, así como los gastos de asistencia en horario general y ampliado y los gastos de alimentación, siempre que se hayan producido por meses completos, en escuelas infantiles, centros y guarderías infantiles de la Comunidad de Castilla y León, inscritas en el registro de centros para la conciliación de la vida familiar y laboral, con el límite máximo de 1.320 euros.

En el supuesto de que el contribuyente tuviera derecho al incremento de la deducción estatal por maternidad a que se refiere el artículo 81.2 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, el importe de la misma minorará la cuantía determinada conforme al párrafo anterior. En este supuesto, el límite de 1.320 euros se verá reducido en la cantidad a que el contribuyente tuviera derecho por la deducción estatal.

Para la aplicación de esta deducción, deberán concurrir los siguientes requisitos:

a) Que a la fecha de devengo del impuesto los hijos a los que sea de aplicación el mínimo por descendiente tuvieran menos de 4 años de edad.

b) Que los progenitores que tienen derecho a la aplicación del mínimo por descendiente respecto a los hijos que cumplen los requisitos de la letra a) realicen una actividad por cuenta propia o ajena, por la cual estén dados de alta en el régimen correspondiente de la Seguridad Social o Mutualidad.

c) Que, en el supuesto de que la deducción sea aplicable por gastos de custodia por una persona empleada del hogar, ésta esté dada de alta en el Sistema Especial de Empleados de Hogar del Régimen General de la Seguridad Social.

El importe total de la deducción aplicada por ambos progenitores, más el importe en su caso, del incremento de la deducción estatal por maternidad, más la cuantía de las ayudas públicas percibidas por este concepto no podrá superar, para el mismo ejercicio, el importe total del gasto efectivo del mismo. En el caso de que el importe de todas las deducciones y ayudas públicas mencionadas superase el gasto satisfecho por la guardería, se minorará el importe máximo de la deducción en la cuantía necesaria.

### Artículo 10. Normas comunes en la aplicación de las deducciones. Apartado 1.

1\. Las deducciones reguladas en este capítulo, salvo las previstas en los artículos 3, 4, artículo 7 (apartado 2 y 3), artículo 8 y artículo 9 [letras f) y g)], no serán de aplicación a los contribuyentes cuya base imponible total, menos el mínimo personal y familiar, supere la cuantía de 18.900 euros en tributación individual o 31.500 euros en el caso de tributación conjunta.

### Artículo 10. Apartado 3. Letras a) y c).

a) Cuando exista más de un contribuyente con derecho a practicar las deducciones establecidas en los artículos 3 a 5, ambos incluidos, el importe de las mismas se prorrateará en la declaración de cada uno de ellos.

c) Las deducciones autonómicas reguladas en los artículos 4 y 5 son incompatibles con la percepción de ayudas y prestaciones públicas otorgadas por la Junta de Castilla y León de análoga naturaleza por causa de nacimiento o adopción, por cuidado de hijos menores o por conciliación. En el supuesto de que se hubiera optado por solicitar las mencionadas ayudas y prestaciones públicas otorgadas por la Junta de Castilla y León y se hubieran concedido, no se tendrá derecho a la aplicación de estas deducciones.

## Interfaz

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/castilla_y_leon.json`, ticket
`W2-CL-06`, huella `7f17ff81b92352f34b89856e052bf74568adb65ba1b7aa81da1c791cd71d912c`), sin
sub-scopes y sin cambios.

```catala-metadata
declaration scope CastileAndLeonHouseholdEmployeeChildcareDeduction:
  # Art. 5.1.a): 30 % de las cantidades satisfechas en el período impositivo a la persona
  # empleada del hogar, con el límite máximo de 322 euros.
  input household_employee_expenses content money
  # Art. 5.1, requisitos: hijos menores de cuatro años a la fecha de devengo a los que sea de
  # aplicación el mínimo por descendiente, alta de los progenitores en el régimen
  # correspondiente de la Seguridad Social o Mutualidad y alta de la persona empleada del
  # hogar en el Sistema Especial de Empleados de Hogar. Son hechos acreditados del llamador
  # (art. 10.4).
  input child_under_four_at_accrual_date content boolean
  input parents_registered_with_social_security content boolean
  input household_employee_registered_with_social_security content boolean
  # Art. 10.3.c): no hay derecho a la deducción si se optó por las ayudas de la Junta de
  # Castilla y León de análoga naturaleza y se concedieron. El «Bono Concilia» y las ayudas
  # por reducción de jornada y excedencia no son de naturaleza análoga (Manual de Renta 2025)
  # y no activan esta entrada.
  input analogous_public_aid_received content boolean
  # Art. 10.1: la deducción no se aplica si la base imponible total (general más ahorro,
  # art. 10.2.h) menos el mínimo personal y familiar estatal (art. 10.2.i) supera 18.900
  # euros en tributación individual o 31.500 euros en conjunta.
  input general_tax_base content money
  input savings_tax_base content money
  input state_personal_and_family_allowance content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 10.3.a) y Manual de Renta 2025: las cantidades satisfechas se prorratean por partes
  # iguales entre los contribuyentes con derecho, respetando en todo caso el límite máximo.
  input taxpayers_sharing_deduction content integer
  # Art. 5.1, párrafo final: la deducción más las subvenciones públicas percibidas por este
  # concepto no puede superar el gasto efectivo del mismo.
  input public_subventions_received content money
  internal income_limit_met content boolean
  internal requirements_met content boolean
  internal sharing_share content decimal
  internal prorated_expenses content decimal
  internal maximum_deduction content money
  internal deduction_before_global_cap content money
  internal global_expense_cap content money
  output household_employee_childcare_deduction content money

declaration scope CastileAndLeonNurseryChildcareDeduction:
  # Art. 5.1.b): 100 % de los gastos de preinscripción y matrícula, asistencia en horario
  # general y ampliado y alimentación, producidos por meses completos, en escuelas
  # infantiles, centros y guarderías infantiles de la Comunidad inscritas en el registro de
  # centros para la conciliación de la vida familiar y laboral, con el límite máximo de 1.320
  # euros.
  input nursery_expenses content money
  input child_under_four_at_accrual_date content boolean
  input parents_registered_with_social_security content boolean
  input nursery_registered_for_work_life_balance content boolean
  # Art. 10.3.c): misma salvedad que en la letra a); el «Bono Concilia» es compatible.
  input analogous_public_aid_received content boolean
  # Art. 10.1: límite de renta de la base imponible total menos el mínimo personal y
  # familiar.
  input general_tax_base content money
  input savings_tax_base content money
  input state_personal_and_family_allowance content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 10.3.a) y Manual de Renta 2025: prorrateo de las cantidades satisfechas.
  input taxpayers_sharing_deduction content integer
  # Art. 5.1, párrafo final: el incremento de la deducción estatal por maternidad del
  # art. 81.2 LIRPF minora esta deducción y reduce en la misma cuantía el límite de 1.320
  # euros; la deducción del otro progenitor por el mismo hijo y las ayudas públicas
  # percibidas por este concepto entran en el tope del gasto efectivo.
  input state_maternity_increment content money
  input other_parent_deduction content money
  input public_aids_received content money
  internal income_limit_met content boolean
  internal requirements_met content boolean
  internal sharing_share content decimal
  internal prorated_expenses content decimal
  internal maximum_deduction content money
  internal deduction_before_global_cap content money
  internal global_expense_cap content money
  output nursery_childcare_deduction content money
```

## Reglas del `scope`

Las dos salidas son cuantías de la cuota íntegra autonómica y nunca son negativas. La regla general
de cada `scope` es el caso sin deducción —los requisitos del párrafo cuarto del art. 5.1, el límite
de renta del art. 10.1 o la incompatibilidad del art. 10.3.c) incumplidos—, y el derecho es su única
`exception`, con condición positiva: no hay aquí una regla que niegue a otra ni un `Conflict` que
silenciar (`AGENTS.md` §1.2).

```catala
scope CastileAndLeonHouseholdEmployeeChildcareDeduction:
  # Art. 10.1 y art. 10.2.h) e i): «cuya base imponible total, menos el mínimo personal y
  # familiar, supere la cuantía de 18.900 euros en tributación individual o 31.500 euros en el
  # caso de tributación conjunta». La base imponible total es «la base imponible general más la
  # base imponible del ahorro» (art. 10.2.h) y el mínimo es el establecido por la normativa estatal
  # (art. 10.2.i). Las dos bases pueden ser negativas y se conservan (ADR 003 §4.1): una resta
  # negativa se comporta como cualquier importe por debajo del techo. «Supere» es `>` (ADR 003
  # §1.1), así que el importe exacto del techo conserva el derecho; las dos ramas de la modalidad
  # escriben la misma resta con su propio umbral para no anidar un `if` dentro de la comparación, y
  # la comparación es `money` contra `money` (ADR 003 §3.b).
  definition income_limit_met equals
    if filing_mode = Individual then
      (general_tax_base + savings_tax_base - state_personal_and_family_allowance)
        <= $18,900.00
    else
      (general_tax_base + savings_tax_base - state_personal_and_family_allowance)
        <= $31,500.00

  # Art. 5.1, párrafo cuarto, requisitos a), b) y c), y art. 10.3.c): «que a la fecha de devengo
  # del impuesto los hijos a los que sea de aplicación el mínimo por descendiente tuvieran menos de
  # 4 años de edad», «que los progenitores … realicen una actividad por cuenta propia o ajena, por
  # la cual estén dados de alta en el régimen correspondiente de la Seguridad Social o Mutualidad»,
  # «que … ésta esté dada de alta en el Sistema Especial de Empleados de Hogar del Régimen General
  # de la Seguridad Social» y no haber optado por las ayudas de análoga naturaleza de la Junta (art.
  # 10.3.c). Los cuatro hechos los acredita el llamador (ADR 003 §4.2 y §4.4). La incompatibilidad
  # del art. 10.3.c) apaga el derecho y no el importe, y se declara aquí con su condición positiva
  # —«no se tendrá derecho»— en lugar de como regla negativa que silencie un `Conflict`
  # (`AGENTS.md` §1.2).
  definition requirements_met equals
    child_under_four_at_accrual_date
    and parents_registered_with_social_security
    and household_employee_registered_with_social_security
    and not (analogous_public_aid_received)

  # Art. 10.3.a): «Cuando exista más de un contribuyente con derecho a practicar las deducciones
  # establecidas en los artículos 3 a 5, ambos incluidos, el importe de las mismas se prorrateará
  # en la declaración de cada uno de ellos». La spec congelada lo concreta en las cantidades
  # satisfechas, por partes iguales, y el divisor se acota con `Integer.max of (n, 1)` para que un
  # cero —o un negativo— fuera de la precondición del llamador no llegue al denominador (ADR 003
  # §4.4). El cociente está en (0, 1] por construcción, que es el intervalo que exige el ADR 003
  # §3.e.2.
  definition sharing_share equals
    1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))

  # Art. 10.3.a) y ADR 003 §3.d.1: la parte del gasto que corresponde a este declarante se arrastra
  # en `decimal` y la conversión a `money` de la deducción es una sola, al final. El suelo en `$0`
  # cubre una cantidad satisfecha negativa, que está fuera del dominio del llamador (ADR 003 §4.1).
  definition prorated_expenses equals
    (decimal of (Money.max of $0, (household_employee_expenses))) * sharing_share

  # Art. 5.1.a): «con el límite máximo de 322 euros». Es un importe legal en `money` y se compara
  # con la cuantía ya prorrateada, exacta al céntimo (ADR 003 §3.b).
  definition maximum_deduction equals $322.00

  # Art. 5.1.a) y ADR 003 §3.d.1: el 30 por 100 de las cantidades satisfechas se compone en
  # `decimal` —los dos factores son fracciones e importes sin céntimos que redondear— y se convierte
  # a `money` una única vez, con el tope legal de 322 euros encima de la conversión.
  definition deduction_before_global_cap equals
    Money.min of ($1.00 * (30% * prorated_expenses)), (maximum_deduction)

  # Art. 5.1, párrafo último: «la deducción …, más la cuantía de las ayudas públicas percibidas por
  # este concepto no podrá superar … el importe total del gasto efectivo del mismo. En el caso de
  # que … superase el gasto satisfecho …, se minorará el importe máximo de la deducción en la
  # cuantía necesaria». El gasto efectivo que esta declaración puede acreditar es la parte que le
  # corresponde del gasto, y las subvenciones se acotan en `$0` porque un importe negativo está
  # fuera del dominio del llamador (ADR 003 §4.4). La resta se hace en `decimal` y el tope se
  # convierte a `money` una sola vez.
  definition global_expense_cap equals
    $1.00 * (Decimal.max of 0.0,
      (prorated_expenses - (decimal of (Money.max of $0, (public_subventions_received)))))

  # Art. 5.1 y art. 10.1 y 10.3.c): sin requisitos, con la base imponible fuera del límite de renta
  # o con las ayudas de análoga naturaleza concedidas no hay deducción. Es la regla general del
  # `scope` y no niega ninguna otra regla.
  label household_employee_childcare_deduction_not_applicable
  definition household_employee_childcare_deduction equals $0

  # Art. 5.1.a): el importe es el 30 por 100 de las cantidades satisfechas, con el tope de 322 euros
  # y con el tope del gasto efectivo del párrafo último. El suelo en `$0` garantiza que la deducción
  # no sea negativa (ADR 003 §4.1).
  label household_employee_childcare_deduction_art_5_1_a
  exception household_employee_childcare_deduction_not_applicable
  definition household_employee_childcare_deduction
  under condition requirements_met and income_limit_met
  consequence equals
    Money.max of $0, (Money.min of deduction_before_global_cap, (global_expense_cap))
```

```catala
scope CastileAndLeonNurseryChildcareDeduction:
  # Art. 10.1, art. 10.2.h) e i): mismo límite de renta que en la letra a), con la misma lectura de
  # «supere» como `>` (ADR 003 §1.1) y la misma conservación del signo de las bases (ADR 003 §4.1).
  definition income_limit_met equals
    if filing_mode = Individual then
      (general_tax_base + savings_tax_base - state_personal_and_family_allowance)
        <= $18,900.00
    else
      (general_tax_base + savings_tax_base - state_personal_and_family_allowance)
        <= $31,500.00

  # Art. 5.1, párrafo cuarto, requisitos a) y b), y art. 10.3.c): el hijo menor de cuatro años a la
  # fecha de devengo, el alta de los progenitores en el régimen correspondiente de la Seguridad
  # Social o Mutualidad y la inscripción del centro en el registro de centros para la conciliación
  # de la vida familiar y laboral —la condición que el art. 5.1.b) añade a esta letra— son hechos
  # acreditados del llamador (ADR 003 §4.2), y la incompatibilidad del art. 10.3.c) apaga el
  # derecho con su condición positiva (`AGENTS.md` §1.2). El «Bono Concilia» no es de análoga
  # naturaleza (Manual de Renta 2025) y no activa la entrada.
  definition requirements_met equals
    child_under_four_at_accrual_date
    and parents_registered_with_social_security
    and nursery_registered_for_work_life_balance
    and not (analogous_public_aid_received)

  # Art. 10.3.a): mismo prorrateo por partes iguales que en la letra a), con el divisor acotado en
  # `Integer.max of (n, 1)` para un cero fuera de la precondición (ADR 003 §4.4) y el cociente en
  # (0, 1] (ADR 003 §3.e.2).
  definition sharing_share equals
    1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))

  # Art. 10.3.a) y ADR 003 §3.d.1: la parte del gasto de este declarante se arrastra en `decimal`;
  # el suelo en `$0` cubre un gasto negativo fuera de dominio (ADR 003 §4.1).
  definition prorated_expenses equals
    (decimal of (Money.max of $0, (nursery_expenses))) * sharing_share

  # Art. 5.1, párrafo segundo: «el límite de 1.320 euros se verá reducido en la cantidad a que el
  # contribuyente tuviera derecho por la deducción estatal». El incremento se acota en `$0` porque
  # un importe negativo está fuera del dominio del llamador y no puede ampliar el tope legal (ADR
  # 003 §4.4).
  definition maximum_deduction equals
    Money.max of $0, ($1,320.00 - (Money.max of $0, (state_maternity_increment)))

  # Art. 5.1.b) y párrafo segundo: «El 100 por 100 de los gastos satisfechos … con el límite máximo
  # de 1.320 euros», y «el importe de la misma minorará la cuantía determinada conforme al párrafo
  # anterior». Las dos frases del párrafo segundo se cumplen a la vez en una sola magnitud: el
  # importe íntegro del gasto menos el incremento estatal, topado en el límite ya reducido. Todo se
  # compone en `decimal` con una única conversión a `money` (ADR 003 §3.d.1) y con el suelo en `$0`
  # de toda deducción (ADR 003 §4.1).
  definition deduction_before_global_cap equals
    Money.max of $0, (Money.min of
      (($1.00 * prorated_expenses) - (Money.max of $0, (state_maternity_increment))),
      (maximum_deduction))

  # Art. 5.1, párrafo último: «El importe total de la deducción aplicada por ambos progenitores, más
  # el importe en su caso, del incremento de la deducción estatal por maternidad, más la cuantía de
  # las ayudas públicas percibidas por este concepto no podrá superar, para el mismo ejercicio, el
  # importe total del gasto efectivo del mismo». El tope se aplica al gasto que esta declaración
  # puede acreditar —su parte—, y los tres sumandos que la ley resta están acotados en `$0` por ser
  # datos fuera de dominio si llegan negativos (ADR 003 §4.4). La resta se hace en `decimal` y el
  # tope se convierte a `money` una sola vez.
  definition global_expense_cap equals
    $1.00 * (Decimal.max of 0.0,
      (prorated_expenses
        - (decimal of (Money.max of $0, (state_maternity_increment)))
        - (decimal of (Money.max of $0, (other_parent_deduction)))
        - (decimal of (Money.max of $0, (public_aids_received)))))

  # Art. 5.1 y art. 10.1 y 10.3.c): sin requisitos, fuera del límite de renta o con las ayudas de
  # análoga naturaleza concedidas no hay deducción. Es la regla general del `scope` y no niega
  # ninguna otra regla.
  label nursery_childcare_deduction_not_applicable
  definition nursery_childcare_deduction equals $0

  # Art. 5.1.b): el importe es el 100 por 100 de los gastos, minorado por el incremento estatal del
  # art. 81.2 LIRPF, con el tope de 1.320 euros ya reducido y con el tope del gasto efectivo del
  # párrafo último. El suelo en `$0` garantiza que la deducción no sea negativa (ADR 003 §4.1).
  label nursery_childcare_deduction_art_5_1_b
  exception nursery_childcare_deduction_not_applicable
  definition nursery_childcare_deduction
  under condition requirements_met and income_limit_met
  consequence equals
    Money.max of $0, (Money.min of deduction_before_global_cap, (global_expense_cap))
```
