> Module Lgt_late_filing_surcharge

# Ley 58/2003 (LGT) — Artículo 27. Recargos por declaración extemporánea sin requerimiento previo

Recargo por la presentación de autoliquidaciones o declaraciones fuera de plazo sin requerimiento
previo de la Administración (art. 27), desde su procedencia hasta la reducción del 25 por ciento que
depende del plazo de ingreso del art. 62.2, que se transcribe por ser el que abre la reducción.

Texto literal copiado sin modificar de `sources/lgt_58_2003/2026/BOE-A-2003-23186.md`
(BOE-A-2003-23186, commit `7ad7cc62dd7292a0c49ec52c6a468db4306112ec`). Las notas de consolidación
`<small>` del artículo se copian sin el `>` inicial, que en Catala es directiva de módulo. La
modificación del art. 27.2 por la Ley 11/2021 es la redacción fijada para 2026 y la disposición
transitoria primera de esa Ley no cambia ninguna cifra ni plazo del artículo (ADR 018 §15).

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **Requerimiento previo (art. 27.1, párrafo segundo).** Es un hecho del procedimiento —cualquier
   actuación administrativa con conocimiento formal conducente al reconocimiento, regularización,
   comprobación, inspección, aseguramiento o liquidación— y entra como booleano del llamador. Si
   concurre, no hay recargo del art. 27 y la deuda sigue el régimen del interés del art. 26.2.b).
2. **«Cada mes completo de retraso» (art. 27.2, párrafo primero).** Catala 1.3.2 no resta dos fechas
   en meses: solo desplaza una fecha un plazo fijo con `Date.add_round_down`. El número de meses
   completos es, por tanto, un dato del llamador (ADR 018 §7.1). El umbral de los 12 meses, en
   cambio, sí se calcula aquí sobre las fechas.
3. **Umbral de los 12 meses (art. 27.2, párrafo tercero).** Se aplica la ventana del ADR 003 §2.1 con
   `Date.add_round_down`: la rama del 15 por ciento rige cuando `presentation_date` es **posterior**
   al día en que se cumplen los 12 meses. El mismo día del duodécimo aniversario todavía rige la
   escala (1 por ciento + 12 por ciento = 13 por ciento) y el día siguiente ya rige el 15 por ciento
   (ADR 018 §7.2). No se añade ningún tope del 13 por ciento: el texto no lo pone.
4. **Las dos ramas excluyen cosas distintas (art. 27.2, párrafos segundo y tercero).** La escala
   excluye las sanciones y los intereses devengados hasta la presentación; el 15 por ciento excluye
   solo las sanciones. Se publican por separado el porcentaje, el importe y
   `interest_excluded_by_surcharge`, que es verdadero en la rama de la escala y falso en la del
   15 por ciento, donde los intereses se exigen desde el día siguiente al término de los 12 meses
   (ADR 018 §8).
5. **Párrafo cuarto del art. 27.2.** En las liquidaciones derivadas de declaraciones extemporáneas no
   se exigen intereses entre la presentación y la finalización del plazo de pago en período
   voluntario de la liquidación. El tramo concreto es un plazo del procedimiento que calcula
   `Lgt_voluntary_period_deadlines` (W6-LGT-04), así que aquí se publica como booleano.
6. **Supresión por regularización (art. 27.2, párrafos quinto a séptimo).** Se modelan las cuatro
   circunstancias de las letras a) a d) y el plazo de seis meses, computado con
   `Date.add_round_down of administration_notice_date, 6 month` (ADR 018 §9). El presupuesto de
   hecho —que la declaración se refiera a otros períodos del mismo concepto impositivo y a hechos
   idénticos a los regularizados— no es una magnitud: es una precondición del `scope` y la aporta el
   llamador ya calificada, igual que la sanción de la letra d).
7. **Art. 27.3.** El recargo del art. 27 no impide los recargos ni los intereses del período
   ejecutivo sobre el importe de la autoliquidación cuando, al tiempo de la presentación, no se
   ingresó ni se solicitó aplazamiento, fraccionamiento o compensación. Esta última circunstancia es
   el único uso del input `paid_or_requested_deferral_at_presentation`; no se suma ningún importe del
   período ejecutivo en este módulo (ADR 018 §10).
