> Module Ss_general_regime_contribution_base

# W4-SS-01 — Base de cotización del Régimen General: remuneraciones computables, exclusiones y topes

Base de cotización del Régimen General completa: la remuneración computable del art. 147 LGSS (147.1 con
el prorrateo a doce meses y la comparación con lo efectivamente percibido, y 147.2 con las cinco letras
de conceptos excluidos), el tope mínimo del art. 148.3 con la fórmula del art. 19.2, los topes máximo y
mínimo del art. 148.1 a 148.3 y la liquidación complementaria de vacaciones devengadas y no disfrutadas
del art. 147.1, párrafos tercero y cuarto.

Texto literal copiado sin modificar de `sources/lgss_8_2015/2026/BOE-A-2015-11724.md` (BOE-A-2015-11724,
commit `0ad8e3af910bb20bcf78c74380661288b1ebd12b`, norma fijada `LGSS_8_2015`). El art. 19.2 y el art. 19.4,
que el art. 148.3 incorpora por remisión, se copian de la misma norma. Se omiten las notas `<small>` de
consolidación (historial de reformas), que no forman parte del texto articulado, y ninguna línea del fichero
empieza por `>` fuera de las directivas Catala.

## Decisiones de modelado que la letra de la ley no cierra

1. **Art. 147.1, primera magnitud.** La base es la remuneración mensual «que con carácter mensual tenga
   derecho a percibir el trabajador o asimilado, o la que efectivamente perciba de ser esta superior». Se
   modela con `Money.max` de las dos magnitudes y no con una alternativa condicional, para no dejar un
   tercer supuesto sin regular cuando ambas coinciden. La ley no reparte la remuneración entre conceptos
   retributivos: el reparto es del llamador.
2. **Art. 147.1, párrafo segundo.** El prorrateo a doce meses alcanza a las percepciones de vencimiento
   superior al mensual, no a las mensuales. Por eso `non_monthly_remunerations` es una lista y su prorrateo
   se publica como `internal` porque es una magnitud intermedia del precepto y no una entrada del
   llamador: Catala no permite fijar un `internal` desde un test, así que los casos de frontera fijan
   la salida `monthly_computable_remuneration`, que es la que arrastra el prorrateo.
3. **Art. 147.1, párrafos tercero y cuarto.** Las vacaciones devengadas y no disfrutadas retribuidas a la
   finalización de la relación laboral se liquidan «sin prorrateo alguno» y con el tope máximo
   «correspondiente al mes o meses que resulten afectados». El párrafo cuarto (normas generales de cotización
   cuando la remuneración deba incluir conjuntamente la parte proporcional de las vacaciones) es un hecho
   del llamador: quien invoca ese supuesto no usa este `scope`. Esto no deja ningún `Conflict`, porque no
   hay dos definiciones del mismo campo.
4. **Art. 147.2.** Las cinco letras se modelan como la enumeración `SsContributionBaseExclusion`, una por
   letra, y el `scope` resta los importes que aporta el llamador. No se calculan las cuantías exentas de las
   letras a) a c): el art. 147.2 remite a la norma sectorial, al convenio colectivo y al Estatuto de los
   Trabajadores, que no están en `sources/`.
5. **Art. 147.2.e) y art. 19.4.** «Las horas extraordinarias, salvo para la cotización por accidentes de
   trabajo y enfermedades profesionales» describe dos bases legales, no una base con una excepción: el
   `scope` publica `monthly_computable_remuneration` (sin horas extraordinarias) y `overtime_remuneration`
   por separado, y `W4-SS-02` decide por contingencia (ADR 016 §5). Modelarlo como una base única con una
   condición negativa sería el atajo que `AGENTS.md` §1.2 prohíbe.
6. **Art. 148.1 y 148.2.** El tope máximo lo fija cada año la Ley de Presupuestos Generales del Estado, es
   único para todas las actividades, categorías profesionales y contingencias y se aplica igualmente en
   pluriempleo. La LPGE no está en `sources/`: entra como parámetro del llamador.
