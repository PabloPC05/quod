> Module BalearicIslands_landlord_and_occupied_home_deductions
> Using Fiscal_types

# W2-IB-05 — Deducciones del arrendador de bienes inmuebles destinados a vivienda permanente y por los gastos de una vivienda ocupada ilegalmente

Las cuatro deducciones de la cuota íntegra autonómica de las Illes Balears que giran alrededor de la
posesión de un inmueble: las tres del art. 4 quater —primas del seguro que cubre el impago de las
rentas, resto de gastos del arrendador y renovación del arrendamiento— y la del art. 4 sexties, que
compensa al propietario los gastos de un inmueble ocupado ilegalmente o cuyo lanzamiento se ha
suspendido. Cada `scope` calcula y publica su propio importe; la aplicación de los cuatro a la cuota
líquida autonómica, la elección entre las deducciones incompatibles del art. 4 quater y su suma son
del ticket de cierre de la comunidad.

Texto literal copiado sin modificar de `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md` (norma
`CCAA_ILLES_BALEARS` del `sources/MANIFEST.json`, commit
`7662a9e5c3e3b2220359bd58185c68a1ce678915`), líneas 424 a 457 para el art. 4 quater y 482 a 503 para
el art. 4 sexties. Se omiten las notas `<small>` de consolidación (historial de reformas), que no
forman parte del texto articulado (`sources/README.md`).

Decisiones de modelado que la letra no cierra y que se aplican aquí:

1. **Los requisitos son derecho a la deducción, no datos del importe.** Cada `scope` tiene una regla
   general de `$0` con su `label` y una sola `exception` encadenada que la sustituye cuando se
   cumplen los requisitos y el límite de base imponible (`AGENTS.md` §1.2 y ADR 003 §4.3). No hay
   condiciones negativas en la regla general ni dos `exception` hermanas que pudieran concurrir y
   provocar un `Conflict`.
2. **Los hechos que la ley encomienda a otro expediente los entrega el llamador (ADR 003 §4.2).**
   `requirements_met` agrupa las letras a), b) y c) del art. 4 quater.1 —duración inicial del
   contrato de un año o más, fianza depositada a favor del Instituto Balear de la Vivienda y
   rendimiento declarado como capital inmobiliario— y, en el art. 4 quater.2, añade las letras a) a
   c) del apartado 2 —vivienda no arrendada en los dos ejercicios anteriores, renta no superior a
   15 euros mensuales por metro cuadrado de superficie útil y gastos satisfechos en el mismo periodo
   impositivo—. Son umbrales que el módulo no reconstruye: la superficie útil, los metros y la
   fecha de los arrendamientos anteriores no llegan como datos y la comprobación se hace contra los
   contratos y las facturas que el apartado 4 pone a disposición de la administración tributaria.
3. **El límite de base imponible del art. 4 quater.4 y del art. 4 sexties.3 se mide sobre la base
   imponible total**, es decir la suma de la base imponible general y la del ahorro, y depende de la
   modalidad de tributación: 84.480 euros en conjunta y 52.800 en individual para las tres
   deducciones del art. 4 quater, y 52.800 en conjunta y 33.000 en individual para la del art. 4
   sexties. «No supere» es `<=` (ADR 003 §1.1), de modo que el importe exacto del límite sí da
   derecho.
4. **El tope de 1.500 euros del art. 4 quater.2 se eleva a 1.800 cuando el arrendamiento se hace a
   la Administración autonómica o a un ente de su sector público instrumental**, y es un tope
   alternativo, no acumulable: el `scope` elige un único importe según el hecho que entrega el
   llamador. El Manual de la AEAT precisa que el límite es anual del ejercicio y de la declaración,
   no por vivienda.
5. **El art. 4 quater.3 lleva tres cotas sobre la misma magnitud**: el 50 % del rendimiento neto, el
   máximo anual de 800 euros o su parte proporcional al periodo impositivo por vivienda y los 2.000
   euros por contribuyente. Las tres se aplican en una sola cadena en `decimal` y se convierten a
   `money` una única vez (ADR 003 §3.d.1).
