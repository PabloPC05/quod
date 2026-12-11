> Module Valencia_home_works_deduction
> Using Fiscal_types

# W2-CV-17 — Deducción por obras de conservación o mejora de la vivienda habitual (art. 4.Uno.w)

Deducción de la cuota íntegra autonómica valenciana por las obras de conservación o mejora de la
calidad, sostenibilidad y accesibilidad realizadas en la vivienda habitual. El `scope` calcula el
importe de la deducción; la aplicación a la cuota líquida autonómica es del ticket de cierre
(ADR 004 §2).

Texto literal copiado sin modificar de `sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md`
(norma `CCAA_COMUNITAT_VALENCIANA` del `sources/MANIFEST.json`, commit
`fe91e63d31181f172770bac1a8323c7060837d8b`), líneas 606–626.

Decisiones de modelado que la letra del precepto no cierra y que se aplican aquí:

1. **El 50 % es el porcentaje aplicable, no un techo discrecional.** El párrafo tercero dice «El
   importe de la deducción ascenderá hasta un 50 por ciento» cuando las obras van dirigidas a
   mejorar la accesibilidad de personas con un grado de discapacidad igual o superior al 33 %. El
   Manual de Renta 2025 lee «El 50 por 100 de las cantidades satisfechas» y la persona con
   discapacidad puede ser el propio contribuyente u otra persona que conviva con él (ADR 005 §16).
   Por eso `deduction_percentage` vale 50 % cuando concurre el hecho y 20 % en el resto de casos.
2. **La exclusión de la letra b) y el límite de renta son derecho a la deducción, no datos del
   cálculo.** Las inversiones en energías renovables a las que resulte de aplicación la deducción de
   la letra o) del mismo apartado no dan derecho a esta deducción, y el párrafo primero exige que
   la suma de la base liquidable general y del ahorro no supere el límite del art. 4.Cuatro. Se
   modelan con una regla general de importe `$0` y una `exception` que concede la deducción, sin
   condiciones negativas en la regla general (AGENTS.md §1.2 y ADR 003 §4.3).
3. **La parte subvencionada minora la base.** La letra c) excluye «la parte de la inversión
   financiada con subvenciones públicas», de modo que la base es `works_amount -
   public_subsidy_amount`, acotada en `$0` (ADR 003 §4.1). El llamador entrega la base ya depurada
   de los pagos en efectivo, que el precepto excluye y el módulo no puede comprobar.
4. **La base máxima de 5.500 euros se pondera por el porcentaje de titularidad.** El párrafo final
   dice que, cuando concurran varios contribuyentes con derecho sobre una misma vivienda, «la base
   máxima anual de deducción se ponderará para cada uno de ellos en función de su porcentaje de
   titularidad en el inmueble». El porcentaje es una fracción y se acota en `[0, 1]` (ADR 003
   §3.e.2): un dato fuera de dominio no puede agrandar la base más allá del inmueble.
5. **Redondeo único.** El porcentaje (20 % o 50 %), la ponderación de la base por el porcentaje de
   titularidad y la minoración del coeficiente del art. 4.Cinco se arrastran en `decimal` y se
   convierten a `money` una sola vez al final (ADR 003 §3.d.1). El coeficiente del art. 4.Cinco
   multiplica el importe de la deducción (ADR 005 §12).
6. **Deducción nunca negativa.** El importe completo se acota en `$0` en la misma cadena `decimal`,
   sin añadir un redondeo: una deducción en cuota es una minoración y su importe nunca es negativo,
   tampoco cuando el dato fuera de dominio es la cantidad satisfecha (que anula la base) o el
   coeficiente del art. 4.Cinco (que invierte el signo del producto) (ADR 003 §4.1; para el
   coeficiente, ADR 005 §19).

## Artículo 4.Uno.w). Deducción por obras de conservación o mejora de la calidad, sostenibilidad y accesibilidad en la vivienda habitual, efectuadas en el período.

