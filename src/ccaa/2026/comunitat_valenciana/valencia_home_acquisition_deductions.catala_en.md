> Module Valencia_home_acquisition_deductions
> Using Fiscal_types

# Ley 13/1997 (Comunitat Valenciana) — Art. 4.Uno.k), l) y m). Deducciones por adquisición y rehabilitación de la vivienda habitual

Las tres letras del apartado uno del art. 4 de la Ley 13/1997, de 23 de diciembre, del tramo
autonómico del Impuesto sobre la Renta de las Personas Físicas y restantes tributos cedidos de la
Comunitat Valenciana, que minoran la cuota íntegra autonómica por las cantidades destinadas a la
adquisición o rehabilitación de la vivienda habitual: la de los contribuyentes de edad igual o
inferior a 35 años, la de las personas con discapacidad y la que premia haber destinado a esa
vivienda cantidades procedentes de ayudas públicas.

Texto literal copiado sin modificar de `sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md`
(norma `CCAA_COMUNITAT_VALENCIANA` del `sources/MANIFEST.json`, commit
`fe91e63d31181f172770bac1a8323c7060837d8b`, líneas 420 a 424, 426 a 430 y 432 a 438). Es la
redacción vigente en el ejercicio 2026: el cuerpo del fichero incorpora el art. 18 de la Ley
5/2026, de 31 de julio, con efectos 1 de enero de 2026, y la redacción con efectos 1 de enero de
2027 que el mismo fichero lleva en una nota «Téngase en cuenta» no se transcribe ni se usa
(`sources/README.md`, «Comunitat Valenciana»: las dos redacciones entraron en el mismo commit y no
hay instantánea `pre2027` posible; `AGENTS.md` §5.10).

Decisiones de modelado que la letra de los tres preceptos no cierra y que se aplican en este
módulo:

1. **El 5 % de k) y l) y el coeficiente del apartado Cinco.** Las dos letras son deducciones de
   **cuantía fija** a los efectos del art. 4.Cinco.1 y su coeficiente multiplica el **importe**
   —no un límite en euros, que estas letras no tienen—, como fija el ADR 005 §12 para las letras
   a, b, c, d, g, h, k, l, v, w, y y ab. La deducción es, por tanto, 5 % × cantidades × coeficiente,
   con la cadena compuesta en `decimal` y una sola conversión a `money` (ADR 003 §3.d.1).
2. **Edad a la fecha de devengo (letra k).** «contribuyentes de edad igual o inferior a 35 años a
   la fecha de devengo del impuesto» se modela como `taxpayer_age <= 35`: «igual o inferior a» es el
   operador cerrado por el extremo inferior de la tabla del ADR 003 §1.1 y el valor exacto queda
   dentro. La edad llega cumplida y calculada por el llamador con `Fiscal_types.CompletedAge` a la
   fecha de devengo del Impuesto (ADR 002, integrado en el ADR 003 §1.3); el `scope` no la
   recalcula.
3. **La exclusión de los intereses es del llamador (letras k y l).** Las dos letras deducen «las
   cantidades satisfechas … excepción hecha de la parte de las mismas correspondiente a
   intereses», de modo que la base entra ya sin esa parte en `acquisition_amount_excluding_
   interest`. Los intereses son un dato del préstamo que no está en `sources/` y el propio precepto
   remite el concepto de vivienda habitual y de adquisición a la normativa estatal reguladora del
   impuesto: el módulo no recalcula ni la base ni el concepto (ADR 003 §4.2).
4. **El límite de base liquidable (letras k y l).** El párrafo segundo de las dos letras remite a
   los límites del párrafo primero del apartado Cuatro —30.000 y 47.000 euros, con el escalado que
   confirma el ADR 005 §12—, aplicados a la suma de las dos bases liquidables del contribuyente.
   Esos límites los publica `ValenciaDeductionsIncomeLimits` del ticket W2-CV-03, que este módulo
   consume como `general_income_limit_met` y no vuelve a calcular. El requisito entra en positivo en
   la condición que devenga la deducción, sin ninguna condición `not` (`AGENTS.md` §1.2).
