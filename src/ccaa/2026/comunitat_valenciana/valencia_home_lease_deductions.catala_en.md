> Module Valencia_home_lease_deductions
> Using Fiscal_types

# Ley 13/1997 (Comunitat Valenciana) — Artículo 4.Uno.n) y ñ). Deducciones por el arrendamiento de la vivienda habitual y por el traslado laboral

Dos deducciones de la cuota íntegra autonómica que retribuyen el alquiler de una vivienda. La letra
n) alcanza la vivienda habitual del contribuyente con un porcentaje y un límite escalonados por el
número de circunstancias personales que reúna el arrendatario: 20 por 100 y 800 euros sin ninguna,
25 por 100 y 950 euros con una, 30 por 100 y 1.100 euros con dos o más. La letra ñ) alcanza la
vivienda arrendada como consecuencia de trasladar la residencia a otro municipio por razón de una
actividad, con el 10 por 100 y un tope de 224 euros. Las dos prorratean el límite por los días de
vigencia del arrendamiento, lo reparten «por partes iguales» entre los declarantes con derecho,
reciben el coeficiente del art. 4.Cinco sobre ese límite y el propio precepto las declara
compatibles entre sí.

Texto literal copiado sin modificar de `sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md`
(norma `CCAA_COMUNITAT_VALENCIANA` del `sources/MANIFEST.json`, commit
`fe91e63d31181f172770bac1a8323c7060837d8b`): líneas 440 a 466 para la letra n) y 468 a 480 para la
letra ñ). Las notas de consolidación `<small>` del artículo no alcanzan a ninguna de las dos letras,
así que no hay redacción posterior que excluir (`AGENTS.md` §5.10).

## Artículo 4.Uno.n) — arrendamiento o pago por la cesión en uso de la vivienda habitual

n) Por arrendamiento o pago por la cesión en uso de la vivienda habitual, sobre las cantidades satisfechas en el periodo impositivo, siempre que figure de manera separada en el recibo que se le emita por la entidad titular la parte que se corresponda con este concepto.

– El 20 %, con el límite de 800 euros.

– El 25 %, con el límite de 950 euros, si el arrendatario reúne una de las siguientes condiciones, o del 30 %, con el límite de 1.100 euros, si reúne dos o más:

● Tener una edad igual o inferior a 35 años.

● Tener un grado de discapacidad igual o superior al 65 %, o un grado de discapacidad intelectual o mental reconocido de manera permanente igual o superior al 33 %.

● Tener la consideración de víctima de violencia de género según lo dispuesto en la Ley 7/2012, de 23 de noviembre, de la Generalitat, integral contra la violencia sobre la mujer en el ámbito de la Comunitat Valenciana.

Serán requisitos para el disfrute de esta deducción los siguientes:

1.º Que se trate del arrendamiento de la vivienda habitual del contribuyente, ocupada efectivamente por el mismo, siempre que la fecha del contrato sea posterior al 23 de abril de 1998 y su duración sea igual o superior a un año. A estos efectos, se estará al concepto de vivienda habitual recogido en la normativa estatal reguladora del impuesto.

2.º Que, durante al menos la mitad del periodo impositivo, ni el contribuyente ni ninguno de los miembros de su unidad familiar sean titulares, de manera individual o conjuntamente, de la totalidad del pleno dominio o de un derecho real de uso o disfrute constituido sobre otra vivienda distante a menos de cincuenta kilómetros de la vivienda arrendada, salvo que exista una resolución administrativa o judicial que les impida su uso como residencia. No se computará como otra vivienda la que su titular ceda a la Entidad Valenciana de Vivienda y Suelo para la cesión en alquiler social cuando la persona cedente sea mayor de 65 años y pase a ser usuaria de una vivienda colaborativa, de interés social, en régimen de cesión de uso.

En el caso de tratarse de una mujer víctima de violencia de género, a efectos de la aplicación de esta deducción, se considerará que no forma parte de la unidad familiar el cónyuge agresor no separado legalmente. Tampoco computará el inmueble que la contribuyente compartía con la persona agresora como residencia habitual.