7. **Art. 148.3 con el art. 19.2.** El tope mínimo es «la cuantía establecida en el artículo 19.2», que
   remite a las cuantías del salario mínimo interprofesional vigente en cada momento,
   «incrementadas en un sexto, salvo disposición expresa en contrario». Las dos ramas se modelan con
   `label` y `exception` encadenados: la regla general es la fórmula del art. 19.2 y la excepción es la
   cuantía que fija la LPGE, que llega como `optional`. La cuantía de la LPGE sustituye a la fórmula, no
   se toma el máximo de las dos.
8. **Redondeo único (ADR 003 §3.c y §3.d).** El prorrateo a doce meses se compone en `decimal` y se
   convierte a `money` una sola vez; el incremento de un sexto se aplica como factor `7/6` en `decimal`
   sobre un único producto; el tope máximo de la liquidación de vacaciones se compara después, ya en
   `money`. Prohibido dividir `money` entre doce (ADR 003 §3.c.3).
9. **Suelo en `$0` y precondiciones (ADR 003 §4.1 y §4.4).** Los importes que la ley trata como minoración
   o como base no negativa se acotan en `$0` suma a suma y resultado a resultado: un importe negativo es un
   dato fuera de dominio del llamador, no un supuesto regulado. Un número de meses o de días negativo se
   trata igual, y ninguna operación divide por un valor que pueda ser cero.
10. **Fuera de alcance, con motivo.** Art. 147.3 (comunicación de todos los conceptos retributivos a la
    Tesorería General) y art. 147.4 y 148.4 (facultades del Ministerio sobre el cómputo de las horas
    extraordinarias y sobre la adecuación de topes por días u horas) no cuantifican la base: no se modelan.
    Tampoco los arts. 149, 151, 152 y 153, que son cotización adicional o de supuestos especiales.

## Contrato del llamador

Lo que entrega el llamador en cada `scope`, con su cita. Todo importe es `money` en euros con dos decimales
como mucho; el módulo no recibe texto libre ni porcentajes en escala 0–100.

`SsGeneralRegimeComputableRemuneration` (art. 147.1 y 147.2):

-- `entitled_monthly_remuneration`: remuneración total mensual a la que el trabajador tiene derecho,
   «cualquiera que sea su forma o denominación, tanto en metálico como en especie» (art. 147.1, `:2533`).
-- `actually_received_monthly_remuneration`: remuneración mensual que efectivamente percibe, para la
   comparación «o la que efectivamente perciba de ser esta superior» (art. 147.1, `:2533`).
-- `non_monthly_remunerations`: percepciones de vencimiento superior al mensual, sin prorratear, que la base
   reparte «a lo largo de los doce meses del año» (art. 147.1, párrafo segundo, `:2535`).
-- `excluded_remunerations`: importe y letra de cada concepto que no se computa, uno por concepto y con la
   letra que lo excluye (art. 147.2, `:2541`). Las cuantías exentas de las letras a) a c) las resuelve el
   llamador con la norma sectorial, el convenio o el Estatuto de los Trabajadores.

`SsGeneralRegimeMinimumContributionBase` (art. 148.3 con el art. 19.2):

-- `minimum_interprofessional_wage`: salario mínimo interprofesional vigente, en cómputo mensual (art. 19.2,
   `:375`).
-- `minimum_base_fixed_by_the_budget_law`: cuantía del tope mínimo fijada por la Ley de Presupuestos
   Generales del Estado del ejercicio, cuando exista «disposición expresa en contrario» (art. 19.2, `:375`);
   `Absent` cuando la LPGE no la fija y rige la fórmula del sexto.

`SsGeneralRegimeContributionBase` (art. 148.1 a 148.3):

-- `monthly_computable_remuneration`: salida del `scope` anterior (art. 147.1 y 147.2).
-- `minimum_contribution_base`: salida del `scope` anterior (art. 148.3 con el art. 19.2).
-- `maximum_contribution_base`: tope máximo «establecido, para cada año, en la correspondiente Ley de
   Presupuestos Generales del Estado», único para todas las actividades y aplicable también en pluriempleo
   (art. 148.1 y 148.2, `:2571` y `:2573`).

`SsGeneralRegimeVacationSettlement` (art. 147.1, párrafos tercero y cuarto):