w) Deducción por obras de conservación o mejora de la calidad, sostenibilidad y accesibilidad en la vivienda habitual, efectuadas en el período.

Los contribuyentes cuya suma de la base liquidable general y de la base liquidable del ahorro no sea superior a los límites establecidos en el párrafo primero del apartado cuatro del artículo cuarto de esta ley, podrán deducirse por las obras realizadas durante el ejercicio en la vivienda habitual de la que sean propietarios o titulares de un derecho real de uso y disfrute, o en el edificio en la que esta se encuentre, siempre que tengan por objeto su conservación o la mejora de la calidad, sostenibilidad y accesibilidad, en los términos previstos por los planes estatales de fomento del alquiler de viviendas, la rehabilitación edificatoria y la regeneración y renovación urbanas que estén vigentes a fecha de devengo y, además, den cumplimiento a lo dispuesto en la normativa autonómica en materia de accesibilidad, rehabilitación, diseño y calidad en la vivienda.

El importe de la deducción ascenderá al 20 por ciento de las cantidades satisfechas en el periodo impositivo por las obras realizadas. El importe de la deducción ascenderá hasta un 50 por ciento de las cantidades satisfechas en el mismo período impositivo por las obras realizadas dirigidas a mejorar la accesibilidad de personas con un grado de discapacidad igual o superior al 33 %.

No darán derecho a practicar esta deducción:

a) Las obras que se realicen en plazas de garaje, jardines, parques, piscinas e instalaciones deportivas y otros elementos análogos, excepto si se trata de obras dirigidas a mejorar la accesibilidad de personas con un grado de discapacidad igual o superior al 33 %.

b) Las inversiones para el aprovechamiento de fuentes de energía renovables en la vivienda habitual a las que resulte de aplicación la deducción prevista en la letra o del apartado uno del artículo cuarto de esta ley.

c) La parte de la inversión financiada con subvenciones públicas.

Será requisito para la aplicación de esta deducción la identificación, mediante su número de identificación fiscal, de las personas o entidades que realicen materialmente las obras.

La base de esta deducción estará constituida por las cantidades satisfechas, mediante tarjeta de crédito o débito, transferencia bancaria, cheque nominativo o ingreso en cuentas en entidades de crédito, a las personas o entidades que realicen tales obras. En ningún caso darán derecho a practicar estas deducciones las cantidades satisfechas mediante entregas de dinero de curso legal.

La base máxima anual de esta deducción será de 5.500 euros.

Cuando concurran varios contribuyentes declarantes con derecho a practicar la deducción respecto de una misma vivienda, la base máxima anual de deducción se ponderará para cada uno de ellos en función de su porcentaje de titularidad en el inmueble.

Esta es la `catala-metadata` congelada por el Planner (`docs/wave2_backlog/comunitat_valenciana.json`,
huella `c1ac5922dd9980f0cd47e5bbf7064c7ed78fd78e611ce51bf80e1a62ce734f0f`). No se modifica sin pasar
por el Planner.

