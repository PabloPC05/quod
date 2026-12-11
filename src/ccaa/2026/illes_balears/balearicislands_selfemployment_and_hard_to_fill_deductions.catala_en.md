> Module BalearicIslands_selfemployment_and_hard_to_fill_deductions
> Using Fiscal_types

# W2-IB-14 — Deducción para el fomento de la autoocupación y por ocupación de puestos de trabajo de difícil cobertura (arts. 7 bis y 7 ter)

Las dos deducciones de la cuota íntegra autonómica balear que retribuyen el inicio de actividad y
el destino en un puesto de trabajo de difícil cobertura: la deducción fija de 1.000 euros del
art. 7 bis, con sus tres requisitos de actividad y el límite de base imponible, y la deducción del
40 % de los gastos de vivienda o de transporte interinsular del art. 7 ter, con sus dos escalones de
tope, el ajuste del 30 % por isla de destino y el prorrateo por días. Cada `scope` calcula y publica
su propio importe; la aplicación a la cuota líquida autonómica y su suma con las demás deducciones
son del ticket de cierre de la comunidad.

Texto literal copiado sin modificar de `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md` (norma
`CCAA_ILLES_BALEARS` del `sources/MANIFEST.json`, commit
`7662a9e5c3e3b2220359bd58185c68a1ce678915`), líneas 852 a 865 para el art. 7 bis y 866 a 885 para el
art. 7 ter. Se omiten las notas `<small>` de consolidación que cierran cada artículo (historial de
reformas), que no forman parte del texto articulado (`sources/README.md`).

Decisiones de modelado que la letra no cierra y que se aplican aquí:

1. **Los requisitos del art. 7 bis son derecho a la deducción, no datos del importe.** El alta
   primera en el censo, que la actividad se desarrolle principalmente en las Illes Balears, la
   permanencia de al menos un año en el censo y el límite de base imponible se modelan con una regla
   general de `$0` y una sola `exception` encadenada, sin condiciones negativas en la regla general
   (`AGENTS.md` §1.2 y ADR 003 §4.3): un único supuesto de hecho con cuatro requisitos, no cuatro
   supuestos alternativos que pudieran concurrir y provocar un `Conflict`.
2. **La cuantía del art. 7 bis es un importe legal fijo.** 1.000 euros no se componen con ningún
   porcentaje ni prorrateo: en tributación conjunta la deducción «se aplicará íntegramente por cada
   uno de los miembros de la unidad familiar» que genere el derecho, de modo que el llamador invoca
   este `scope` una vez por miembro y suma, y el `scope` no reparte nada entre declarantes.
3. **«No puede superar» es un máximo inclusivo.** El límite de renta del art. 7 bis y los dos del
   art. 7 ter.3 se leen con `<=` (ADR 003 §1.1, fila «no supere U»): la base imponible total igual a
   33.000,00 euros en tributación individual sí permite la deducción. La base imponible total es la
   suma de la base imponible general y de la del ahorro, que el llamador entrega ya calculadas
   (arts. 48 y 49 LIRPF).
4. **La modalidad de tributación elige el umbral, no lo reparte.** El art. 7 bis fija 33.000 euros en
   individual y 52.800 en conjunta; el art. 7 ter.3 fija 33.000 y 52.800 para el tope de 2.000 euros
   y 52.800 y 84.480 para el de 1.000. Los tres pares son de la declaración y se seleccionan con un
   `if` sobre `filing_mode`, sin prorrateo entre declarantes (ADR 003 §1.1 y la nota del Manual de la
   AEAT «los límites se aplican por declaración»).
5. **Los dos escalones del art. 7 ter.3 son una escalera y el límite pertenece al tramo inferior.**
   Hasta 33.000 (individual) o 52.800 (conjunta) el tope es de 2.000 euros; hasta 52.800 (individual)
   o 84.480 (conjunta), de 1.000. El primer escalón se lee con `<=` y el segundo es el `else` de la
   escalera, sin comparación propia (ADR 003 §1.2, regla 3).