5. **El requisito de patrimonio del art. 4.Dos (letras k, l y m).** El apartado Dos condiciona «la
   aplicación de las deducciones recogidas en las letras j, k, l, m y o» a que el patrimonio
   comprobado crezca, al menos, en la cuantía de las inversiones. El «importe comprobado del
   patrimonio» es el resultado de un procedimiento de comprobación que no está en `sources/`, así
   que entra como atestación del llamador en `wealth_increase_covers_investment` y no se recalcula
   (ADR 003 §4.2). La letra m) está enumerada y su `scope` recibe también la atestación: sin ella la
   deducción es `$0` (ADR 009 §9).
6. **Compatibilidad e incompatibilidad entre las tres letras.** El párrafo tercero de k) y l)
   declara expresamente la compatibilidad de cada una con las otras dos, de modo que el módulo
   publica las tres deducciones por separado y no las suma ni las excluye entre sí. El párrafo final
   de m) sí priva de la deducción a «los contribuyentes que se hubieran aplicado por dichas
   cantidades procedentes de ayudas públicas alguna de las deducciones contempladas en las letras k
   y l»: es una elección del contribuyente sobre deducciones ya practicadas, y el contrato congelado
   de `ValenciaPublicAidHomeDeduction` no lleva el dato, así que la resuelve el llamador y se anota
   como duda al cerrar el ticket.
7. **El grado de discapacidad y la naturaleza del tramo del 33 % (letra l).** «un grado de
   discapacidad igual o superior al 65 %; o un grado de discapacidad intelectual o mental reconocido
   de manera permanente igual o superior al 33 %» se modela con `Fiscal_types.DisabilityLevel` más
   el booleano `permanent_intellectual_or_mental_disability` que añade la recongelación del ADR 009
   §9, con el mismo criterio que el ADR 005 §19 fijó para el ascendiente de la letra h): `AtLeast65`
   cubre el primero y da derecho sin mirar la naturaleza del grado; `Between33And65` solo da derecho
   con el booleano a *true*, porque el tipo de la enumeración no distingue un grado físico de uno
   intelectual o mental ni su permanencia; y `None` no da derecho nunca. Sin el booleano, un grado
   físico del 40 % cobraría una deducción que el texto reserva al grado intelectual o mental
   permanente. El `scope` compara el constructor recibido, como hacen `Valencia_minimum` y la letra
   g) del mismo artículo.
8. **El importe de la letra m) se elige por el hecho, no por el importe.** «la cantidad que proceda
   de entre las siguientes» se resuelve con `urban_rehabilitation_area_aid`: cuando la ayuda se
   destina a la rehabilitación edificatoria y a la regeneración y renovación urbanas de los barrios
   y conjuntos que enumera el segundo guion, la deducción es el tipo medio de gravamen general
   autonómico aplicado a la ayuda; en cualquier otro caso es la cuantía fija de 112 euros. El tipo
   medio lo publica `ValenciaGeneralScale` y entra como `optional of decimal`, porque sin cuota
   íntegra autonómica no está definido y el precepto no prevé un tipo cero (ADR 003 §3.e.4).
9. **El tipo medio ausente anula la rama del tipo, no la cuantía fija.** Con
   `urban_rehabilitation_area_aid` a *true* y `regional_general_average_tax_rate` ausente no hay
   cantidad que aplicar y la deducción es `$0`; con el hecho a *false* la cuantía de 112 euros no
   necesita el tipo y se devenga igual.
10. **Los 112 euros son una cuantía fija por contribuyente.** No dependen de la cuantía de la ayuda
    —el precepto los hace depender de haber destinado a la vivienda cantidades procedentes de una
    subvención de la Generalitat, un hecho que el llamador atestigua al invocar el `scope`— ni se
    reparten entre declarantes, porque cada contribuyente computa los suyos. La letra m) tampoco
    figura en la enumeración del art. 4.Cinco.1, así que su importe no lleva coeficiente y el
    contrato congelado no recibe ninguno.