-- `vacation_days`: días de vacaciones devengadas y no disfrutadas retribuidas a la finalización de la
   relación laboral, que la liquidación comprende «sin prorrateo alguno» (art. 147.1, párrafo tercero,
   `:2537`).
-- `daily_vacation_remuneration`: retribución diaria de esas vacaciones, tal como la resuelve el llamador.
-- `affected_months`: número de meses naturales que alcanza la liquidación, incluso el siguiente al de la
   extinción (art. 147.1, párrafo tercero, `:2537`); entero ≥ 1.
-- `maximum_contribution_base`: tope máximo del mes afectado (art. 148.1), que el precepto manda aplicar
   «en su caso».

```catala-metadata
declaration enumeration SsContributionBaseExclusion:
  # Art. 147.2: conceptos que no se computan en la base de cotización del Régimen General.
  -- TravelExpensesWithPublicTransport
  -- TravelAndSubsistenceAllowances
  -- DeathTransferSuspensionAndDismissalCompensations
  -- SocialSecurityBenefitsAndTrainingAllowances
  -- Overtime

declaration structure SsExcludedRemuneration:
  # Art. 147.2: importe del concepto excluido y letra que lo excluye.
  data amount content money
  data exclusion_reason content SsContributionBaseExclusion

declaration scope SsGeneralRegimeComputableRemuneration:
  # Art. 147.1: remuneración total, cualquiera que sea su forma o denominación, tanto en metálico
  # como en especie, que con carácter mensual tenga derecho a percibir el trabajador «o la que
  # efectivamente perciba de ser esta superior», con el prorrateo a doce meses de las percepciones
  # de vencimiento superior al mensual; art. 147.2: minoración de los conceptos excluidos, con las
  # horas extraordinarias separadas para la cotización del art. 147.2.e) in fine.
  input entitled_monthly_remuneration content money
  input actually_received_monthly_remuneration content money
  input non_monthly_remunerations content list of money
  input excluded_remunerations content list of SsExcludedRemuneration
  internal monthly_remuneration content money
  internal prorated_non_monthly_remunerations content money
  internal exclusions_applied content money
  output monthly_computable_remuneration content money
  output overtime_remuneration content money

declaration scope SsGeneralRegimeMinimumContributionBase:
  # Art. 148.3 con art. 19.2: el tope mínimo de la base de cotización es la cuantía que fija la Ley
  # de Presupuestos Generales del Estado y, «salvo disposición expresa en contrario», el salario
  # mínimo interprofesional vigente incrementado en un sexto.
  input minimum_interprofessional_wage content money
  input minimum_base_fixed_by_the_budget_law content optional of money
  internal one_sixth_increase_factor content decimal
  internal wage_increased_by_one_sixth content money
  output minimum_contribution_base content money
  output budget_law_minimum_base_applies content boolean

declaration scope SsGeneralRegimeContributionBase:
  # Art. 148.1, 148.2 y 148.3: la base de cotización tiene como tope máximo el que fija la Ley de
  # Presupuestos Generales del Estado, único para todas las actividades y categorías profesionales
  # y aplicable también en pluriempleo, y como tope mínimo la cuantía del art. 19.2.
  input monthly_computable_remuneration content money
  input minimum_contribution_base content money
  input maximum_contribution_base content money
  internal base_after_minimum_cap content money
  output contribution_base content money
  output minimum_cap_applied content boolean
  output maximum_cap_applied content boolean

declaration scope SsGeneralRegimeVacationSettlement:
  # Art. 147.1, párrafos tercero y cuarto: vacaciones devengadas y no disfrutadas retribuidas a la
  # finalización de la relación laboral, liquidadas sin prorrateo alguno y con el tope máximo del
  # mes o meses afectados.
  input vacation_days content integer
  input daily_vacation_remuneration content money
  input affected_months content integer
  input maximum_contribution_base content money
  internal settlement_remuneration content money
  internal maximum_base_for_affected_months content money
  output complementary_settlement_base content money
```

## Artículo 147. Base de cotización.

1\. La base de cotización para todas las contingencias y situaciones amparadas por la acción protectora del Régimen General, incluidas las de accidente de trabajo y enfermedad profesional, estará constituida por la remuneración total, cualquiera que sea su forma o denominación, tanto en metálico como en especie, que con carácter mensual tenga derecho a percibir el trabajador o asimilado, o la que efectivamente perciba de ser esta superior, por razón del trabajo que realice por cuenta ajena.

