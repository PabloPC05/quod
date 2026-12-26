> Module Bizkaia_care_deductions
> Using Fiscal_types

# W2-BI-21 — Deducciones por cuidado de menores, reincorporación tras el cuidado y paralización por cuidado de descendientes (arts. 83 bis, 83 ter y 83 quater)

Texto legal literal copiado sin modificar de `sources/ccaa/2026/bizkaia/NF-13-2013.md` (norma fijada `CCAA_BIZKAIA`, SHA-256 `0079e9ef0f2d882a8f90ec22b3b33e12fd23d22e8d893f80d5e4c1b3a9badabe`).

## Catala metadata congelada

```catala-metadata
declaration scope BizkaiaCareDeduction:
  # Art. 83 bis: 250 euros, o 500 si la persona cuidadora es profesional del cuidado, con
  # prorrateo por partes iguales entre los contribuyentes con derecho.
  input indefinite_home_employee_contract content boolean
  input professional_caregiver content boolean
  # Art. 83 bis.4: los 500 euros alcanzan a quien cuida a «personas a las que se refieren las
  # letras b) y c) del apartado 2 anterior», nunca a un menor de la letra a).
  input person_under_care_is_within_letters_b_or_c content boolean
  input contract_or_termination_days content integer
  input taxpayers_sharing_the_deduction content integer
  # Art. 83 bis.2: circunstancias de convivencia que dan derecho a la deducción.
  input lives_with_a_child_under_twelve content boolean
  input lives_with_a_disabled_or_dependent_relative content boolean
  input taxpayer_or_spouse_has_recognised_disability_or_dependency content boolean
  # Art. 83 bis.3.b): las personas contribuyentes y sus cónyuges o parejas de hecho «deben
  # desarrollar actividades por cuenta propia o ajena por las cuales perciban rendimientos del
  # trabajo o de actividades económicas en el ejercicio».
  input taxpayer_or_spouse_earns_employment_or_business_income content boolean
  output care_deduction content money

declaration scope BizkaiaReincorporationDeduction:
  # Art. 83 ter: 1.500 euros por año de paralización, 50 % más en partos múltiples, prorrateo
  # por días y por mitades entre progenitoras.
  input taxpayer_is_woman content boolean
  input years_of_pause content integer
  input multiple_birth_or_adoption content boolean
  # Art. 83 ter.3: la jornada reducida de los 12 meses, que supone «trabajar un máximo del 67 por
  # ciento del tiempo correspondiente a la jornada completa», y la de la reincorporación, que
  # supone «trabajar, al menos, el 85 por ciento del tiempo correspondiente a la jornada completa
  # de su puesto de trabajo». Son dos porcentajes distintos y el prorrateo se hace por el primero.
  input reduced_jornada_percentage content decimal
  input reincorporation_jornada_percentage content decimal
  input pause_days_in_the_period content integer
  input days_in_the_year content integer
  input parents_coexisting_with_the_minor content integer
  input minor_is_under_age content boolean
  input person_is_descendant_or_adopted content boolean
  # Art. 83 ter.2: «Haber estado de alta en la seguridad social en calidad de persona trabajadora
  # por cuenta ajena o por cuenta propia, persona socia trabajadora de cooperativa o personal
  # funcionario, durante al menos 9 meses dentro de los 18 meses inmediatos y anteriores a la
  # fecha del nacimiento o formalización de la adopción», no haber desempeñado actividad
  # retribuida durante los 12 meses inmediatos y posteriores y haberse reincorporado dentro de la
  # ventana de la letra c).
  input nine_months_registered_in_the_eighteen_previous_months content boolean
  input twelve_months_without_paid_activity content boolean
  input reincorporated_within_the_window content boolean
  # Art. 83 ter.6: se asimilan a los descendientes las personas vinculadas por tutela,
  # acogimiento permanente o guarda con fines de adopción formalizados ante la Entidad Pública.
  input descendant_assimilation_by_tutela_acogimiento_or_guarda content boolean
  output reincorporation_deduction content money

declaration scope BizkaiaCarePauseDeduction:
  # Art. 83 quater: solo hombres, para descendientes o adoptados menores de cuatro años.
  input taxpayer_is_man content boolean
  input minor_is_under_four content boolean
  input person_is_descendant_or_adopted content boolean
  # Art. 83 quater: hasta 200 euros por año, con el mismo incremento y los mismos prorrateos.
  input years_of_pause content integer
  input multiple_birth_or_adoption content boolean
  input worked_jornada_percentage content decimal
  # Art. 83 quater.1, párrafo 2.º: la reducción de jornada exige que la jornada completa «no sea
  # inferior al 50 por 100 de la jornada laboral legalmente establecida».
  input full_jornada_share_of_the_legal_jornada content decimal
  input pause_days_in_the_period content integer
  input days_in_the_year content integer
  input taxpayers_sharing_the_deduction content integer
  # Art. 83 quater.2: alta en la Seguridad Social durante al menos 9 meses dentro de los 18 meses
  # inmediatos y anteriores a la fecha del nacimiento o formalización de la adopción.
  input nine_months_registered_in_the_eighteen_previous_months content boolean
  # Art. 83 quater.5: se asimilan a los descendientes las personas vinculadas por tutela,
  # acogimiento permanente o guarda con fines de adopción.
  input descendant_assimilation_by_tutela_acogimiento_or_guarda content boolean
  output care_pause_deduction content money
```