6. **Por encima del segundo escalón no hay deducción.** El apartado 3 fija los topes de la deducción
   y su escalón exterior cierra el supuesto: no se declara un tope para las bases superiores porque
   en ellas la deducción no se practica, que es como la publica el Manual de la AEAT. La spec
   congelada lo modela con `income_limit_met`, que es la puerta del cálculo: si no se cumple, la
   salida es `$0` y no un 40 % sin límite.
7. **El ajuste por isla de destino se aplica al tope, no al gasto.** El art. 7 ter.5 reduce un 30 %
   los límites máximos (Mallorca) o los incrementa un 30 % (Formentera): 2.000 y 1.000 pasan a 1.400
   y 700 en Mallorca y a 2.600 y 1.300 en Formentera, que son las cuatro cifras que publica el Manual
   de la AEAT. El coeficiente se modela como fracción (`70 %`, `130 %`, `100 %`) y multiplica al tope;
   el 40 % sigue aplicándose al gasto íntegro.
8. **El ajuste del apartado 5 solo alcanza a los contribuyentes del apartado 2.** El precepto lo
   limita a «los contribuyentes mencionados en el apartado 2», es decir la Policía Nacional y la
   Guardia Civil: para el personal de la Administración autonómica del apartado 1 —y para el destino
   en las demás islas— el coeficiente es la unidad. Como la spec congelada no recibe un indicador de
   pertenencia a esos cuerpos, el contrato es que el llamador entrega `OtherIsland` cuando el ajuste
   del apartado 5 no procede, y `Mallorca` o `Formentera` solo cuando procede.
9. **El prorrateo por días es una fracción en `[0, 1]` que se acota, y su divisor se protege.** El
   art. 7 ter.5, párrafo segundo, prorratea «los límites máximos de la deducción ... en función de los
   días de destino en cada una de las islas»: el cociente `days_at_destination / period_days` se
   acota en `[0, 1]` (ADR 003 §3.e.2) y el divisor se protege con `Integer.max of (period_days, 1)`,
   de modo que un período de cero días no divide por cero y deja la deducción en `$0` (ADR 003 §4.4:
   el dato fuera de dominio no se enmascara, se acota para que la operación exista).
10. **Una sola conversión a `money` (ADR 003 §3.d.1).** Toda la cadena del art. 7 ter se compone en
    `decimal` —coeficiente de isla, tope anual prorrateado y 40 % del gasto, con el mínimo de los dos
    en `Decimal.min`— y se convierte a `money` una única vez, en el último paso, con `$1.00 * …`. Ni
    el tope ni el producto intermedio se redondean a céntimos antes de tiempo.
11. **Suelo en `$0` en la salida de las dos deducciones.** Una cantidad satisfecha o un gasto
    negativo, que son datos fuera de dominio del llamador, nunca producen una deducción negativa: el
    resultado se acota con `Money.max of ($0, …)`, la regla de las deducciones en cuota del
    ADR 003 §4.1.
12. **La base de la deducción del art. 7 ter la depura el llamador.** El apartado 1 la limita a los
    gastos de adquisición, construcción o alquiler de la vivienda en las Illes Balears o del
    transporte aéreo o marítimo interinsular, y el apartado 4 precisa que en la adquisición o
    construcción solo son deducibles «los intereses inherentes a los préstamos con garantía
    hipotecaria» de la vivienda habitual. `eligible_expenses` llega ya separado y sumado por el
    llamador (ADR 003 §4.2), que también reparte el gasto entre islas cuando hay destino en varias.

## Texto literal

### Artículo 7 bis. Deducción para el fomento de la autoocupación.

Los contribuyentes que causen alta por primera vez en el Censo de Empresarios, Profesionales y Retenedores, previsto en el Real decreto 1065/2007, de 27 de julio, por el que se aprueba el Reglamento General de las actuaciones y los procedimientos de gestión e inspección tributaria y de desarrollo de las normas comunes de los procedimientos de aplicación de los tributos, podrán aplicar una deducción en la cuota íntegra del impuesto sobre la renta de las personas físicas de 1.000 euros.

La deducción se practicará en el período impositivo en que se produzca el alta en el citado censo y serán requisitos necesarios para su aplicación que la actividad se desarrolle principalmente en el territorio de la comunidad autónoma de las Illes Balears y que el contribuyente se mantenga en este censo durante al menos un año desde el alta.