Las percepciones de vencimiento superior al mensual se prorratearán a lo largo de los doce meses del año.

Las percepciones correspondientes a vacaciones anuales devengadas y no disfrutadas y que sean retribuidas a la finalización de la relación laboral serán objeto de liquidación y cotización complementaria a la del mes de la extinción del contrato. La liquidación y cotización complementaria comprenderán los días de duración de las vacaciones, aun cuando alcancen también el siguiente mes natural o se inicie una nueva relación laboral durante los mismos, sin prorrateo alguno y con aplicación, en su caso, del tope máximo de cotización correspondiente al mes o meses que resulten afectados.

No obstante lo establecido en el párrafo anterior, serán aplicables las normas generales de cotización en los términos que reglamentariamente se determinen cuando, mediante ley o en ejecución de la misma, se establezca que la remuneración del trabajador debe incluir, conjuntamente con el salario, la parte proporcional correspondiente a las vacaciones devengadas.

2\. Únicamente no se computarán en la base de cotización los siguientes conceptos:

a) Las asignaciones para gastos de locomoción del trabajador que se desplace fuera de su centro habitual de trabajo para realizar el mismo en lugar distinto, cuando utilice medios de transporte público, siempre que el importe de dichos gastos se justifique mediante factura o documento equivalente.

b) Las asignaciones para gastos de locomoción del trabajador que se desplace fuera de su centro habitual de trabajo para realizar el mismo en lugar distinto, no comprendidos en el apartado anterior, así como para gastos normales de manutención y estancia generados en municipio distinto del lugar del trabajo habitual del perceptor y del que constituya su residencia, en la cuantía y con el alcance previstos en la normativa estatal reguladora del Impuesto sobre la Renta de la Personas Físicas.

c) Las indemnizaciones por fallecimiento y las correspondientes a traslados, suspensiones y despidos.

Las indemnizaciones por fallecimiento y las correspondientes a traslados y suspensiones estarán exentas de cotización hasta la cuantía máxima prevista en norma sectorial o convenio colectivo aplicable.

Las indemnizaciones por despido o cese del trabajador estarán exentas en la cuantía establecida con carácter obligatorio en el texto refundido de la Ley del Estatuto de los Trabajadores, en su normativa de desarrollo o, en su caso, en la normativa reguladora de la ejecución de sentencias, sin que pueda considerarse como tal la establecida en virtud de convenio, pacto o contrato.

Cuando se extinga el contrato de trabajo con anterioridad al acto de conciliación, estarán exentas las indemnizaciones por despido que no excedan de la que hubiera correspondido en el caso de que este hubiera sido declarado improcedente, y no se trate de extinciones de mutuo acuerdo en el marco de planes o sistemas colectivos de bajas incentivadas.

Sin perjuicio de lo dispuesto en los párrafos anteriores, en los supuestos de despido o cese como consecuencia de despidos colectivos, tramitados de conformidad con lo dispuesto en el artículo 51 del texto refundido de la Ley del Estatuto de los Trabajadores, o producidos por las causas previstas en el artículo 52.c) del citado texto refundido, siempre que en ambos casos se deban a causas económicas, técnicas, organizativas, de producción o por fuerza mayor, quedará exenta la parte de indemnización percibida que no supere los límites establecidos con carácter obligatorio en el mencionado Estatuto para el despido improcedente.

d) Las prestaciones de la Seguridad Social, las mejoras de las prestaciones por incapacidad temporal concedidas por las empresas y las asignaciones destinadas por estas para satisfacer gastos de estudios dirigidos a la actualización, capacitación o reciclaje del personal a su servicio, cuando tales estudios vengan exigidos por el desarrollo de sus actividades o las características de los puestos de trabajo.

e) Las horas extraordinarias, salvo para la cotización por accidentes de trabajo y enfermedades profesionales de la Seguridad Social.

3\. Los empresarios deberán comunicar a la Tesorería General de la Seguridad Social en cada período de liquidación el importe de todos los conceptos retributivos abonados a sus trabajadores, con independencia de su inclusión o no en la base de cotización a la Seguridad Social y aunque resulten de aplicación bases únicas.