3.º Que el contribuyente no tenga derecho por el mismo período impositivo a ninguna deducción por inversión en vivienda habitual.

4.º Que la suma de la base liquidable general y de la base liquidable del ahorro no sea superior a los límites establecidos en el párrafo primero del apartado cuatro de este artículo.

Esta deducción resultará compatible con la recogida en la letra ñ de este apartado.

El límite de esta deducción se prorrateará por el número de días en que permanezca vigente el arrendamiento dentro del periodo impositivo y en que se cumplan las circunstancias personales requeridas para la aplicación de los distintos porcentajes de deducción. Cuando dos o más contribuyentes declarantes del impuesto tengan derecho a la aplicación de esta deducción por una misma vivienda, el límite se prorrateará entre ellos por partes iguales. Esto último será de aplicación, en particular, en el supuesto de cónyuges sujetos al régimen económico matrimonial de gananciales que hayan satisfecho las rentas con cargo a bienes comunes, con independencia de quien figure en el contrato de arrendamiento.

## Artículo 4.Uno.ñ) — arrendamiento de una vivienda como consecuencia de una actividad en otro municipio

ñ) Por el arrendamiento de una vivienda, como consecuencia de la realización de una actividad, por cuenta propia o ajena, en municipio distinto de aquel en el que el contribuyente residía con anterioridad: el 10 % de las cantidades satisfechas en el periodo impositivo, con el límite de 224 euros.

Para tener derecho al disfrute de esta deducción será necesario el cumplimiento de los siguientes requisitos:

1.º Que la vivienda arrendada, radicada en la Comunitat Valenciana, diste más de 50 kilómetros de aquella en la que el contribuyente residía inmediatamente antes del arrendamiento.

2.º Que las cantidades satisfechas en concepto de arrendamiento no sean retribuidas por el empleador.

3.º Que la suma de la base liquidable general y de la base liquidable del ahorro no sea superior a los límites establecidos en el párrafo primero del apartado cuatro de este artículo.

El límite de esta deducción se prorrateará por el número de días en que permanezca vigente el arrendamiento dentro del periodo impositivo y, además, cuando dos o más contribuyentes declarantes del impuesto tengan derecho a la aplicación de esta deducción por una misma vivienda, el límite se prorrateará entre ellos por partes iguales.

Esta deducción resultará compatible con la recogida en la letra *n* de este apartado.

## Decisiones de modelado

1. **Un `scope` por letra.** Las dos deducciones retribuyen el alquiler de una vivienda, pero la n)
   exige que sea la habitual del contribuyente y la ñ) que se derive de un traslado de residencia por
   razón de una actividad; sus escalones y sus requisitos no se solapan y el precepto las declara
   compatibles, de modo que el llamador suma las dos salidas si concurren. Es lo que recoge el
   contrato congelado con `ValenciaPrimaryResidenceLeaseDeduction` y
   `ValenciaWorkRelocationLeaseDeduction`.
2. **El escalón de la letra n) es un único importe, no tres deducciones.** «El 20 %, con el límite de
   800 euros»; «El 25 %, con el límite de 950 euros, si el arrendatario reúne una de las siguientes
   condiciones, o del 30 %, con el límite de 1.100 euros, si reúne dos o más»: porcentaje y límite se
   mueven juntos, así que el `scope` resuelve primero el porcentaje del escalón —contando las tres
   circunstancias personales del párrafo tercero— y deriva de él el límite en euros (800, 950 o
   1.100), con una sola decisión por escalón.
3. **El porcentaje se aplica sobre el alquiler y el tope escalonado se pone al final.** El texto
   retribuye «las cantidades satisfechas» con un porcentaje y le pone un límite en euros; el mínimo
   entre las dos ramas se toma en `decimal` y con el límite ya minorado por el coeficiente y
   prorrateado por días y por declarantes, que es lo que el precepto ajusta (ADR 003 §3.d.1).