8. **Art. 27.5.** La reducción del 25 por ciento exige el ingreso total del recargo restante en el
   plazo del art. 62.2 abierto con su notificación **y**, además, el ingreso total de la deuda de la
   autoliquidación extemporánea al presentarla o en su plazo del art. 62.2, **o** el cumplimiento de
   un aplazamiento o fraccionamiento concedido con aval o certificado de seguro de caución. Son tres
   hechos del llamador y el 25 por ciento se aplica sobre el recargo ya calculado.
9. **Art. 27.4.** La exigencia de identificar el período impositivo es un requisito formal sin
   magnitud: se transcribe y no se modela (ADR 018 §9).
10. **Redondeo (ADR 003 §3.d).** El porcentaje se compone en `decimal` —es un tipo, no un importe— y
    el recargo es un solo producto `amount_to_be_paid * surcharge_percentage`, con una única
    conversión a `money`. La reducción es un producto único sobre un importe legal y el recargo
    reducido es la resta de dos importes legales, no un segundo producto (ADR 003 §3.c.1 y §3.c.2).
    Todo importe va con suelo `$0` (ADR 003 §4.1), y los meses completos se acotan por abajo en 0
    con `Integer.max` para que un valor fuera de contrato no reste porcentaje al recargo.

```catala-metadata
declaration scope LgtLateFilingSurchargeApplicability:
  # Arts. 27.1 y 27.3: prestación accesoria por presentación fuera de plazo sin requerimiento
  # previo, y compatibilidad con los recargos del período ejecutivo.
  input prior_administrative_requirement content boolean
  input presented_after_statutory_deadline content boolean
  input paid_or_requested_deferral_at_presentation content boolean
  output late_filing_surcharge_applies content boolean
  output enforcement_period_surcharges_also_chargeable content boolean

declaration scope LgtLateFilingSurcharge:
  # Art. 27.2, párrafos primero a tercero: 1 por ciento más 1 por ciento por cada mes completo de
  # retraso y 15 por ciento una vez transcurridos 12 meses desde el término del plazo.
  input filing_deadline_date content date
  input presentation_date content date
  input complete_months_of_delay content integer
  input amount_to_be_paid content money
  internal twelve_months_elapsed content boolean
  internal monthly_surcharge_percentage content decimal
  output surcharge_percentage content decimal
  output late_filing_surcharge content money
  output interest_excluded_by_surcharge content boolean

declaration scope LgtLateFilingSurchargeInterest:
  # Art. 27.2, párrafos tercero y cuarto: desde cuándo se exigen intereses de demora en la rama del
  # 15 por ciento y qué tramo no se exige en las liquidaciones derivadas de declaraciones
  # extemporáneas.
  input filing_deadline_date content date
  input liquidation_derived_from_late_declaration content boolean
  output late_filing_interest_start_date content date
  output interest_waived_from_presentation_to_voluntary_period_end content boolean

declaration scope LgtLateFilingSurchargeWaiver:
  # Art. 27.2, párrafos quinto a séptimo: no se exige el recargo si el obligado regulariza, en otros
  # períodos del mismo concepto impositivo, hechos o circunstancias idénticos a los regularizados por
  # la Administración y concurren las cuatro circunstancias de las letras a) a d).
  input administration_notice_date content date
  input presentation_date content date
  input full_acknowledgement_and_payment content boolean
  input rectification_or_appeal_filed content boolean
  input sanction_derived_from_administration_regularisation content boolean
  internal six_month_period_elapsed content boolean
  output surcharge_waiver_applies content boolean

declaration scope LgtLateFilingSurchargeReduction:
  # Art. 27.5: reducción del 25 por ciento condicionada al ingreso en los plazos del art. 62.2 o al
  # cumplimiento del aplazamiento o fraccionamiento garantizado con aval o seguro de caución.
  input surcharge_amount content money
  input surcharge_paid_within_voluntary_period content boolean
  input tax_debt_paid_within_voluntary_period content boolean
  input instalment_granted_with_guarantee content boolean
  internal reduction_applicable content boolean
  output surcharge_reduction_amount content money
  output reduced_surcharge_amount content money
  output reduction_requirements_met content boolean
```

## Artículo 27. Recargos por declaración extemporánea sin requerimiento previo.

1\. Los recargos por declaración extemporánea son prestaciones accesorias que deben satisfacer los obligados tributarios como consecuencia de la presentación de autoliquidaciones o declaraciones fuera de plazo sin requerimiento previo de la Administración tributaria.