## Implementación

```catala
scope BizkaiaCareDeduction:
  label no_right_to_care_deduction
  definition care_deduction equals $0
  label care_deduction
  exception no_right_to_care_deduction
  definition care_deduction under condition (indefinite_home_employee_contract and contract_or_termination_days >= 183 and (lives_with_a_child_under_twelve or lives_with_a_disabled_or_dependent_relative or taxpayer_or_spouse_has_recognised_disability_or_dependency) and (taxpayer_or_spouse_earns_employment_or_business_income or taxpayer_or_spouse_has_recognised_disability_or_dependency)) consequence equals Money.max of $0, (if taxpayers_sharing_the_deduction > 0 then $1.00 * (decimal of (if professional_caregiver and person_under_care_is_within_letters_b_or_c then 500 else 250) / decimal of taxpayers_sharing_the_deduction) else $0)

scope BizkaiaReincorporationDeduction:
  label no_right_to_reincorporation_deduction
  definition reincorporation_deduction equals $0
  label reincorporation_deduction
  exception no_right_to_reincorporation_deduction
  definition reincorporation_deduction under condition (taxpayer_is_woman and minor_is_under_age and (person_is_descendant_or_adopted or descendant_assimilation_by_tutela_acogimiento_or_guarda) and years_of_pause > 0 and reduced_jornada_percentage <= 67% and reincorporation_jornada_percentage >= 85% and pause_days_in_the_period >= 0 and days_in_the_year > 0 and parents_coexisting_with_the_minor > 0 and nine_months_registered_in_the_eighteen_previous_months and twelve_months_without_paid_activity and reincorporated_within_the_window) consequence equals Money.max of $0, ($1.00 * (decimal of 1500 * (if multiple_birth_or_adoption then 150% else 100%) * (100% - reduced_jornada_percentage) * decimal of pause_days_in_the_period / decimal of days_in_the_year / decimal of parents_coexisting_with_the_minor))

scope BizkaiaCarePauseDeduction:
  label no_right_to_care_pause_deduction
  definition care_pause_deduction equals $0
  label care_pause_deduction
  exception no_right_to_care_pause_deduction
  definition care_pause_deduction under condition (taxpayer_is_man and minor_is_under_four and (person_is_descendant_or_adopted or descendant_assimilation_by_tutela_acogimiento_or_guarda) and years_of_pause > 0 and worked_jornada_percentage <= 67% and full_jornada_share_of_the_legal_jornada >= 50% and pause_days_in_the_period >= 0 and days_in_the_year > 0 and taxpayers_sharing_the_deduction > 0 and nine_months_registered_in_the_eighteen_previous_months) consequence equals Money.max of $0, ($1.00 * (decimal of 200 * (if multiple_birth_or_adoption then 150% else 100%) * (100% - worked_jornada_percentage) * decimal of pause_days_in_the_period / decimal of days_in_the_year / decimal of taxpayers_sharing_the_deduction))
```

## Texto literal

Artículo 83 bis. Deducción por cuidado de menores y personas con determinado grado de dependencia o discapacidad.

1. Los y las contribuyentes que satisfagan cantidades por la contratación de forma indefinida a trabajadores o trabajadoras afiliadas en el Sistema Especial para Empleados de Hogar del Régimen General de la Seguridad Social para el cuidado de determinadas personas, podrán practicar una deducción de 250 euros por periodo impositivo.

Cuando dos o más contribuyentes tengan derecho a la aplicación de esta deducción, su importe se prorrateará por partes iguales.