11. **El prorrateo por ejercicios de imputación alcanza a las dos cuantías.** El guion de los 112
    euros manda prorratear «el importe de la deducción» entre los ejercicios en que se imputen las
    ayudas, y el contrato congelado da un solo `imputation_years` y un solo
    `internal deductible_aid_amount` para todo el `scope`, además de la nota de redondeo del
    backlog, que pide expresamente el reparto en la rama del tipo medio: el reparto se aplica a las
    dos ramas, dividiendo en `decimal` una sola vez (ADR 003 §3.d.2).
12. **Divisor a salvo de cero.** `imputation_years` llega con la precondición «>= 1» del llamador y
    el denominador se acota con `Integer.max of (imputation_years, 1)`, de modo que un cero fuera de
    contrato no llega a la división (ADR 003 §4.4).
13. **Redondeo único y suelo en `$0` en las tres letras (ADR 003 §3.d.1 y §4.1).** Todo el cálculo
    se arrastra en `decimal` y se convierte a `money` una sola vez, en el último paso; ninguna
    cadena encadena dos productos o divisiones sobre `money`. La salida de cada deducción se acota
    en `$0`, porque una deducción en cuota es una minoración y su importe nunca es negativo, y el
    suelo se aplica también a un coeficiente fuera de dominio.

## Artículo 4.Uno.k). Deducción por primera adquisición de vivienda habitual de los contribuyentes de edad igual o inferior a 35 años

k) Por cantidades destinadas a la primera adquisición de su vivienda habitual por contribuyentes de edad igual o inferior a 35 años a la fecha de devengo del impuesto: el 5 % de las cantidades satisfechas durante el período impositivo por la primera adquisición de vivienda que constituya o vaya a constituir la residencia habitual del contribuyente, excepción hecha de la parte de las mismas correspondiente a intereses. A estos efectos, se estará al concepto de vivienda habitual y de adquisición de la misma recogidos en la normativa estatal reguladora del impuesto.

La suma de la base liquidable general y de la base liquidable del ahorro del contribuyente no deberá ser superior a los límites establecidos en el párrafo primero del apartado cuatro de este artículo.

La aplicación de esta deducción resultará compatible con la de las recogidas en las letras j) y l) de este apartado Uno.

## Artículo 4.Uno.l). Deducción por adquisición de vivienda habitual por personas con discapacidad

l) Por cantidades destinadas a la adquisición de vivienda habitual por personas con un grado de discapacidad igual o superior al 65 %; o un grado de discapacidad intelectual o mental reconocido de manera permanente igual o superior al 33 %: el 5 % de las cantidades satisfechas, durante el período impositivo, por la adquisición de la vivienda que constituya o vaya a constituir la residencia habitual del contribuyente, excepción hecha de la parte de las mismas correspondiente a intereses. A estos efectos, se estará al concepto de vivienda habitual y de adquisición de la misma recogidos en la normativa estatal reguladora del impuesto.

La suma de la base liquidable general y de la base liquidable del ahorro del contribuyente no deberá ser superior a los límites establecidos en el párrafo primero del apartado cuatro de este artículo.

La aplicación de esta deducción resultará compatible con la de las recogidas en las letras j y k de este apartado Uno.

## Artículo 4.Uno.m). Deducción por cantidades destinadas a la adquisición o rehabilitación de vivienda habitual procedentes de ayudas públicas

m) Por cantidades destinadas a la adquisición o rehabilitación de vivienda habitual, procedentes de ayudas públicas, la cantidad que proceda de entre las siguientes:

– 112 euros por cada contribuyente, siempre que este haya efectivamente destinado, durante el período impositivo, a la adquisición o rehabilitación de la vivienda que constituya o vaya a constituir su residencia habitual, cantidades procedentes de una subvención a tal fin concedida por la Generalitat, con cargo a su propio presupuesto o al del Estado. En el caso de que, por aplicación de las reglas de imputación temporal de ingresos de la normativa estatal reguladora del impuesto, dichas ayudas se imputen como ingreso por el contribuyente en varios ejercicios, el importe de la deducción se prorrateará entre los ejercicios en que se produzca tal imputación.

– La cantidad que resulte de aplicar el tipo medio de gravamen general autonómico sobre la cuantía de la ayuda pública, siempre que el contribuyente haya efectivamente destinado, durante el período impositivo, a la adquisición o rehabilitación de la vivienda que constituya o vaya a constituir su residencia habitual, las cantidades procedentes de la ayuda pública a tal fin concedida por la Generalitat, con cargo a su propio presupuesto o al del Estado, en el ámbito de la rehabilitación edificatoria y regeneración y renovación urbana en aquellos barrios o conjuntos de edificios y viviendas que precisen la demolición y sustitución de sus edificios, la reurbanización de sus espacios libres o la revisión de sus equipamientos y dotaciones, incluyendo en su caso el realojo temporal de los residentes. A estos efectos, se estará al concepto de vivienda habitual y de adquisición y rehabilitación de la misma recogido en la normativa estatal reguladora del impuesto.

En ningún caso podrán ser beneficiarios de esta deducción los contribuyentes que se hubieran aplicado por dichas cantidades procedentes de ayudas públicas alguna de las deducciones contempladas en las letras k y l de este mismo apartado.

## El `scope` del ticket

La `catala-metadata` es la congelada por el Planner en `docs/wave2_backlog/comunitat_valenciana.json`
(ticket `W2-CV-10`, huella `314091509bcfb36aa32162103b16b17a02c2f8e2acb9f6e66ec4d4443df30618`) y se
reproduce aquí completa y sin cambios; la huella es la de la recongelación del ADR 009 §9, que añade
`permanent_intellectual_or_mental_disability` a la letra l) y `wealth_increase_covers_investment` a la
letra m). La `catala-metadata` congelada no lleva sub-scopes, así que
el bloque `catala` de abajo la pega entera, tal cual.

```catala-metadata
declaration scope ValenciaYoungFirstHomeDeduction:
  # Art. 4.Uno.k): «el 5 % de las cantidades satisfechas durante el período impositivo por la
  # primera adquisición de vivienda que constituya o vaya a constituir la residencia habitual del
  # contribuyente, excepción hecha de la parte de las mismas correspondiente a intereses».
  input taxpayer_age content integer
  input acquisition_amount_excluding_interest content money
  input general_income_limit_met content boolean
  input deduction_amount_coefficient content decimal
  # Art. 4.Dos: requisito de incremento del patrimonio comprobado.
  input wealth_increase_covers_investment content boolean
  output young_first_home_deduction content money

declaration scope ValenciaDisabledHomeAcquisitionDeduction:
  # Art. 4.Uno.l): el mismo 5 % «por personas con un grado de discapacidad igual o superior al
  # 65 %; o un grado de discapacidad intelectual o mental reconocido de manera permanente igual o
  # superior al 33 %», con la misma exclusión de los intereses.
  input disability_level content Fiscal_types.DisabilityLevel
  # «o un grado de discapacidad intelectual o mental reconocido de manera permanente igual o
  # superior al 33 %»: `Fiscal_types.DisabilityLevel` no distingue la naturaleza del grado, así
  # que la banda `Between33And65` solo da derecho si este dato es verdadero; con `AtLeast65` no
  # importa (ADR 009 §9, mismo criterio que ADR 005 §19 para la letra h).
  input permanent_intellectual_or_mental_disability content boolean
  input acquisition_amount_excluding_interest content money
  input general_income_limit_met content boolean
  input deduction_amount_coefficient content decimal
  input wealth_increase_covers_investment content boolean
  output disabled_home_acquisition_deduction content money

declaration scope ValenciaPublicAidHomeDeduction:
  # Art. 4.Uno.m): «112 euros por cada contribuyente» o «La cantidad que resulte de aplicar el
  # tipo medio de gravamen general autonómico sobre la cuantía de la ayuda pública» en el ámbito
  # de la rehabilitación edificatoria y la regeneración y renovación urbanas.
  input public_aid_amount content money
  input urban_rehabilitation_area_aid content boolean
  # Tipo medio de gravamen general autonómico que publica Valencia_scale (art. 4.Uno.m).
  input regional_general_average_tax_rate content optional of decimal
  # «En el caso de que ... dichas ayudas se imputen como ingreso ... en varios ejercicios, el
  # importe de la deducción se prorrateará entre los ejercicios en que se produzca tal
  # imputación». Precondición: >= 1.
  input imputation_years content integer
  # Art. 4.Dos: «La aplicación de las deducciones recogidas en las letras j, k, l, m y o del
  # apartado uno precedente requerirá que el importe comprobado del patrimonio del contribuyente
  # al finalizar el periodo impositivo exceda del valor que arrojase su comprobación al comienzo
  # del mismo en, al menos, la cuantía de las inversiones realizadas»: la letra m) está
  # enumerada y sin el requisito la deducción es 0 (ADR 009 §9).
  input wealth_increase_covers_investment content boolean
  internal deductible_aid_amount content decimal
  output public_aid_home_deduction content money
```