Las contribuciones empresariales satisfechas a los planes de pensiones, en su modalidad de sistema de empleo, en el marco del texto refundido de la Ley de Regulación de Planes y Fondos de Pensiones, aprobada por el Real Decreto Legislativo 1/2002, de 29 de noviembre, y a instrumentos de modalidad de empleo propios establecidos por la legislación de las Comunidades Autónomas con competencia exclusiva en materia de mutualidades no integradas en la Seguridad Social se deberán comunicar, respecto de cada trabajador, código de cuenta de cotización y período de liquidación a la Tesorería General de la Seguridad Social antes de solicitarse el cálculo de la liquidación de cuotas correspondiente.

4\. No obstante lo dispuesto en el apartado 2.e), el Ministerio de Empleo y Seguridad Social podrá establecer el cómputo de las horas extraordinarias, ya sea con carácter general, ya sea por sectores laborales en los que la prolongación de la jornada sea característica de su actividad.

```catala
scope SsGeneralRegimeComputableRemuneration:
  # Contrato del llamador: las dos remuneraciones mensuales son importes en `money`
  # (art. 147.1); las percepciones de vencimiento superior al mensual llegan sin
  # prorratear (art. 147.1, párrafo segundo) y cada exclusión llega con su letra
  # (art. 147.2). Un importe negativo es un dato fuera de dominio: no se propaga y
  # se acota en `$0` (ADR 003 §4.1 y §4.4).

  # Art. 147.1: «la remuneración total … que con carácter mensual tenga derecho a
  # percibir el trabajador o asimilado, o la que efectivamente perciba de ser esta
  # superior». La mayor de las dos magnitudes, sin alternativa condicional que deje
  # un tercer supuesto sin regular cuando ambas coinciden.
  label monthly_remuneration_art_147_1
  definition monthly_remuneration equals
    Money.max of $0, (Money.max of entitled_monthly_remuneration, actually_received_monthly_remuneration)

  # Art. 147.1, párrafo segundo: «Las percepciones de vencimiento superior al
  # mensual se prorratearán a lo largo de los doce meses del año». La suma y la
  # división se hacen en `decimal` y la conversión a `money` es única, para no
  # redondear dos veces (ADR 003 §3.c.1 y §3.c.3).
  definition prorated_non_monthly_remunerations equals
    $1.00 * ((Decimal.sum of
      (map each amount among non_monthly_remunerations to
        Decimal.max of 0.0, (decimal of amount))) / 12.0)

  # Art. 147.2: «Únicamente no se computarán en la base de cotización los
  # siguientes conceptos». Cada importe excluido es una minoración y se acota en
  # `$0` por separado antes de sumar (ADR 003 §4.1).
  definition exclusions_applied equals
    Money.sum of (map each excluded among excluded_remunerations to
      Money.max of $0, (excluded.amount))

  # Art. 147.2.e): las horas extraordinarias quedan fuera de la base general pero
  # no se pierden: se publican aparte para la cotización por accidentes de trabajo
  # y enfermedades profesionales (art. 19.4 y ADR 016 §5), que consume `W4-SS-02`.
  definition overtime_remuneration equals
    Money.sum of (map each excluded among
      (list of overtime_excluded among excluded_remunerations such that
        overtime_excluded.exclusion_reason = Overtime) to
      Money.max of $0, (excluded.amount))

  # Art. 147.1 y 147.2: remuneración mensual más el prorrateo de las percepciones
  # de vencimiento superior al mensual, minorada por todos los conceptos excluidos
  # —horas extraordinarias incluidas, que ya se publican en `overtime_remuneration`—.
  label monthly_computable_remuneration_art_147_1_and_147_2
  definition monthly_computable_remuneration equals
    Money.max of $0, (monthly_remuneration + prorated_non_monthly_remunerations - exclusions_applied)
```

## Artículo 148. Topes máximo y mínimo de la base de cotización.

1\. El tope máximo de la base de cotización, único para todas las actividades, categorías profesionales y contingencias incluidas en este Régimen, será el establecido, para cada año, en la correspondiente Ley de Presupuestos Generales del Estado.