6. **La «parte proporcional correspondiente al periodo impositivo» se calcula sobre 365 días**, que
   es la duración del período impositivo del art. 12 LIRPF y la regla de cómputo civil de fecha a
   fecha (ADR 003 §2.1). El cociente se arrastra exacto en `decimal`; solo se redondea al aplicar la
   conversión final a `money`. La fracción `días / 365` se acota en `[0, 1]` (ADR 003 §3.e.2): es una
   reducción del máximo anual y nunca puede rebasarlo, así que 366 días siguen dando 800,00 euros.
7. **Una sola conversión a `money` por deducción.** El porcentaje, el prorrateo y los topes se
   componen en `decimal` y la conversión a `money` ocurre una sola vez, en el último paso
   (ADR 003 §3.c.1 y §3.d.1). Los topes son importes legales y por eso viven en `money` dentro de
   `Money.min` (ADR 003 §3.b).
8. **Toda deducción se acota en `$0`** con `Money.max of ($0, …)`: una prima, un gasto o un
   rendimiento negativo del llamador es un dato fuera de dominio y nunca puede producir una
   deducción negativa (ADR 003 §4.1).
9. **La parte proporcional de los gastos del art. 4 sexties la depura el llamador.** El Manual de la
   AEAT limita la base a «los importes proporcionales al tiempo» en que el inmueble estuvo ocupado o
   con el lanzamiento suspendido, y el art. 4 sexties.1 añade, para la suspensión, el derecho del
   arrendador a deducir el saldo de dudoso cobro: los dos hechos llegan resueltos en
   `deductible_expenses`.
10. **El divisor del prorrateo se protege con `Integer.max of (period_days, 1)`.** Un periodo de
    cero días es un error de quien llama —el período impositivo del art. 12 LIRPF nunca es vacío—,
    pero la guarda evita una división por cero en lugar de inventar un resultado.

## Texto literal

### Artículo 4 quater. Deducciones para el arrendador de bienes inmuebles destinados a vivienda permanente en el territorio de las Illes Balears.

1\. Se establece una deducción en la cuota íntegra autonómica por la cuantía correspondiente al 75 % de los gastos satisfechos por el contribuyente durante el ejercicio en concepto de primas de seguros que cubran total o parcialmente el impago de las rentas a que el contribuyente tenga derecho por razón del arrendamiento a terceros de uno o varios inmuebles situados en las Illes Balears destinados a vivienda, con un máximo de 440 euros anuales, siempre que se cumplan los siguientes requisitos:

a) Que la duración inicial del contrato de arrendamiento de la vivienda con un mismo arrendatario sea igual o superior a un año, sin perjuicio de las prórrogas obligatorias para el arrendador reguladas en el artículo 9 de la Ley 29/1994, de 24 de noviembre, de arrendamientos urbanos.

b) Que se haya constituido el depósito de la fianza a que hace referencia el artículo 36.1 de la Ley 29/1994, de 24 de noviembre, de arrendamientos urbanos, a favor del Instituto Balear de la Vivienda.

c) Que el contribuyente declare en el impuesto sobre la renta de las personas físicas el rendimiento derivado de las rentas del arrendamiento de la vivienda como rendimientos del capital inmobiliario.

2\. Asimismo, se establece una deducción en la cuota íntegra autonómica, compatible con la deducción regulada en el apartado anterior y aplicable por una sola vez en el primer ejercicio fiscal en que se verifiquen todos los requisitos de esta deducción, por la cuantía correspondiente al 50 % de los gastos satisfechos por el contribuyente durante el ejercicio en concepto de primas de seguros de daños, de gastos de conservación y reparación y, si procede, del resto de gastos inherentes a la comunidad de propietarios, de gastos tributarios, de gastos vinculados a la formalización de los contratos de arrendamiento y de gastos para obtener certificados de eficiencia energética relacionados con las viviendas arrendadas, con un máximo de 1.500 euros, siempre que se trate de viviendas situadas en las Illes Balears y se cumplan todos los requisitos establecidos en las letras a), b) y c) del apartado anterior, así como los siguientes requisitos adicionales:

a) Que la vivienda no se haya arrendado durante, como mínimo, los dos ejercicios fiscales inmediatamente anteriores al ejercicio fiscal en que se aplique la deducción.

b) Que el importe de la renta del arrendamiento para cada arrendatario no sea superior a 15 euros mensuales por metro cuadrado de superficie útil de la vivienda arrendada.

c) Que los gastos se satisfagan en el mismo periodo impositivo.

El límite máximo de 1.500 euros a que se refiere el primer párrafo de este apartado se tiene que incrementar hasta los 1.800 euros para los contribuyentes que, cumpliendo todos los requisitos aplicables a esta deducción, arrienden la vivienda a la Administración de la comunidad autónoma de las Illes Balears o a un ente integrante del sector público instrumental de esta administración para su subarrendamiento a los beneficiarios correspondientes en el marco de los programas de Alquiler Seguro u otros específicos aprobados al efecto por la comunidad autónoma.

3\. Por otro lado, con carácter compatible con la deducción del apartado 1 e incompatible con la deducción del apartado 2, se establece una deducción en la cuota íntegra autonómica, aplicable por una sola vez, equivalente al 50 % del rendimiento neto, con un máximo anual de 800 euros o la parte proporcional correspondiente al periodo impositivo por vivienda y de 2.000 euros por contribuyente, en los casos de renovación temporal de arrendamientos de viviendas, o de nuevos arrendamientos que se produzcan antes del transcurso de seis meses desde la finalización del anterior, en los que la renta exigible al arrendatario no se incremente, o se incremente como máximo de acuerdo con el índice de referencia para la actualización anual de los contratos de arrendamiento a que se refiere la disposición adicional undécima de la Ley 29/1994, de 24 de noviembre, de arrendamientos urbanos, respecto de la renta exigible en el contrato de arrendamiento anterior, siempre que se trate de viviendas situadas en las Illes Balears y se cumplan todos los requisitos establecidos en las letras a), b) y c) del apartado 1.

4\. En cualquier caso, la aplicación de las deducciones a que se refieren los tres apartados anteriores exige el arrendamiento de la totalidad de la vivienda en un único contrato y que la base imponible total del contribuyente no supere el importe de 84.480 euros en el caso de tributación conjunta y de 52.800 euros en el caso de tributación individual, así como la justificación documental, mediante los contratos, las facturas o los documentos equivalentes correspondientes en cada caso, que se deberán que mantener a disposición de la administración tributaria.

### Artículo 4 sexties. Deducción autonómica para compensar los gastos derivados de una vivienda ocupada ilegalmente o por razón de suspensión del lanzamiento.

1\. Se establece una deducción del 40%, con el límite de 500 euros, de los gastos satisfechos por el contribuyente propietario de un inmueble ocupado ilegalmente o sobre el que se haya suspendido el lanzamiento por encontrarse el arrendatario en situación de vulnerabilidad económica que le impida encontrar una alternativa para sí mismo y para las personas con quienes convive, siempre que en este último caso, además, el arrendador tenga derecho a deducir en la determinación de los rendimientos del capital inmobiliario del mismo ejercicio fiscal la deuda del arrendatario en concepto de saldo de dudoso cobro, de acuerdo con la legislación estatal reguladora del impuesto sobre la renta de las personas físicas.

2\. Los gastos deducibles son los siguientes:

a) El impuesto sobre bienes inmuebles.

b) La tasa de residuos sólidos urbanos.

c) Los gastos de suministro de los servicios de la vivienda, como por ejemplo electricidad, agua, gas y telecomunicaciones.

d) Los gastos ordinarios de comunidad.

e) Los gastos de conservación y mantenimiento de la vivienda.

f) Los gastos asociados a procedimientos judiciales cuya finalidad sea la recuperación de la posesión del inmueble.

3\. Para poder aplicar esta deducción, la base imponible total del contribuyente no puede superar el importe de 33.000 euros en el caso de tributación individual, ni el importe de 52.800 euros en el caso de tributación conjunta.