A los efectos de este artículo, se considera requerimiento previo cualquier actuación administrativa realizada con conocimiento formal del obligado tributario conducente al reconocimiento, regularización, comprobación, inspección, aseguramiento o liquidación de la deuda tributaria.

```catala
scope LgtLateFilingSurchargeApplicability:
  # Contrato de entradas:
  #   -- prior_administrative_requirement: true si hay cualquier actuación administrativa con
  #      conocimiento formal del obligado conducente al reconocimiento, regularización,
  #      comprobación, inspección, aseguramiento o liquidación de la deuda (art. 27.1, párrafo
  #      segundo).
  #   -- presented_after_statutory_deadline: true si la autoliquidación o declaración se presentó
  #      después del término del plazo de presentación e ingreso (art. 27.1, párrafo primero).
  #   -- paid_or_requested_deferral_at_presentation: true si al tiempo de la presentación de la
  #      autoliquidación extemporánea se efectuó el ingreso o se presentó solicitud de aplazamiento,
  #      fraccionamiento o compensación (art. 27.3).
  #
  # Art. 27.1: prestación accesoria por presentar fuera de plazo sin requerimiento previo. Con
  # requerimiento previo no hay recargo del art. 27: la deuda se rige por el art. 26.2.b).
  label late_filing_without_prior_requirement_art_27_1
  definition late_filing_surcharge_applies equals
    presented_after_statutory_deadline
    and not (prior_administrative_requirement)

  # Art. 27.3: si no hubo ingreso ni solicitud de aplazamiento, fraccionamiento o compensación al
  # tiempo de la presentación, la liquidación por recargos e intereses de la presentación
  # extemporánea no impide los recargos e intereses del período ejecutivo sobre el importe de la
  # autoliquidación.
  definition enforcement_period_surcharges_also_chargeable equals
    late_filing_surcharge_applies
    and not (paid_or_requested_deferral_at_presentation)
```

## Artículo 27.2, párrafos primero a tercero. Escala del 1 por ciento mensual y 15 por ciento pasados 12 meses.

2\. El recargo será un porcentaje igual al 1 por ciento más otro 1 por ciento adicional por cada mes completo de retraso con que se presente la autoliquidación o declaración respecto al término del plazo establecido para la presentación e ingreso.

Dicho recargo se calculará sobre el importe a ingresar resultante de las autoliquidaciones o sobre el importe de la liquidación derivado de las declaraciones extemporáneas y excluirá las sanciones que hubieran podido exigirse y los intereses de demora devengados hasta la presentación de la autoliquidación o declaración.

Si la presentación de la autoliquidación o declaración se efectúa una vez transcurridos 12 meses desde el término del plazo establecido para la presentación, el recargo será del 15 por ciento y excluirá las sanciones que hubieran podido exigirse. En estos casos, se exigirán los intereses de demora por el período transcurrido desde el día siguiente al término de los 12 meses posteriores a la finalización del plazo establecido para la presentación hasta el momento en que la autoliquidación o declaración se haya presentado.