2. La deducción resultará aplicable cuando concurra alguna de las circunstancias siguientes:

a) Que el o la contribuyente conviva con una o varias personas menores de 12 años, sean descendientes, adoptadas, acogidas o tuteladas del mismo o de la misma, que cumplan los requisitos de convivencia y renta que den derecho a la aplicación de la deducción prevista en el artículo 79 de esta Norma Foral.

b) Que el o la contribuyente conviva con una o varias personas descendientes, adoptadas, acogidas o tuteladas, ascendientes en línea directa, por consanguinidad, afinidad, adopción hasta el segundo grado que tengan la consideración de personas con discapacidad con un grado igual o superior al 65 % o que tengan reconocida la situación de dependencia en cualquiera de sus grados, de acuerdo con lo previsto en el Real Decreto 174/2011, de 11 de febrero, por el que se aprueba el baremo de valoración de la situación de dependencia establecido por la Ley 39/2006, de 14 de diciembre, de Promoción de la Autonomía Personal y Atención a las personas en situación de dependencia, y cumplan los requisitos de convivencia y renta que den derecho a la aplicación de la deducción por descendientes o ascendientes previstas en los artículos 79 y 81 de esta Norma Foral.

c) Que el o la contribuyente o su cónyuge o pareja de hecho tengan reconocido alguno de los grados de dependencia o discapacidad referidos en la letra b) anterior.

3. Para la aplicación de la deducción regulada en este artículo deben cumplirse los siguientes requisitos:

a) Que alguno de los o de las contribuyentes que satisfaga cantidades por la contratación esté en situación de alta en la Seguridad Social como persona empleadora titular de un hogar familiar, haya contratado con carácter indefinido una o varias personas respecto de las que cotice en el Sistema Especial para Empleados de Hogar del Régimen General de la Seguridad Social durante el periodo en que se pretenda aplicar la deducción.

A estos efectos, se entenderá cumplido el requisito anterior, cuando la contratación se formalice a través de empresas que proporcionan servicios de asistencia y cuidado personal en el hogar.

En el período impositivo en el que se efectúe la contratación o la extinción de la relación laboral, la duración mínima del contrato será de 183 días.

b) Los y las contribuyentes, y en su caso, sus cónyuges o parejas de hecho, deben desarrollar actividades por cuenta propia o ajena por las cuales perciban rendimientos del trabajo o de actividades económicas en el ejercicio, salvo que tengan reconocido alguno de los grados de discapacidad o dependencia que den derecho a la aplicación de la deducción prevista en el artículo 82 de la presente Norma Foral.

4. El importe de la deducción prevista en el apartado 1 anterior será de 500 euros por periodo impositivo cuando la persona cuidadora tenga la consideración de profesional del cuidado de personas a las que se refieren las letras b) y c) del apartado 2 anterior, en los términos que se establezcan reglamentariamente.

Artículo 83 ter. Deducción por reincorporación al mercado laboral tras el cuidado de menores.

1. Las personas contribuyentes que sean mujeres podrán aplicar, en el ejercicio en el que se reincorporen al mercado laboral, tras haber paralizado o cesado en su actividad laboral, empresarial o profesional con motivo del cuidado de descendientes o adoptados menores de edad, una deducción de 1.500 euros por cada año de paralización o cese que transcurra desde la finalización de los permisos por nacimiento y cuidado de menores remunerados y legalmente reconocidos hasta la reincorporación.

Esta deducción se incrementará en un 50 por 100 cuando se trate de partos o adopciones múltiples.

2. Para la aplicación de la deducción se deberán cumplir los requisitos que se establecen a continuación:

a) Haber estado de alta en la seguridad social en calidad de persona trabajadora por cuenta ajena o por cuenta propia, persona socia trabajadora de cooperativa o personal funcionario, durante al menos 9 meses dentro de los 18 meses inmediatos y anteriores a la fecha del nacimiento o formalización de la adopción.

b) No haber desempeñado actividad retribuida durante, al menos, los 12 meses inmediatos y posteriores a la fecha de finalización de los permisos por nacimiento y cuidado de menor remunerados y legalmente reconocidos.

c) Haberse reincorporado al mercado laboral dentro del periodo comprendido entre la finalización del plazo mínimo de 12 meses establecido en la letra b) anterior y los 12 meses posteriores al día en el que el menor que genere el derecho a aplicar la deducción cumpla los tres años.