```catala-metadata
declaration scope ValenciaHomeWorksDeduction:
  # Art. 4.Uno.w), párrafo tercero: «El importe de la deducción ascenderá al 20 por ciento de las
  # cantidades satisfechas en el periodo impositivo por las obras realizadas. El importe de la
  # deducción ascenderá hasta un 50 por ciento de las cantidades satisfechas en el mismo período
  # impositivo por las obras realizadas dirigidas a mejorar la accesibilidad de personas con un
  # grado de discapacidad igual o superior al 33 %». El 50 % es el porcentaje aplicable
  # cuando concurre el hecho, no un techo discrecional por debajo del cual el llamador elige
  # el porcentaje, y la persona con discapacidad puede ser el propio contribuyente u otra
  # persona que conviva con él: el dato es que las obras se dirigen a esa accesibilidad, no
  # quién sea el titular de la vivienda (ADR 005 §16).
  input works_amount content money
  input accessibility_works_for_disability_at_least_33 content boolean
  # Letra b) del párrafo «No darán derecho a practicar esta deducción»: las inversiones para el
  # aprovechamiento de fuentes de energía renovables a las que resulte de aplicación la deducción
  # de la letra o) de este mismo apartado no dan derecho a esta deducción.
  input renewable_energy_investment_under_letter_o content boolean
  # «La parte de la inversión financiada con subvenciones públicas» no da derecho a deducción.
  input public_subsidy_amount content money
  # «La base máxima anual de esta deducción será de 5.500 euros. Cuando concurran varios
  # contribuyentes declarantes con derecho a practicar la deducción respecto de una misma vivienda,
  # la base máxima anual de deducción se ponderará para cada uno de ellos en función de su
  # porcentaje de titularidad en el inmueble».
  input ownership_percentage content decimal
  input general_income_limit_met content boolean
  input deduction_amount_coefficient content decimal
  internal deduction_percentage content decimal
  internal weighted_base_limit content money
  output home_works_deduction content money
```

```catala
scope ValenciaHomeWorksDeduction:
  # Art. 4.Uno.w), párrafo tercero: 20 % general y 50 % cuando las obras van dirigidas a mejorar la
  # accesibilidad de personas con un grado de discapacidad igual o superior al 33 %. El 50 % es el
  # porcentaje aplicable, no un techo discrecional (ADR 005 §16, nota 1).
  definition deduction_percentage equals
    if accessibility_works_for_disability_at_least_33 then 50% else 20%

  # Art. 4.Uno.w), párrafo final: «La base máxima anual de esta deducción será de 5.500 euros» y se
  # pondera «en función de su porcentaje de titularidad en el inmueble». La titularidad es una
  # fracción y se acota en `[0, 1]` para que un dato fuera de dominio no agrande la base más allá
  # del inmueble (ADR 003 §3.e.2, nota 4).
  definition weighted_base_limit equals
    $1.00 * (5500.00 * (Decimal.min of 1.0, (Decimal.max of ownership_percentage, 0.0)))

  # Regla general del art. 4.Uno.w): sin el límite de renta del párrafo primero no hay deducción
  # (nota 2).
  label no_right_to_home_works_deduction_art_4_uno_w
  definition home_works_deduction equals $0

  # Art. 4.Uno.w), párrafo primero: el límite de renta concede la deducción. La base del párrafo
  # cuarto se minora con la parte subvencionada de la letra c) y se acota en `$0`; porcentaje,
  # ponderación y coeficiente del art. 4.Cinco se componen en `decimal` y la conversión a `money`
  # es única (notas 2, 3, 5 y 6). El importe entero se acota en `$0` dentro de la misma cadena
  # `decimal`: una deducción en cuota nunca es negativa, tampoco con un coeficiente del art. 4.Cinco
  # fuera de dominio (ADR 003 §4.1 y ADR 005 §19).
  label home_works_deduction_art_4_uno_w
  exception no_right_to_home_works_deduction_art_4_uno_w
  definition home_works_deduction
  under condition general_income_limit_met
  consequence equals
    $1.00 * (Decimal.max of 0.0,
               (deduction_amount_coefficient * deduction_percentage
                * (Decimal.max of 0.0,
                     (Decimal.min of
                        ((decimal of works_amount) - (decimal of public_subsidy_amount),
                         (decimal of weighted_base_limit))))))

  # Art. 4.Uno.w), letra b): las inversiones en energías renovables a las que resulte de aplicación
  # la deducción de la letra o) del mismo apartado no dan derecho a esta deducción. Se encadena
  # como excepción de la regla que concede la deducción, sin condiciones negativas (nota 2).
  label renewable_exclusion_art_4_uno_w_b
  exception home_works_deduction_art_4_uno_w
  definition home_works_deduction
  under condition renewable_energy_investment_under_letter_o
  consequence equals $0
```