## Interfaz

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/illes_balears.json`, ticket
`W2-IB-05`, huella `2d09fa4edcb1e34ef0fb63298ac4a96cdf9d8b5a0a957269b9454ccb8222afec`), sin
sub-scopes y sin cambios.

```catala-metadata
declaration scope BalearicIslandsLandlordInsurancePremiumDeduction:
  # Art. 4 quater.1: «el 75 % de los gastos satisfechos ... en concepto de primas de seguros
  # que cubran total o parcialmente el impago de las rentas ..., con un máximo de 440 euros
  # anuales».
  input insurance_premiums_paid content money
  # Art. 4 quater.1, letras a) a c): contrato inicial de un año o más, fianza depositada en el
  # Instituto Balear de la Vivienda y rendimiento declarado como capital inmobiliario.
  input requirements_met content boolean
  # Art. 4 quater.4: «la base imponible total del contribuyente no supere el importe de 84.480
  # euros en el caso de tributación conjunta y de 52.800 euros en el caso de tributación
  # individual».
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal deductible_expenses content decimal
  output landlord_insurance_premium_deduction content money

declaration scope BalearicIslandsLandlordExpensesDeduction:
  # Art. 4 quater.2: «el 50 % de los gastos satisfechos ... en concepto de primas de seguros de
  # daños, de gastos de conservación y reparación y, si procede, del resto de gastos inherentes
  # a la comunidad de propietarios, de gastos tributarios, de gastos vinculados a la
  # formalización de los contratos de arrendamiento y de gastos para obtener certificados de
  # eficiencia energética ..., con un máximo de 1.500 euros» y de 1.800 cuando se arrienda a la
  # Administración de la comunidad autónoma o a su sector público instrumental.
  input expenses_paid content money
  input rented_to_public_administration content boolean
  # Art. 4 quater.2, letras a) a c): vivienda no arrendada en los dos ejercicios anteriores,
  # renta no superior a 15 euros mensuales por metro cuadrado de superficie útil y gastos
  # satisfechos en el mismo periodo impositivo.
  input requirements_met content boolean
  # Art. 4 quater.4: límite de renta común a los tres apartados.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal deductible_expenses content decimal
  output landlord_expenses_deduction content money

declaration scope BalearicIslandsLeaseRenewalDeduction:
  # Art. 4 quater.3: «equivalente al 50 % del rendimiento neto, con un máximo anual de 800
  # euros o la parte proporcional correspondiente al periodo impositivo por vivienda y de 2.000
  # euros por contribuyente», en los casos de renovación temporal de arrendamientos o de
  # nuevos arrendamientos antes de seis meses desde la finalización del anterior sin
  # incremento de renta superior al índice de referencia.
  input net_rental_income content money
  # Días del periodo impositivo del contribuyente, para la «parte proporcional» del tope de 800
  # euros (art. 4 quater.3 y art. 5.1 del Código Civil: 365 días).
  input period_days content integer
  input requirements_met content boolean
  # Art. 4 quater.4: límite de renta común a los tres apartados.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal per_dwelling_cap content decimal
  internal deductible_income content decimal
  output lease_renewal_deduction content money

declaration scope BalearicIslandsIllegallyOccupiedHomeDeduction:
  # Art. 4 sexties.1: «una deducción del 40%, con el límite de 500 euros, de los gastos
  # satisfechos por el contribuyente propietario de un inmueble ocupado ilegalmente o sobre el
  # que se haya suspendido el lanzamiento».
  # Art. 4 sexties.2: IBI, tasa de residuos sólidos urbanos, suministros, gastos ordinarios de
  # comunidad, conservación y mantenimiento y gastos de procedimientos judiciales de
  # recuperación de la posesión; el llamador entrega la parte proporcional al tiempo en que el
  # inmueble estuvo en esa situación (Manual de la AEAT, «gastos ... por los importes
  # proporcionales al tiempo»).
  input deductible_expenses content money
  # Art. 4 sexties.3: «la base imponible total del contribuyente no puede superar el importe de
  # 33.000 euros en el caso de tributación individual, ni el importe de 52.800 euros en el caso
  # de tributación conjunta».
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal deductible_expenses_share content decimal
  output illegally_occupied_home_deduction content money