A estos efectos, se considerará asimismo que se han reincorporado al mercado laboral las personas inscritas como demandantes de empleo y servicios en Lanbide Servicio Vasco de Empleo u otros Servicios Públicos de Empleo, en las condiciones que se establezcan reglamentariamente.

3. Se entenderá asimismo cumplido el requisito a que se refiere la letra b) del apartado anterior cuando la persona contribuyente haya continuado con su actividad laboral durante el periodo al que se refiere dicha letra, pero haya pasado a acogerse durante el mismo a una modalidad de jornada reducida de trabajo que suponga trabajar un máximo del 67 por ciento del tiempo correspondiente a la jornada completa de su puesto de trabajo.

Cuando se dé la circunstancia señalada en este apartado se entenderá que se ha producido la reincorporación al mercado laboral a que se refiere la letra c) del apartado anterior cuando la persona contribuyente pase a realizar una jornada de trabajo que suponga trabajar, al menos, el 85 por ciento del tiempo correspondiente a la jornada completa de su puesto de trabajo.

En estos supuestos, la deducción prevista en el apartado 1 de este artículo se prorrateará en función del porcentaje de reducción de la jornada de trabajo que se aplique.

4. Cuando la paralización o cese de la actividad se haya extendido durante una fracción de año la cuantía de la deducción será proporcional al número de días que dicha fracción represente sobre la totalidad del mismo.

Cuando exista más de una persona progenitora o adoptante que convivan con el o la menor que genere el derecho a aplicar la deducción, esta se practicará por mitades en la declaración de cada uno de ellos.

5. Las cantidades no deducidas por insuficiencia de cuota íntegra en el periodo impositivo de reincorporación al mercado laboral se podrán aplicar en las declaraciones de los cinco periodos impositivos siguientes.

6. A los efectos de este artículo, se asimilarán a los y las descendientes aquellas personas vinculadas a la persona contribuyente por razón de tutela, acogimiento permanente o guarda con fines de adopción formalizados ante la Entidad Pública con competencia en materia de protección de menores.

Artículo 83 quater. Deducción por paralización, cese o reducción en su actividad laboral, empresarial o profesional con motivo del cuidado de descendientes o adoptados menores de edad.

1. Las personas contribuyentes que sean hombres que paralicen o cesen en su actividad laboral, empresarial o profesional con motivo del cuidado de personas descendientes o adoptadas menores de 4 años, podrán aplicar una deducción de hasta 200 euros por cada año de paralización o cese que transcurra desde la finalización de los permisos por nacimiento y cuidado de menores remunerados y legalmente reconocidos, en las condiciones previstas en este artículo.

Será asimismo aplicable la deducción cuando el contribuyente continúe con su actividad laboral acogiéndose a una modalidad de jornada reducida de trabajo con motivo del cuidado de alguna de las personas relacionadas en el párrafo anterior, que suponga trabajar un máximo del 67 por 100 del tiempo correspondiente a la jornada completa de su puesto de trabajo, siempre que su jornada completa no sea inferior al 50 por 100 de la jornada laboral legalmente establecida. En estos casos, la deducción prevista en el primer párrafo de este apartado se prorrateará en función del porcentaje de reducción de la jornada de trabajo que se aplique.

Esta deducción se incrementará en un 50 por 100 cuando se trate de partos o adopciones múltiples.

Cuando dos hombres tengan derecho a la aplicación de esta deducción, su importe se prorrateará por partes iguales.

2. Para la aplicación de la deducción se deberá haber estado de alta en la Seguridad Social en calidad de trabajador por cuenta ajena o por cuenta propia, socio trabajador de cooperativa o funcionario, durante al menos 9 meses dentro de los 18 meses inmediatos y anteriores a la fecha del nacimiento o formalización de la adopción.

3. Cuando la paralización o cese de la actividad, o la reducción de jornada solo se haya extendido durante una fracción del año, la cuantía de la deducción será proporcional al número de días que dicha fracción represente sobre la totalidad del mismo.

4. Será incompatible la aplicación de la deducción prevista en este artículo con la aplicación de la deducción prevista en el artículo 83 bis para una misma persona menor objeto de los cuidados durante los periodos de días coincidentes.

5. A los efectos de este artículo, se asimilarán a los y las descendientes aquellas personas vinculadas al contribuyente por razón de tutela, acogimiento permanente o guarda con fines de adopción formalizados ante la Entidad Pública con competencia en materia de protección de menores.