## El cálculo de las tres deducciones

Las letras k) y l) devengan el 5 % de las cantidades satisfechas —ya sin intereses, ya con el
coeficiente del apartado Cinco— solo si concurren la edad o el grado, el límite de base liquidable
del párrafo segundo y la atestación de patrimonio del apartado Dos (decisiones 1 a 7). La letra m)
elige la cuantía por el hecho del segundo guion, prorratea lo elegido entre los ejercicios de
imputación y también exige la atestación de patrimonio, porque el apartado Dos la enumera
(decisiones 5 y 8 a 12). Las tres arrastran la cadena en `decimal`, convierten a `money` una sola vez
y acotan el resultado en `$0` (decisión 13).

```catala
scope ValenciaYoungFirstHomeDeduction:
  # Art. 4.Uno.k), párrafos primero a segundo y art. 4.Dos: sin la edad, sin el límite de base
  # liquidable del párrafo primero del apartado Cuatro o sin la atestación de patrimonio del
  # apartado Dos no hay deducción (decisiones 2, 4 y 5). La regla base no niega ningún supuesto con
  # una condición negativa: la concede la excepción, que enumera los requisitos en positivo
  # (`AGENTS.md` §1.2).
  label no_right_to_young_first_home_deduction_art_4_uno_k
  definition young_first_home_deduction equals $0

  # Art. 4.Uno.k): «por contribuyentes de edad igual o inferior a 35 años a la fecha de devengo del
  # impuesto» —35 cumplidos o menos, ADR 003 §1.1— y «el 5 % de las cantidades satisfechas …
  # excepción hecha de la parte de las mismas correspondiente a intereses». El coeficiente del
  # art. 4.Cinco.1 multiplica el importe, porque la letra es de cuantía fija (ADR 005 §12), y la
  # base llega ya sin intereses (decisión 3). El producto se compone en `decimal` y la conversión a
  # `money` es única (ADR 003 §3.d.1); el suelo en `$0` acota la salida, también con un coeficiente
  # fuera de dominio (ADR 003 §4.1).
  label young_first_home_deduction_art_4_uno_k
  exception no_right_to_young_first_home_deduction_art_4_uno_k
  definition young_first_home_deduction
  under condition
    taxpayer_age <= 35
    and general_income_limit_met
    and wealth_increase_covers_investment
  consequence equals
    Money.max of $0,
      ($1.00 * (5% * deduction_amount_coefficient
                 * decimal of acquisition_amount_excluding_interest))

scope ValenciaDisabledHomeAcquisitionDeduction:
  # Art. 4.Uno.l), párrafos primero a segundo y art. 4.Dos: sin el grado de discapacidad, sin el
  # límite de base liquidable o sin la atestación de patrimonio no hay deducción (decisiones 4 a 7).
  label no_right_to_disabled_home_acquisition_deduction_art_4_uno_l
  definition disabled_home_acquisition_deduction equals $0

  # Art. 4.Uno.l): «personas con un grado de discapacidad igual o superior al 65 %; o un grado de
  # discapacidad intelectual o mental reconocido de manera permanente igual o superior al 33 %» se
  # modelan con el constructor `AtLeast65` —que da derecho sin mirar la naturaleza del grado— y con
  # `Between33And65`, que solo da derecho si el dato propio
  # `permanent_intellectual_or_mental_disability` es verdadero (decisión 7 y ADR 009 §9, mismo
  # criterio que el ADR 005 §19 para la letra h). El resto de la cadena es la de la letra k): el 5 %
  # con el coeficiente del art. 4.Cinco.1 sobre la base ya sin intereses, en `decimal`, con una sola
  # conversión a `money` y el suelo en `$0` (ADR 003 §3.d.1 y §4.1).
  label disabled_home_acquisition_deduction_art_4_uno_l
  exception no_right_to_disabled_home_acquisition_deduction_art_4_uno_l
  definition disabled_home_acquisition_deduction
  under condition
    (disability_level = AtLeast65
     or (disability_level = Between33And65
         and permanent_intellectual_or_mental_disability))
    and general_income_limit_met
    and wealth_increase_covers_investment
  consequence equals
    Money.max of $0,
      ($1.00 * (5% * deduction_amount_coefficient
                 * decimal of acquisition_amount_excluding_interest))

scope ValenciaPublicAidHomeDeduction:
  # Art. 4.Uno.m): la cantidad que «proceda de entre las siguientes» —112 euros por contribuyente o
  # el tipo medio de gravamen general autonómico sobre la cuantía de la ayuda— se elige por el hecho
  # del segundo guion y se prorratea entre los ejercicios en que se imputen las ayudas
  # (decisiones 8 a 12). El tipo medio ausente deja la rama del tipo en cero y no toca la cuantía
  # fija (decisión 9). Todo se divide en `decimal` y el divisor se acota a 1 (ADR 003 §4.4 y
  # §3.d.2).
  definition deductible_aid_amount equals
    Decimal.max of 0.0,
      ((if urban_rehabilitation_area_aid then
          (match regional_general_average_tax_rate with pattern
           -- Absent: 0.0
           -- Present content average_tax_rate:
                average_tax_rate * decimal of public_aid_amount)
        else 112.0)
       / (decimal of (Integer.max of (imputation_years, 1))))

  # Art. 4.Uno.m), párrafos primero a segundo y art. 4.Dos: sin la atestación de incremento del
  # patrimonio comprobado no hay deducción, porque el apartado Dos enumera también la letra m)
  # (decisión 5 y ADR 009 §9). La regla base no niega el supuesto con una condición negativa: lo
  # concede la excepción, que enumera el requisito en positivo (`AGENTS.md` §1.2).
  label no_right_to_public_aid_home_deduction_art_4_uno_m
  definition public_aid_home_deduction equals $0

  # Art. 4.Uno.m): el importe prorrateado se convierte a `money` una sola vez (ADR 003 §3.d.1) y la
  # deducción nunca es negativa (ADR 003 §4.1); el suelo ya está aplicado sobre la magnitud en
  # `decimal`, así que el producto de abajo no puede bajar de `$0`.
  label public_aid_home_deduction_art_4_uno_m
  exception no_right_to_public_aid_home_deduction_art_4_uno_m
  definition public_aid_home_deduction
  under condition
    wealth_increase_covers_investment
  consequence equals
    $1.00 * deductible_aid_amount
```