```

## Implementación

```catala
scope BalearicIslandsLandlordInsurancePremiumDeduction:
  # Art. 4 quater.4: «la base imponible total del contribuyente no supere el importe de 84.480
  # euros en el caso de tributación conjunta y de 52.800 euros en el caso de tributación
  # individual». La base imponible total es la suma de la general y la del ahorro; «no supere» es
  # `<=` (ADR 003 §1.1), así que el importe exacto del límite da derecho.
  definition income_limit_met equals
    if filing_mode = Individual
    then (general_tax_base + savings_tax_base) <= $52,800.00
    else (general_tax_base + savings_tax_base) <= $84,480.00

  # Art. 4 quater.1: «el 75 % de los gastos satisfechos por el contribuyente durante el ejercicio
  # en concepto de primas de seguros». La cadena se arrastra en `decimal` hasta la conversión única
  # a `money` (ADR 003 §3.d.1).
  definition deductible_expenses equals 75% * (decimal of insurance_premiums_paid)

  # Arts. 4 quater.1 y 4 quater.4: sin las letras a) a c) —o sin el contrato único y el límite de
  # base imponible— no hay derecho a la deducción.
  label no_right_to_landlord_insurance_premium_deduction_art_4_quater_1
  definition landlord_insurance_premium_deduction equals $0

  # Art. 4 quater.1: 75 % de las primas, con el tope legal de 440 euros anuales, que es un importe
  # en `money` y se acota con `Money.min` (ADR 003 §3.b); el suelo en `$0` recoge la regla de las
  # deducciones en cuota del ADR 003 §4.1.
  label landlord_insurance_premium_deduction_art_4_quater_1
  exception no_right_to_landlord_insurance_premium_deduction_art_4_quater_1
  definition landlord_insurance_premium_deduction
  under condition requirements_met and income_limit_met
  consequence equals
    Money.max of ($0, (Money.min of ($440, ($1.00 * deductible_expenses))))
```

```catala
scope BalearicIslandsLandlordExpensesDeduction:
  # Art. 4 quater.4: el mismo límite de base imponible que el apartado 1, común a los tres
  # apartados (52.800 euros en individual y 84.480 en conjunta).
  definition income_limit_met equals
    if filing_mode = Individual
    then (general_tax_base + savings_tax_base) <= $52,800.00
    else (general_tax_base + savings_tax_base) <= $84,480.00

  # Art. 4 quater.2: «el 50 % de los gastos satisfechos por el contribuyente durante el ejercicio»,
  # arrastrado en `decimal` hasta la conversión única a `money` (ADR 003 §3.d.1).
  definition deductible_expenses equals 50% * (decimal of expenses_paid)

  # Arts. 4 quater.2 y 4 quater.4: sin las letras a) a c) del apartado 2 —que el llamador entrega
  # ya depuradas junto con las del apartado 1— o sin el límite de base imponible, no hay derecho a
  # la deducción.
  label no_right_to_landlord_expenses_deduction_art_4_quater_2
  definition landlord_expenses_deduction equals $0

  # Art. 4 quater.2: 50 % de los gastos, con el tope de 1.500 euros —1.800 si se arrienda a la
  # Administración autonómica o a su sector público instrumental—, y el suelo en `$0` de la regla
  # de las deducciones en cuota (ADR 003 §4.1).
  label landlord_expenses_deduction_art_4_quater_2
  exception no_right_to_landlord_expenses_deduction_art_4_quater_2
  definition landlord_expenses_deduction
  under condition requirements_met and income_limit_met
  consequence equals
    Money.max of ($0,
      (Money.min of (
         (if rented_to_public_administration then $1,800 else $1,500),
         ($1.00 * deductible_expenses))))