```catala
scope LgtLateFilingSurcharge:
  # Contrato de entradas:
  #   -- filing_deadline_date: término del plazo de presentación e ingreso, que fija la normativa
  #      de cada tributo y no esta Ley (art. 27.2, párrafo primero, y art. 62.1; ADR 018 §3).
  #   -- presentation_date: fecha en que se presentó la autoliquidación o declaración (art. 27.2,
  #      párrafos primero y tercero).
  #   -- complete_months_of_delay: meses completos de retraso contados de fecha a fecha desde el
  #      término del plazo (art. 27.2, párrafo primero; ADR 018 §7.1). Precondición: entero ≥ 0.
  #   -- amount_to_be_paid: importe a ingresar resultante de la autoliquidación, o importe de la
  #      liquidación derivado de la declaración extemporánea (art. 27.2, párrafo segundo).

  # Art. 27.2, párrafo tercero: «una vez transcurridos 12 meses desde el término del plazo». La
  # ventana se calcula sobre las fechas con Date.add_round_down (ADR 003 §2.1): el mismo día del
  # duodécimo aniversario todavía rige la escala (ADR 018 §7.2).
  definition twelve_months_elapsed equals
    presentation_date > (Date.add_round_down of filing_deadline_date, 12 month)

  # Art. 27.2, párrafo primero: 1 por ciento más otro 1 por ciento por cada mes completo. Es un
  # tipo y se arrastra en `decimal` hasta el único producto final (ADR 003 §3.d).
  definition monthly_surcharge_percentage equals
    1% + (1% * (decimal of (Integer.max of (complete_months_of_delay, 0))))

  label scale_art_27_2_first_paragraph
  definition surcharge_percentage equals monthly_surcharge_percentage

  label fifteen_percent_art_27_2_third_paragraph
  exception scale_art_27_2_first_paragraph
  definition surcharge_percentage
  under condition twelve_months_elapsed
  consequence equals 15%

  # Art. 27.2, párrafo segundo: el recargo se calcula sobre el importe a ingresar. Un solo producto
  # y una sola conversión a `money` (ADR 003 §3.d), con suelo en $0 (ADR 003 §4.1).
  definition late_filing_surcharge equals
    Money.max of $0, (amount_to_be_paid * surcharge_percentage)

  # Art. 27.2, párrafos segundo y tercero: la escala excluye las sanciones y los intereses
  # devengados hasta la presentación; la rama del 15 por ciento excluye solo las sanciones, y sus
  # intereses se exigen desde el día siguiente al término de los 12 meses.
  definition interest_excluded_by_surcharge equals
    not (twelve_months_elapsed)
```

## Artículo 27.2, párrafo cuarto. Intereses de demora de las liquidaciones extemporáneas.

En las liquidaciones derivadas de declaraciones presentadas fuera de plazo sin requerimiento previo no se exigirán intereses de demora por el tiempo transcurrido desde la presentación de la declaración hasta la finalización del plazo de pago en período voluntario correspondiente a la liquidación que se practique, sin perjuicio de los recargos e intereses que corresponda exigir por la presentación extemporánea.

```catala
scope LgtLateFilingSurchargeInterest:
  # Contrato de entradas:
  #   -- filing_deadline_date: término del plazo de presentación e ingreso de la declaración
  #      extemporánea (art. 27.2, párrafo tercero; art. 62.1).
  #   -- liquidation_derived_from_late_declaration: true si la liquidación se practica como
  #      consecuencia de una declaración presentada fuera de plazo sin requerimiento previo
  #      (art. 27.2, párrafo cuarto).

  # Art. 27.2, párrafo tercero: los intereses de la rama del 15 por ciento empiezan «el día siguiente
  # al término de los 12 meses posteriores a la finalización del plazo».
  definition late_filing_interest_start_date equals
    (Date.add_round_down of filing_deadline_date, 12 month) + 1 day

  # Art. 27.2, párrafo cuarto: el tramo que no se exige (de la presentación al fin del plazo de pago
  # en período voluntario) solo existe en las liquidaciones derivadas de declaraciones
  # extemporáneas. El plazo en sí lo calcula `Lgt_voluntary_period_deadlines` (W6-LGT-04).
  definition interest_waived_from_presentation_to_voluntary_period_end equals
    liquidation_derived_from_late_declaration
```

## Artículo 27.2, párrafos quinto a séptimo. Supresión del recargo por regularización.

No obstante lo anterior, no se exigirán los recargos de este apartado si el obligado tributario regulariza, mediante la presentación de una declaración o autoliquidación correspondiente a otros períodos del mismo concepto impositivo, unos hechos o circunstancias idénticos a los regularizados por la Administración, y concurren las siguientes circunstancias:

a) Que la declaración o autoliquidación se presente en el plazo de seis meses a contar desde el día siguiente a aquél en que la liquidación se notifique o se entienda notificada.

b) Que se produzca el completo reconocimiento y pago de las cantidades resultantes de la declaración o autoliquidación en los términos previstos en el apartado 5 de este artículo.

c) Que no se presente solicitud de rectificación de la declaración o autoliquidación, ni se interponga recurso o reclamación contra la liquidación dictada por la Administración.

d) Que de la regularización efectuada por la Administración no derive la imposición de una sanción.

El incumplimiento de cualquiera de estas circunstancias determinará la exigencia del recargo correspondiente sin más requisito que la notificación al interesado.