En caso de tributación conjunta, la deducción mencionada en el párrafo anterior se aplicará íntegramente por cada uno de los miembros de la unidad familiar que, en su caso, generen el derecho en el mismo periodo impositivo.

Para poder aplicarse esta deducción, la base imponible total del contribuyente no puede superar el importe de 33.000 euros en el caso de tributación individual y de 52.800 euros en el de tributación conjunta.

### Artículo 7 ter. Deducción por ocupación de puestos de trabajo de difícil cobertura en las Illes Balears.

1\. Se establece una deducción en la cuota íntegra autonómica por la cuantía correspondiente al 40 % de los gastos satisfechos durante el ejercicio en concepto de adquisición o construcción o alquiler de la vivienda en las Illes Balears o del transporte aéreo o marítimo interinsular de los contribuyentes que, de acuerdo con la legislación vigente aplicable en el ámbito del sector público de la Administración de la comunidad autónoma de las Illes Balears, perciban el complemento de difícil o de muy difícil cobertura durante todo el periodo impositivo o más de la mitad de este periodo.

2\. Esta deducción es aplicable también a los contribuyentes que ocupen puestos de trabajo de la Policía Nacional o de la Guardia Civil con destino efectivo en las Illes Balears durante todo el periodo impositivo o más de la mitad de este periodo, que se entenderán a estos efectos como de difícil cobertura.

3\. Cuando la base imponible total del contribuyente no supere el importe de 33.000 euros en el caso de tributación individual y de 52.800 euros en el de tributación conjunta, el límite máximo de la deducción es de 2.000 euros.

Cuando la base imponible total del contribuyente no supere el importe de 52.800 euros en el caso de tributación individual y de 84.480 euros en el de tributación conjunta, el límite máximo de la deducción es de 1.000 euros.

4\. En el supuesto de adquisición o construcción de la vivienda, el inmueble constituirá la vivienda habitual del contribuyente y los gastos deducibles son, únicamente, los intereses inherentes a los préstamos con garantía hipotecaria de la vivienda construida o adquirida.

5\. En cuanto a los contribuyentes mencionados en el apartado 2 con destino efectivo en la isla de Mallorca o en la isla de Formentera, los límites máximos de la deducción a que hace referencia el apartado 3 se reducirán un 30 % o se incrementarán un 30 %, respectivamente.

En casos de destino en diferentes islas en un mismo periodo impositivo, los límites máximos de la deducción se prorratearán en función de los días de destino en cada una de las islas.

## Interfaz

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/illes_balears.json`, ticket
`W2-IB-14`, huella `67d7e4c456b3f2e45e99d55dd8903a1faa795622ae7c81d852524034bc4c252e`), sin
sub-scopes y sin cambios.

Contrato de las entradas que el llamador entrega ya depuradas: `first_time_census_registration` es
el alta por primera vez en el Censo de Empresarios, Profesionales y Retenedores del Real decreto
1065/2007 producida en el período impositivo; `activity_mainly_in_the_balearic_islands` la
localización principal de la actividad en las Illes Balears; `remains_in_census_at_least_one_year`
la permanencia de al menos un año desde el alta (art. 7 bis, párrafo segundo); `eligible_expenses`
los gastos del art. 7 ter.1 y, en la adquisición o construcción, solo los intereses hipotecarios del
apartado 4, repartidos entre islas si el destino cambia; `days_at_destination` los días del período
impositivo con destino efectivo en la isla del `scope` y `period_days` los días del período
impositivo.

```catala-metadata
declaration enumeration BalearicIslandsDestinationIsland:
  -- Mallorca
  -- Formentera
  -- OtherIsland

declaration scope BalearicIslandsSelfEmploymentStartupDeduction:
  # Art. 7 bis, párrafo primero: los contribuyentes que «causen alta por primera vez en el
  # Censo de Empresarios, Profesionales y Retenedores ... podrán aplicar una deducción en la
  # cuota íntegra del impuesto sobre la renta de las personas físicas de 1.000 euros».
  # Art. 7 bis, párrafo tercero: «En caso de tributación conjunta, la deducción ... se aplicará
  # íntegramente por cada uno de los miembros de la unidad familiar que, en su caso, generen el
  # derecho en el mismo periodo impositivo»: no hay prorrateo.
  input first_time_census_registration content boolean
  input activity_mainly_in_the_balearic_islands content boolean
  input remains_in_census_at_least_one_year content boolean
  # Art. 7 bis, párrafo cuarto: límite de renta de 33.000 / 52.800 euros.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  output selfemployment_startup_deduction content money