4. **El coeficiente del art. 4.Cinco minora el límite, no el resultado.** La letra e) y la letra
   n) están en la enumeración de deducciones de porcentaje con límite en euros del ADR 005 §12, que
   fija `min(porcentaje × base; límite × coeficiente)` y no `min(porcentaje × base; límite) ×
   coeficiente`. En la ñ) el límite minorado es el de 224 euros. El coeficiente llega ya calculado en
   `deduction_amount_coefficient` desde el ticket W2-CV-03 y el módulo no rehace la fórmula del
   apartado Cinco.
5. **El límite se prorratea por días y se reparte entre declarantes antes del mínimo.** El último
   párrafo de la letra n) y el cuarto de la ñ) dicen que se prorratea «el límite», no el resultado, y
   por eso el reparto entre los contribuyentes con derecho y el prorrateo por días de vigencia se
   aplican al límite ya minorado; prorratear el resultado del mínimo reduciría el porcentaje cuando es
   él quien topa, que es justo lo que el texto no manda.
6. **Prorrateo por días en un único cociente.** «El número de días en que permanezca vigente el
   arrendamiento dentro del periodo impositivo y en que se cumplan las circunstancias personales
   requeridas para la aplicación de los distintos porcentajes» es un solo dato del llamador: los días
   de vigencia y de concurrencia de las circunstancias del escalón aplicado. Contarlos exige el
   contrato de arrendamiento y el calendario del período, que no están en `sources/`, así que entran
   ya resueltos como `lease_days_within_period` sobre `period_days` (ADR 003 §4.2).
7. **Redondeo único (ADR 003 §3.d.1).** La cadena de cada letra —el porcentaje sobre el alquiler, el
   límite escalonado, el coeficiente, el prorrateo por días, el reparto entre declarantes y el
   mínimo— se arrastra en `decimal` y se convierte a `money` una sola vez al final, con `$1.00 * (…)`.
   Nunca hay dos productos ni dos divisiones encadenados sobre `money`.
8. **Divisores blindados y deducción nunca negativa (ADR 003 §4.4 y §4.1).** `period_days` y
   `taxpayers_sharing_deduction` son precondiciones del llamador (mayor que cero y mayor o igual que
   uno) y se acotan a 1 antes de dividir, para que un dato fuera de contrato no llegue al
   denominador; sin días de arrendamiento vigente no hay límite que prorratear y el importe es cero.
   Un alquiler o un coeficiente negativos están fuera de dominio y la salida se acota en `$0`: una
   deducción en cuota es una minoración y su importe no es negativo.
9. **Las tres circunstancias personales son datos del llamador.** La edad entra como años cumplidos a
   la fecha de devengo (ADR 002 y ADR 003 §1.3) y se compara con `<= 35`, que es «igual o inferior a
   35 años» (ADR 003 §1.1). El grado de discapacidad entra como `Fiscal_types.DisabilityLevel`: el
   65 % o más es `AtLeast65` y el 33 % o más es `Between33And65`, y la enumeración no distingue la
   naturaleza del grado, así que el dato propio `permanent_intellectual_or_mental_disability` la
   completa (ADR 005 §20, como §19 para la letra h): la condición del párrafo tercero se cumple con
   `AtLeast65`, o con `Between33And65` y el booleano a *true* —el grado intelectual o mental
   «reconocido de manera permanente»—, y no con `Between33And65` y el booleano a *false*, que es el
   grado físico que el texto no admite. La condición de víctima de violencia de género entra como
   booleano, porque la Ley 7/2012 que la define no está en `sources/`.
10. **Los requisitos que no se modelan entran como hechos del llamador.** El requisito 1.º de la letra
    n) —fecha del contrato posterior al 23 de abril de 1998, duración igual o superior a un año y
    concepto de vivienda habitual de la normativa estatal—, el 2.º —no ser titular de otra vivienda a
    menos de cincuenta kilómetros durante al menos la mitad del período, con sus salvedades— y los
    párrafos sobre la unidad familiar de la mujer víctima de violencia de género no se evalúan aquí:
    el llamador entrega solo los arrendamientos que los cumplen. El requisito 3.º sí se evalúa porque
    llega como booleano (`entitled_to_home_investment_deduction`), y el 4.º de las dos letras —el
    perímetro de renta del párrafo primero del apartado cuatro— entra como `general_income_limit_met`
    del ticket W2-CV-03.