```catala
scope LgtLateFilingSurchargeWaiver:
  # Contrato de entradas. Precondición del scope: la declaración o autoliquidación se refiere a
  # otros períodos del mismo concepto impositivo y a hechos o circunstancias idénticos a los
  # regularizados por la Administración; es un presupuesto de hecho que el llamador aporta ya
  # calificado y que el texto no convierte en magnitud.
  #   -- administration_notice_date: fecha en que se notifica o se entiende notificada la
  #      liquidación de la Administración (art. 27.2.a); punto de partida del plazo de seis meses.
  #   -- presentation_date: fecha de presentación de la declaración o autoliquidación de los otros
  #      períodos (art. 27.2.a).
  #   -- full_acknowledgement_and_payment: completo reconocimiento y pago de las cantidades
  #      resultantes, en los términos del art. 27.5 (art. 27.2.b).
  #   -- rectification_or_appeal_filed: true si se presentó solicitud de rectificación o se
  #      interpuso recurso o reclamación contra la liquidación (art. 27.2.c).
  #   -- sanction_derived_from_administration_regularisation: true si de la regularización de la
  #      Administración deriva la imposición de una sanción (art. 27.2.d).

  # Art. 27.2.a): el plazo es de seis meses «a contar desde el día siguiente» a la notificación y la
  # circunstancia concurre si todavía no ha vencido, así que se incumple cuando la presentación es
  # posterior al día de vencimiento (ADR 003 §2.2, criterio del ADR 011 §11).
  definition six_month_period_elapsed equals
    presentation_date > (Date.add_round_down of administration_notice_date, 6 month)

  # Art. 27.2, párrafo quinto: el recargo no se exige solo si concurren las cuatro circunstancias.
  # «No obstante lo anterior» no es una excepción de otra definición de este scope: es la regla
  # completa, con las cuatro letras en conjunción.
  definition surcharge_waiver_applies equals
    not (six_month_period_elapsed)
    and full_acknowledgement_and_payment
    and not (rectification_or_appeal_filed)
    and not (sanction_derived_from_administration_regularisation)
```

## Artículo 27.3. Compatibilidad con los recargos del período ejecutivo.

3\. Cuando los obligados tributarios no efectúen el ingreso ni presenten solicitud de aplazamiento, fraccionamiento o compensación al tiempo de la presentación de la autoliquidación extemporánea, la liquidación administrativa que proceda por recargos e intereses de demora derivada de la presentación extemporánea según lo dispuesto en el apartado anterior no impedirá la exigencia de los recargos e intereses del período ejecutivo que correspondan sobre el importe de la autoliquidación.

Se modela en `LgtLateFilingSurchargeApplicability` (nota 7): la ausencia de ingreso o de solicitud de aplazamiento al tiempo de la presentación es el input `paid_or_requested_deferral_at_presentation`, y los recargos del período ejecutivo son del módulo `Lgt_enforcement_surcharges` (W6-LGT-03).

## Artículo 27.4. Identificación del período impositivo.

4\. Para que pueda ser aplicable lo dispuesto en este artículo, las autoliquidaciones extemporáneas deberán identificar expresamente el período impositivo de liquidación al que se refieren y deberán contener únicamente los datos relativos a dicho período.

Requisito formal sin magnitud: se transcribe y no se modela (nota 9).

## Artículo 27.5. Reducción del 25 por ciento.

5\. El importe de los recargos a que se refiere el apartado 2 anterior se reducirá en el 25 por ciento siempre que se realice el ingreso total del importe restante del recargo en el plazo del apartado 2 del artículo 62 de esta Ley abierto con la notificación de la liquidación de dicho recargo y siempre que se realice el ingreso total del importe de la deuda resultante de la autoliquidación extemporánea o de la liquidación practicada por la Administración derivada de la declaración extemporánea, al tiempo de su presentación o en el plazo del apartado 2 del artículo 62 de esta Ley, respectivamente, o siempre que se realice el ingreso en el plazo o plazos fijados en el acuerdo de aplazamiento o fraccionamiento de dicha deuda que la Administración tributaria hubiera concedido con garantía de aval o certificado de seguro de caución y que el obligado al pago hubiera solicitado al tiempo de presentar la autoliquidación extemporánea o con anterioridad a la finalización del plazo del apartado 2 del artículo 62 de esta Ley abierto con la notificación de la liquidación resultante de la declaración extemporánea.