2\. El tope máximo de la base de cotización así establecido será aplicable igualmente en los casos de pluriempleo. A los efectos de esta ley se entenderá por pluriempleo la situación de quien trabaje en dos o más empresas distintas, en actividades que den lugar a su inclusión en el campo de aplicación de este Régimen General.

3\. La base de cotización tendrá como tope mínimo la cuantía establecida en el artículo 19.2.

4\. El Ministerio de Empleo y Seguridad Social adecuará, en función de los días y horas trabajados, los topes mínimos y las bases mínimas fijados para cada grupo de categorías profesionales, en relación con los supuestos en que, por disposición legal, se establezca expresamente la cotización por días o por horas.

```catala
scope SsGeneralRegimeContributionBase:
  # Contrato del llamador: los tres importes llegan resueltos —la remuneración
  # computable del art. 147, el tope mínimo del art. 148.3 y el tope máximo que fija
  # la Ley de Presupuestos Generales del Estado del ejercicio (art. 148.1, `:2571`)—,
  # y el tope máximo es único para todas las actividades y categorías profesionales y
  # aplicable también en pluriempleo (art. 148.2, `:2573`).

  # Art. 148.3: «La base de cotización tendrá como tope mínimo la cuantía establecida
  # en el artículo 19.2». Una base por debajo del tope mínimo se eleva a él; una base
  # igual o superior se conserva.
  label base_after_minimum_cap_art_148_3
  definition base_after_minimum_cap equals
    Money.max of minimum_contribution_base, (monthly_computable_remuneration)

  # Art. 148.1 y 148.2: el tope máximo se aplica después del mínimo y por igual en
  # pluriempleo. Ambas cotas son importes que se pagan: se comparan y se devuelven en
  # `money` y no añaden ningún redondeo (ADR 003 §3.b).
  label contribution_base_art_148_1_and_148_2
  definition contribution_base equals
    Money.min of maximum_contribution_base, (base_after_minimum_cap)

  # La cota mínima se aplicó solo si la remuneración computable no la alcanzaba.
  definition minimum_cap_applied equals
    monthly_computable_remuneration < minimum_contribution_base

  # La cota máxima se aplicó solo si la base ya elevada al mínimo la superaba.
  definition maximum_cap_applied equals
    base_after_minimum_cap > maximum_contribution_base
```

## Artículo 19. Bases y tipos de cotización (apartados 2 y 4, a los que remiten los arts. 148.3 y 147.2.e).

Texto literal de `sources/lgss_8_2015/2026/BOE-A-2015-11724.md`, líneas 375 y 381 a 383.

2\. Las bases de cotización a la Seguridad Social, en cada uno de sus regímenes, tendrán como tope máximo las cuantías fijadas para cada año por la correspondiente Ley de Presupuestos Generales del Estado y como tope mínimo las cuantías del salario mínimo interprofesional vigente en cada momento, incrementadas en un sexto, salvo disposición expresa en contrario.

La base de cotización para la contingencia de desempleo, en todos los regímenes de la Seguridad Social que tengan cubierta la misma, será la correspondiente a las contingencias de accidentes de trabajo y enfermedades profesionales.

De igual modo, la base de cotización para determinar las aportaciones al Fondo de Garantía Salarial y para formación profesional, en todos los regímenes de la Seguridad Social en los que exista la obligación de efectuarlas, será la correspondiente a las contingencias de accidentes de trabajo y enfermedades profesionales.