11. **La letra ñ) solo evalúa sus tres requisitos.** El traslado por razón de una actividad «por
    cuenta propia o ajena» a un municipio distinto es el hecho que el llamador afirma al invocar el
    `scope`; lo que se comprueba es la distancia —«diste más de 50 kilómetros», `> 50`—, que el
    alquiler no lo retribuya el empleador y el perímetro de renta.
12. **Compatibilidad expresa con la letra hermana.** «Esta deducción resultará compatible con la
    recogida en la letra ñ)» y «con la recogida en la letra *n*»: el módulo publica los dos importes
    sin condicionar ninguno al otro y la suma la hace el llamador, que es la lectura del ADR 004 §2
    sobre las incompatibilidades declaradas.

## El `scope` del ticket

La `catala-metadata` congelada por el Planner para `docs/wave2_backlog/comunitat_valenciana.json`
(ticket `W2-CV-11`, huella `a11398909aeb246353c70cdaf0a5ca671fb7c94e6b0060d05fcd781ee83052fa`) se
reproduce completa y sin cambios:

```catala-metadata
declaration scope ValenciaPrimaryResidenceLeaseDeduction:
  # Art. 4.Uno.n): «El 20 %, con el límite de 800 euros»; «El 25 %, con el límite de 950 euros, si
  # el arrendatario reúne una de las siguientes condiciones, o del 30 %, con el límite de 1.100
  # euros, si reúne dos o más»: edad igual o inferior a 35 años, grado de discapacidad igual o
  # superior al 65 % (o intelectual o mental del 33 %) y condición de víctima de violencia de
  # género.
  input rent_amount content money
  input taxpayer_age content integer
  input disability_level content Fiscal_types.DisabilityLevel
  # «o un grado de discapacidad intelectual o mental reconocido de manera permanente igual o
  # superior al 33 %»: la banda `Between33And65` solo cuenta como circunstancia si este dato
  # es verdadero; con `AtLeast65` no importa (ADR 005 §20, como §19 para la letra h).
  input permanent_intellectual_or_mental_disability content boolean
  input gender_violence_victim content boolean
  # «El límite de esta deducción se prorrateará por el número de días en que permanezca vigente
  # el arrendamiento dentro del periodo impositivo y en que se cumplan las circunstancias
  # personales requeridas». Precondición: > 0.
  input lease_days_within_period content integer
  input period_days content integer
  # «Cuando dos o más contribuyentes declarantes del impuesto tengan derecho ... el límite se
  # prorrateará entre ellos por partes iguales». Precondición: >= 1.
  input taxpayers_sharing_deduction content integer
  input general_income_limit_met content boolean
  # Art. 4.Cinco sobre el art. 4.Uno.n): el coeficiente minora el LÍMITE escalonado (800,
  # 950 o 1.100 euros) antes del prorrateo por días y del reparto entre declarantes, no el
  # resultado (ADR 005 §12).
  input deduction_amount_coefficient content decimal
  # Requisito 3.º: «Que el contribuyente no tenga derecho por el mismo período impositivo a
  # ninguna deducción por inversión en vivienda habitual».
  input entitled_to_home_investment_deduction content boolean
  internal applicable_percentage content decimal
  # Límite escalonado × coeficiente × días de vigencia / días del período, en `decimal`.
  internal applicable_limit content decimal
  # Límite ya minorado y prorrateado por días, repartido «por partes iguales» entre los
  # contribuyentes con derecho; el porcentaje se aplica sobre el alquiler y el tope se pone
  # al final, con un único redondeo.
  internal sharing_share content decimal
  output primary_residence_lease_deduction content money

declaration scope ValenciaWorkRelocationLeaseDeduction:
  # Art. 4.Uno.ñ): «el 10 % de las cantidades satisfechas en el periodo impositivo, con el límite
  # de 224 euros», por el arrendamiento de una vivienda como consecuencia de la realización de una
  # actividad en municipio distinto del de residencia anterior.
  input rent_amount content money
  # Requisito 1.º: la vivienda arrendada «diste más de 50 kilómetros de aquella en la que el
  # contribuyente residía inmediatamente antes del arrendamiento».
  input distance_from_previous_residence_km content integer
  # Requisito 2.º: «Que las cantidades satisfechas en concepto de arrendamiento no sean
  # retribuidas por el empleador».
  input rent_reimbursed_by_employer content boolean
  input lease_days_within_period content integer
  input period_days content integer
  input taxpayers_sharing_deduction content integer
  input general_income_limit_met content boolean
  # Art. 4.Cinco sobre el art. 4.Uno.ñ): el coeficiente minora el límite de 224 euros antes
  # del prorrateo por días y del reparto entre declarantes, no el resultado (ADR 005 §12).
  input deduction_amount_coefficient content decimal
  # 224 × coeficiente × días de vigencia / días del período / contribuyentes con derecho, en
  # `decimal`.
  internal sharing_share content decimal
  output work_relocation_lease_deduction content money
```