El importe de la reducción practicada de acuerdo con lo dispuesto en este apartado se exigirá sin más requisito que la notificación al interesado, cuando no se hayan realizado los ingresos a que se refiere el párrafo anterior en los plazos previstos incluidos los correspondientes al acuerdo de aplazamiento o fraccionamiento.

```catala
scope LgtLateFilingSurchargeReduction:
  # Contrato de entradas:
  #   -- surcharge_amount: importe del recargo del art. 27.2 sobre el que se aplica la reducción
  #      (art. 27.5, párrafo primero).
  #   -- surcharge_paid_within_voluntary_period: ingreso total del importe restante del recargo en
  #      el plazo del art. 62.2 abierto con la notificación de su liquidación (art. 27.5).
  #   -- tax_debt_paid_within_voluntary_period: ingreso total de la deuda de la autoliquidación
  #      extemporánea, al tiempo de su presentación o en el plazo del art. 62.2 de la liquidación
  #      derivada (art. 27.5).
  #   -- instalment_granted_with_guarantee: aplazamiento o fraccionamiento concedido con garantía de
  #      aval o certificado de seguro de caución, solicitado al presentar o antes de la finalización
  #      del plazo del art. 62.2, e ingresos cumplidos en sus plazos (art. 27.5, vía alternativa).

  # Art. 27.5: la reducción exige el ingreso del recargo restante en su plazo del art. 62.2 y, además,
  # el ingreso de la deuda principal en el suyo o el cumplimiento del aplazamiento garantizado.
  definition reduction_applicable equals
    surcharge_paid_within_voluntary_period
    and (tax_debt_paid_within_voluntary_period or instalment_granted_with_guarantee)

  # Art. 27.5, párrafo segundo: el incumplimiento hace exigible la reducción practicada sin más
  # requisito que la notificación; el booleano publica si los requisitos se cumplieron.
  definition reduction_requirements_met equals reduction_applicable

  label no_reduction_of_the_surcharge_art_27_5
  definition surcharge_reduction_amount equals $0

  label reduction_of_25_percent_art_27_5
  exception no_reduction_of_the_surcharge_art_27_5
  definition surcharge_reduction_amount
  under condition reduction_applicable
  consequence equals Money.max of $0, (surcharge_amount * 25%)

  # Art. 27.5: el recargo reducido es la resta de dos importes legales, no un segundo producto
  # (ADR 003 §3.c.2), con suelo en $0 (ADR 003 §4.1).
  definition reduced_surcharge_amount equals
    Money.max of $0, (surcharge_amount - surcharge_reduction_amount)
```

## Plazo de ingreso en período voluntario al que remite el art. 27.5 (art. 62.2).

2\. En el caso de deudas tributarias resultantes de liquidaciones practicadas por la Administración, el pago en período voluntario deberá hacerse en los siguientes plazos:

a) Si la notificación de la liquidación se realiza entre los días uno y 15 de cada mes, desde la fecha de recepción de la notificación hasta el día 20 del mes posterior o, si éste no fuera hábil, hasta el inmediato hábil siguiente.

b) Si la notificación de la liquidación se realiza entre los días 16 y último de cada mes, desde la fecha de recepción de la notificación hasta el día cinco del segundo mes posterior o, si éste no fuera hábil, hasta el inmediato hábil siguiente.

Los dos tramos se calculan en `src/lgt/2026/lgt_voluntary_period_deadlines.catala_en.md` (`LgtAssessmentLiquidationDeadline`, W6-LGT-04); aquí solo se transcriben porque el art. 27.5 remite a su plazo y porque el cumplimiento del ingreso es un hecho que el llamador califica con ese cálculo.

## Notas de consolidación del artículo 27.

Se modifican los apartados 2 y 5 del artículo; ninguna de las dos notas añade una cifra o un plazo a la redacción fijada, así que no se modelan (ADR 018 §15). Se copian sin el `>` inicial de la consolidación, que en Catala es una directiva de módulo.

<small>Se modifica el apartado 2 por el art. 13.3 de la Ley 11/2021, de 9 de julio. [Ref. BOE-A-2021-11473#ad-3](https://www.boe.es/buscar/doc.php?id=BOE-A-2021-11473)</small>

<small>Téngase en cuenta, para su aplicación, la disposición transitoria primera.1 de la citada Ley.</small>