```catala
scope SsGeneralRegimeMinimumContributionBase:
  # Contrato del llamador: el salario mínimo interprofesional vigente, en cómputo
  # mensual, y la cuantía del tope mínimo que fije la Ley de Presupuestos Generales
  # del Estado del ejercicio cuando exista «disposición expresa en contrario»
  # (art. 19.2, `:375`), que llega como `optional`; `Absent` cuando no la fije.

  # Art. 19.2: «incrementadas en un sexto». El factor se compone en `decimal` para que
  # el producto sobre el importe se redondee al céntimo una sola vez (ADR 003 §3.c.1).
  definition one_sixth_increase_factor equals 1.0 / 6.0

  # Art. 19.2: las cuantías del salario mínimo, «incrementadas en un sexto», dan un
  # único producto `money * decimal` con un solo redondeo (ADR 003 §3.d).
  definition wage_increased_by_one_sixth equals
    minimum_interprofessional_wage * (1.0 + one_sixth_increase_factor)

  # Art. 19.2: la fórmula del sexto es la regla. La cuantía de la Ley de
  # Presupuestos Generales del Estado no se suma ni se maximiza: sustituye a la
  # fórmula cuando la propia ley dispone otra cosa.
  label minimum_base_art_148_3_with_art_19_2
  definition minimum_contribution_base equals
    Money.max of $0, (wage_increased_by_one_sixth)

  # Art. 19.2: «salvo disposición expresa en contrario». La excepción va encadenada a
  # la regla general y nunca hermana, para que no haga saltar un `Conflict` cuando la
  # LPGE fije la cuantía (ADR 003 §4.3).
  label express_provision_to_the_contrary_art_19_2
  exception minimum_base_art_148_3_with_art_19_2
  definition minimum_contribution_base
  under condition budget_law_minimum_base_applies
  consequence equals
    match minimum_base_fixed_by_the_budget_law with pattern
    -- Absent: wage_increased_by_one_sixth
    -- Present content budget_law_base: Money.max of $0, (budget_law_base)

  # La rama que se aplicó, publicada para que quien llama sepa si rige la fórmula del
  # art. 19.2 o la cuantía de la LPGE.
  definition budget_law_minimum_base_applies equals
    match minimum_base_fixed_by_the_budget_law with pattern
    -- Absent: false
    -- Present content budget_law_base: true
```

## Artículo 147.1, párrafos tercero y cuarto. Liquidación complementaria de vacaciones.

Las percepciones correspondientes a vacaciones anuales devengadas y no disfrutadas y que sean retribuidas a la finalización de la relación laboral serán objeto de liquidación y cotización complementaria a la del mes de la extinción del contrato. La liquidación y cotización complementaria comprenderán los días de duración de las vacaciones, aun cuando alcancen también el siguiente mes natural o se inicie una nueva relación laboral durante los mismos, sin prorrateo alguno y con aplicación, en su caso, del tope máximo de cotización correspondiente al mes o meses que resulten afectados.

No obstante lo establecido en el párrafo anterior, serán aplicables las normas generales de cotización en los términos que reglamentariamente se determinen cuando, mediante ley o en ejecución de la misma, se establezca que la remuneración del trabajador debe incluir, conjuntamente con el salario, la parte proporcional correspondiente a las vacaciones devengadas.

```catala
scope SsGeneralRegimeVacationSettlement:
  # Contrato del llamador: los días de vacaciones devengadas y no disfrutadas, su
  # retribución diaria, los meses naturales que alcanza la liquidación —entero ≥ 1— y
  # el tope máximo del mes afectado (art. 147.1, párrafo tercero, `:2537`). El párrafo
  # cuarto no es un supuesto de este `scope`: quien deba incluir la parte proporcional
  # de las vacaciones en la remuneración ordinaria no invoca la liquidación.

  # Art. 147.1, párrafo tercero: «sin prorrateo alguno» —los días de vacaciones se
  # liquidan enteros, no a doce meses—. El producto se compone en `decimal` y se
  # convierte a `money` una sola vez (ADR 003 §3.c.1); un número de días negativo se
  # acota en `$0` porque es un dato fuera de dominio.
  label settlement_remuneration_art_147_1
  definition settlement_remuneration equals
    Money.max of $0, ($1.00 * ((decimal of vacation_days) * (decimal of daily_vacation_remuneration)))

  # Art. 147.1, párrafo tercero: «el tope máximo de cotización correspondiente al mes
  # o meses que resulten afectados», un producto de un solo redondeo.
  definition maximum_base_for_affected_months equals
    Money.max of $0, (maximum_contribution_base * (decimal of affected_months))

  # Art. 147.1, párrafo tercero: la liquidación complementaria se acota en el tope
  # máximo de los meses afectados, comparación en `money` sin redondeo añadido
  # (ADR 003 §3.b).
  label complementary_settlement_base_art_147_1
  definition complementary_settlement_base equals
    Money.min of settlement_remuneration, (maximum_base_for_affected_months)
```