## Reglas del `scope`

Las dos salidas son cuantías de la cuota íntegra autonómica y nunca son negativas. La regla general
de cada `scope` es el caso sin deducción —el perímetro de renta del párrafo primero del apartado
cuatro no cumplido en las dos, y además el derecho a deducción por inversión en vivienda habitual en
la letra n) y el alquiler retribuido por el empleador o una distancia de 50 kilómetros o menos en la
ñ)—, y el derecho es su única `exception`, con condición positiva: no hay aquí una regla que niegue a
otra ni un `Conflict` que silenciar (`AGENTS.md` §1.2).

```catala
scope ValenciaPrimaryResidenceLeaseDeduction:
  # Art. 4.Uno.n), párrafo tercero: «El 25 %, con el límite de 950 euros, si el arrendatario reúne
  # una de las siguientes condiciones, o del 30 %, con el límite de 1.100 euros, si reúne dos o más».
  # El porcentaje y el límite se mueven juntos, así que se resuelve primero el escalón contando las
  # tres circunstancias del párrafo —edad igual o inferior a 35 años, grado de discapacidad del 33 %
  # o del 65 % y condición de víctima de violencia de género— y sin ninguna de ellas queda el 20 %.
  # `<= 35` es literal del texto («igual o inferior a 35 años», ADR 003 §1.1) y la edad es la
  # cumplida a la fecha de devengo (ADR 002).
  definition applicable_percentage equals
    (if ((if taxpayer_age <= 35 then 1 else 0)
         + (if (disability_level = AtLeast65
                or (disability_level = Between33And65
                    and permanent_intellectual_or_mental_disability))
            then 1 else 0)
         + (if gender_violence_victim then 1 else 0))
        >= 2
     then 30%
     else (if ((if taxpayer_age <= 35 then 1 else 0)
               + (if (disability_level = AtLeast65
                      or (disability_level = Between33And65
                          and permanent_intellectual_or_mental_disability))
                  then 1 else 0)
               + (if gender_violence_victim then 1 else 0))
              >= 1
           then 25%
           else 20%))

  # Art. 4.Uno.n), párrafo tercero, y 4.Cinco con el ADR 005 §12: el límite del escalón es de 800,
  # 950 o 1.100 euros según el porcentaje ya resuelto —los tres van en el mismo párrafo—, el
  # coeficiente lo minora antes de prorratearlo y el prorrateo por días se aplica después, todo en
  # `decimal` (ADR 003 §3.d.1). Sin días de arrendamiento vigente no hay límite que prorratear y el
  # cociente vale cero; el divisor del período se acota a 1 para que un cero fuera de la precondición
  # no llegue al denominador (ADR 003 §4.4).
  definition applicable_limit equals
    (if lease_days_within_period <= 0 or period_days <= 0 then 0.0
     else ((if applicable_percentage = 30% then 1100.00
            else (if applicable_percentage = 25% then 950.00 else 800.00))
           * deduction_amount_coefficient
           * ((decimal of (Integer.max of (lease_days_within_period, 0)))
              / (decimal of (Integer.max of (period_days, 1))))))

  # «Cuando dos o más contribuyentes declarantes del impuesto tengan derecho a la aplicación de esta
  # deducción por una misma vivienda, el límite se prorrateará entre ellos por partes iguales»: el
  # reparto alcanza al límite y no al resultado, y el divisor se acota a 1 porque el reparto es una
  # precondición del llamador (ADR 003 §4.4).
  definition sharing_share equals
    (applicable_limit
     / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1))))

  # Art. 4.Uno.n), requisitos 3.º y 4.º: quien tiene derecho por el mismo período a una deducción por
  # inversión en vivienda habitual, o supera el perímetro de renta del párrafo primero del apartado
  # cuatro, no deduce. Es la regla general del `scope`; el derecho es la única `exception` y lleva
  # condición positiva (AGENTS.md §1.2).
  label requirements_of_article_4_uno_n_not_met
  definition primary_residence_lease_deduction equals $0

  # Art. 4.Uno.n) y ADR 003 §3.d.1: «el 20 %, el 25 % o el 30 % de las cantidades satisfechas» sobre
  # el alquiler contra el límite ya minorado por el coeficiente, prorrateado por días y repartido
  # entre declarantes; el mínimo se toma en `decimal` y la conversión a `money` es única. El suelo en
  # cero cubre un alquiler o un coeficiente negativos, fuera de dominio, y garantiza que la deducción
  # no sea negativa (ADR 003 §4.1).
  label primary_residence_lease_deduction_art_4_uno_n
  exception requirements_of_article_4_uno_n_not_met
  definition primary_residence_lease_deduction
  under condition general_income_limit_met and not (entitled_to_home_investment_deduction)
  consequence equals
    $1.00 * (Decimal.max of 0.0,
             (Decimal.min of (applicable_percentage * (decimal of rent_amount),
                              sharing_share)))
```