```

```catala
scope BalearicIslandsLeaseRenewalDeduction:
  # Art. 4 quater.4: el límite de base imponible común a los tres apartados del art. 4 quater.
  definition income_limit_met equals
    if filing_mode = Individual
    then (general_tax_base + savings_tax_base) <= $52,800.00
    else (general_tax_base + savings_tax_base) <= $84,480.00

  # Art. 4 quater.3: «un máximo anual de 800 euros o la parte proporcional correspondiente al
  # periodo impositivo por vivienda». El período impositivo dura 365 días (art. 12 LIRPF y art. 5.1
  # del Código Civil, ADR 003 §2.1), el cociente se arrastra exacto en `decimal` hasta la conversión
  # única a `money` y la guarda `Integer.max of (period_days, 1)` deja el divisor a salvo de cero.
  # La fracción se acota además a 1 por arriba con `Decimal.min of (1.0, …)`: la «parte
  # proporcional» es una reducción del máximo anual, nunca un incremento, de modo que un periodo de
  # 366 días no puede rebasar los 800 euros (ADR 003 §3.e.2).
  definition per_dwelling_cap equals
    800.0 * (Decimal.min of (1.0,
      ((decimal of (Integer.max of (period_days, 1))) / 365.0)))

  # Art. 4 quater.3: «el 50 % del rendimiento neto», arrastrado en `decimal` (ADR 003 §3.d.1).
  definition deductible_income equals 50% * (decimal of net_rental_income)

  # Arts. 4 quater.3 y 4 quater.4: sin los requisitos del apartado 3 —renovación temporal o nuevo
  # arrendamiento dentro de los seis meses siguientes con la renta sin incrementar más allá del
  # índice de referencia, que el llamador entrega ya depurados— y sin el límite de base imponible,
  # no hay derecho a la deducción.
  label no_right_to_lease_renewal_deduction_art_4_quater_3
  definition lease_renewal_deduction equals $0

  # Art. 4 quater.3: 50 % del rendimiento neto, acotado por el máximo proporcional por vivienda y
  # por los 2.000 euros por contribuyente, en una sola cadena en `decimal` con una única conversión
  # a `money`; el suelo en `$0` recoge la regla de las deducciones en cuota (ADR 003 §4.1).
  label lease_renewal_deduction_art_4_quater_3
  exception no_right_to_lease_renewal_deduction_art_4_quater_3
  definition lease_renewal_deduction
  under condition requirements_met and income_limit_met
  consequence equals
    Money.max of ($0,
      ($1.00 * (Decimal.min of (deductible_income,
                                (Decimal.min of (per_dwelling_cap, (decimal of $2,000.00)))))))
```

```catala
scope BalearicIslandsIllegallyOccupiedHomeDeduction:
  # Art. 4 sexties.3: «la base imponible total del contribuyente no puede superar el importe de
  # 33.000 euros en el caso de tributación individual, ni el importe de 52.800 euros en el caso de
  # tributación conjunta». La base imponible total es la suma de la general y la del ahorro y «no
  # puede superar» es `<=` (ADR 003 §1.1).
  definition income_limit_met equals
    if filing_mode = Individual
    then (general_tax_base + savings_tax_base) <= $33,000.00
    else (general_tax_base + savings_tax_base) <= $52,800.00

  # Art. 4 sexties.1: «una deducción del 40% ... de los gastos satisfechos», arrastrado en
  # `decimal` hasta la conversión única a `money` (ADR 003 §3.d.1).
  definition deductible_expenses_share equals 40% * (decimal of deductible_expenses)

  # Art. 4 sexties.3: por encima del límite de base imponible no hay derecho a la deducción.
  label no_right_to_illegally_occupied_home_deduction_art_4_sexties_3
  definition illegally_occupied_home_deduction equals $0

  # Art. 4 sexties.1: 40 % de los gastos, con el límite legal de 500 euros, que es un importe en
  # `money` y se acota con `Money.min` (ADR 003 §3.b); el suelo en `$0` recoge la regla de las
  # deducciones en cuota del ADR 003 §4.1.
  label illegally_occupied_home_deduction_art_4_sexties_1
  exception no_right_to_illegally_occupied_home_deduction_art_4_sexties_3
  definition illegally_occupied_home_deduction
  under condition income_limit_met
  consequence equals
    Money.max of ($0, (Money.min of ($500, ($1.00 * deductible_expenses_share))))
```