declaration scope BalearicIslandsHardToFillPostDeduction:
  # Art. 7 ter.1: «una deducción en la cuota íntegra autonómica por la cuantía correspondiente
  # al 40 % de los gastos satisfechos durante el ejercicio en concepto de adquisición o
  # construcción o alquiler de la vivienda en las Illes Balears o del transporte aéreo o
  # marítimo interinsular de los contribuyentes» que perciban el complemento de difícil o muy
  # difícil cobertura todo el periodo o más de la mitad; el apartado 2 lo extiende a la Policía
  # Nacional y la Guardia Civil con destino efectivo en las Illes Balears.
  input eligible_expenses content money
  # Art. 7 ter.4: en la adquisición o construcción solo son deducibles «los intereses
  # inherentes a los préstamos con garantía hipotecaria» (el llamador separa el gasto).
  # Art. 7 ter.3: 2.000 euros si la base imponible total no supera 33.000 (individual) o 52.800
  # (conjunta); 1.000 euros si no supera 52.800 (individual) o 84.480 (conjunta). El Manual de la
  # AEAT precisa que «los límites se aplican por declaración».
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 7 ter.5: para la Policía Nacional y la Guardia Civil con destino en Mallorca los
  # límites «se reducirán un 30 %» y con destino en Formentera «se incrementarán un 30 %».
  input destination_island content BalearicIslandsDestinationIsland
  # Art. 7 ter.5, párrafo segundo: «En casos de destino en diferentes islas en un mismo periodo
  # impositivo, los límites máximos de la deducción se prorratearán en función de los días de
  # destino en cada una de las islas».
  input days_at_destination content integer
  input period_days content integer
  internal income_limit_met content boolean
  internal island_adjustment_coefficient content decimal
  internal annual_cap content decimal
  internal deduction_amount content decimal
  output hard_to_fill_post_deduction content money
```

## Implementación

```catala
scope BalearicIslandsSelfEmploymentStartupDeduction:
  # Art. 7 bis, párrafo cuarto: «la base imponible total del contribuyente no puede superar el
  # importe de 33.000 euros en el caso de tributación individual y de 52.800 euros en el de
  # tributación conjunta». La base imponible total es la suma de la general y la del ahorro
  # (arts. 48 y 49 LIRPF) y «no puede superar» es un máximo inclusivo, de modo que la igualdad
  # permite la deducción (ADR 003 §1.1). El umbral se elige por modalidad de tributación y es de la
  # declaración, sin repartirlo entre declarantes.
  definition income_limit_met equals
    general_tax_base + savings_tax_base
      <= (if filing_mode = Individual then $33,000 else $52,800)

  # Art. 7 bis, párrafos primero y segundo: sin alta primera en el censo, sin actividad
  # principalmente balear, sin permanencia de un año o por encima del límite de base imponible no
  # hay derecho a la deducción. Una sola regla general y ninguna condición negativa (AGENTS.md
  # §1.2).
  label no_right_to_selfemployment_startup_deduction_art_7_bis
  definition selfemployment_startup_deduction equals $0

  # Art. 7 bis, párrafo primero: 1.000 euros, importe legal fijo. El párrafo tercero evita
  # cualquier prorrateo en tributación conjunta —«se aplicará íntegramente por cada uno de los
  # miembros de la unidad familiar» que genere el derecho—, de modo que el llamador invoca este
  # `scope` una vez por miembro y suma.
  label selfemployment_startup_deduction_art_7_bis
  exception no_right_to_selfemployment_startup_deduction_art_7_bis
  definition selfemployment_startup_deduction
  under condition
    first_time_census_registration
      and activity_mainly_in_the_balearic_islands
      and remains_in_census_at_least_one_year
      and income_limit_met
  consequence equals
    $1,000