```catala
scope ValenciaWorkRelocationLeaseDeduction:
  # Art. 4.Uno.ñ), párrafo primero, y 4.Cinco con el ADR 005 §12: el límite de 224 euros se minora
  # por el coeficiente antes de prorratearlo, «por el número de días en que permanezca vigente el
  # arrendamiento dentro del periodo impositivo», y se reparte «por partes iguales» entre los
  # declarantes con derecho; los cuatro factores se componen en `decimal` (ADR 003 §3.d.1). Sin días
  # de arrendamiento vigente no hay límite que prorratear y los divisores se acotan a 1 antes de
  # dividir (ADR 003 §4.4).
  definition sharing_share equals
    (if lease_days_within_period <= 0 or period_days <= 0 then 0.0
     else (224.00
           * deduction_amount_coefficient
           * ((decimal of (Integer.max of (lease_days_within_period, 0)))
              / (decimal of (Integer.max of (period_days, 1))))
           / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))))

  # Art. 4.Uno.ñ), requisitos 2.º y 3.º: sin cumplir el perímetro de renta del párrafo primero del
  # apartado cuatro, o si el empleador retribuye el alquiler, no hay deducción. Es la regla general
  # del `scope`; el derecho es la única `exception` y lleva condición positiva (AGENTS.md §1.2).
  label requirements_of_article_4_uno_n_tilde_not_met
  definition work_relocation_lease_deduction equals $0

  # Art. 4.Uno.ñ) y ADR 003 §3.d.1: «el 10 % de las cantidades satisfechas en el periodo impositivo»
  # sobre el alquiler contra el límite ya minorado, prorrateado por días y repartido; el mínimo se
  # toma en `decimal` y la conversión a `money` es única. El requisito 1.º se evalúa como «diste más
  # de 50 kilómetros» (`> 50`, ADR 003 §1.1) y el suelo en cero cubre un alquiler o un coeficiente
  # negativos, fuera de dominio (ADR 003 §4.1).
  label work_relocation_lease_deduction_art_4_uno_n_tilde
  exception requirements_of_article_4_uno_n_tilde_not_met
  definition work_relocation_lease_deduction
  under condition general_income_limit_met
    and not (rent_reimbursed_by_employer)
    and distance_from_previous_residence_km > 50
  consequence equals
    $1.00 * (Decimal.max of 0.0,
             (Decimal.min of (10% * (decimal of rent_amount), sharing_share)))
```