```

```catala
scope BalearicIslandsHardToFillPostDeduction:
  # Art. 7 ter.3, párrafo segundo: «Cuando la base imponible total del contribuyente no supere el
  # importe de 52.800 euros en el caso de tributación individual y de 84.480 euros en el de
  # tributación conjunta, el límite máximo de la deducción es de 1.000 euros». Es el escalón
  # exterior del apartado 3 y por eso es también la puerta del cálculo: por encima de él el
  # precepto no fija ningún tope y la deducción no se practica. «No supere» es un máximo inclusivo
  # (ADR 003 §1.1) y los umbrales son de la declaración.
  definition income_limit_met equals
    general_tax_base + savings_tax_base
      <= (if filing_mode = Individual then $52,800 else $84,480)

  # Art. 7 ter.5: «En cuanto a los contribuyentes mencionados en el apartado 2 con destino efectivo
  # en la isla de Mallorca o en la isla de Formentera, los límites máximos de la deducción ... se
  # reducirán un 30 % o se incrementarán un 30 %, respectivamente». El coeficiente multiplica al
  # tope, no al gasto, y es la unidad cuando el apartado 5 no procede: destino en las demás islas y
  # contribuyentes del apartado 1, a quienes el precepto no alcanza (el llamador entrega en ese caso
  # `OtherIsland`, según el contrato del módulo).
  definition island_adjustment_coefficient equals
    match destination_island with pattern
    -- Mallorca: 70%
    -- Formentera: 130%
    -- OtherIsland: 100%

  # Art. 7 ter.3 y 7 ter.5, párrafo segundo. El tope del apartado 3 —2.000 euros hasta 33.000 en
  # individual o 52.800 en conjunta; 1.000 euros en el escalón siguiente, que es el `else` de la
  # escalera (ADR 003 §1.2)— se multiplica por el coeficiente de isla y por los «días de destino en
  # cada una de las islas» sobre los días del período impositivo. Todo se compone en `decimal`
  # (ADR 003 §3.d.1), la fracción de días se acota en `[0, 1]` (ADR 003 §3.e.2) y el divisor se
  # protege con `Integer.max of (period_days, 1)`, de modo que un período de cero días no divide
  # por cero y deja la deducción en `$0` (ADR 003 §4.4).
  definition annual_cap equals
    (if general_tax_base + savings_tax_base
          <= (if filing_mode = Individual then $33,000 else $52,800)
      then 2000.0
      else 1000.0)
      * island_adjustment_coefficient
      * (Decimal.min of 100%,
          (Decimal.max of 0.0,
            ((decimal of days_at_destination)
              / (decimal of (Integer.max of (period_days, 1))))))

  # Art. 7 ter.1: el 40 % de los gastos satisfechos durante el ejercicio, con el tope del apartado 3
  # ya ajustado por isla y prorrateado por días. El mínimo se toma sobre la cadena en `decimal` y no
  # se redondea a céntimos antes del último paso (ADR 003 §3.d.1).
  definition deduction_amount equals
    Decimal.min of (40% * (decimal of eligible_expenses)), annual_cap

  # Art. 7 ter.3: por encima del escalón exterior del apartado 3 no hay límite máximo ni, por tanto,
  # deducción; el llamador puede además entregar `$0` en `eligible_expenses` cuando el contribuyente
  # no percibe el complemento del apartado 1 ni ocupa un puesto del apartado 2.
  label no_right_to_hard_to_fill_post_deduction_art_7_ter
  definition hard_to_fill_post_deduction equals $0

  # Art. 7 ter.1, 3 y 5: el importe de la deducción, con la única conversión de la cadena a `money`
  # (ADR 003 §3.d.1) y el suelo en `$0` de las deducciones en cuota (ADR 003 §4.1), porque un gasto
  # negativo es un dato fuera de dominio del llamador y no puede devolver una deducción negativa.
  label hard_to_fill_post_deduction_art_7_ter
  exception no_right_to_hard_to_fill_post_deduction_art_7_ter
  definition hard_to_fill_post_deduction
  under condition income_limit_met
  consequence equals
    Money.max of ($0, ($1.00 * deduction_amount))
```
