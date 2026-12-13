# W4-SS — Cotizaciones a la Seguridad Social: RETA y Régimen General (Oleada 4A)

Filas nuevas que introduce la Oleada 4A, en el formato de `docs/GLOSSARY.md` (término BOE |
identificador Catala | artículo). Los nombres de los siete `scope`, de sus entradas, internos y
salidas son los de la `catala-metadata` congelada por el Planner en
`docs/wave4_backlog/cotizaciones.json` (huella
`fb793cbaae2b4697f7e1bc2213d18f6aa0a3050f11cd9180edf402520f057895`); las decisiones de lectura están
en `docs/ADR/016-dudas-planner-cotizaciones.md`.

**Ningún término de `docs/GLOSSARY.md` se reutiliza.** La oleada no usa `Fiscal_types` ni
`Fiscal_math`: no hay período impositivo, ni edad cumplida, ni territorio, ni escala progresiva. La
cotización a la Seguridad Social no es un tributo y su unidad de tiempo es el mes de devengo, no el
año natural del IRPF; por eso los módulos declaran `> Module Ss_<algo>` sin `> Using`, y los únicos
tipos compartidos son los cuatro que define este documento y que se declaran **una sola vez** en el
fragmento.

## Tipos nuevos (enumeraciones y estructuras)

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Concepto retributivo excluido de la base de cotización (letras a) a e) del art. 147.2) | `SsContributionBaseExclusion` | `enumeration` (`TravelExpensesWithPublicTransport`, `TravelAndSubsistenceAllowances`, `DeathTransferSuspensionAndDismissalCompensations`, `SocialSecurityBenefitsAndTrainingAllowances`, `Overtime`) | LGSS 147.2 |
| Importe de un concepto excluido con la letra que lo excluye | `SsExcludedRemuneration` | `structure` (`amount`, `exclusion_reason`); se declara en `Ss_general_regime_contribution_base` | LGSS 147.2 |
| Contingencia o concepto cuya cotización financia el sistema | `SsSocialSecurityContingency` | `enumeration` (`CommonContingencies`, `ProfessionalContingencies`, `Unemployment`, `WageGuaranteeFund`, `VocationalTraining`, `CessationOfActivity`); se declara en `Ss_contribution_quota` y la consumen `W4-SS-04` y `W4-SS-05` | LGSS 145.1 y 308.1.b) |
| Tipo de cotización por contingencia y su reparto entre empresario y trabajador | `SsContingencyRate` | `structure` (`contingency`, `employer_rate`, `employee_rate`, `applies_to_overtime_remuneration`); se declara en `Ss_contribution_quota` | LGSS 145.1, 146 y 308.1.b) |
| Método de determinación del rendimiento neto a efectos del IRPF | `SsIncomeEstimationMethod` | `enumeration` (`DirectEstimation`, `ObjectiveEstimation`) | LGSS 308.1.c) regla 1.ª; LIRPF 30.1 |
| Tramo de la tabla general o reducida de bases del RETA | `SsRetaBracket` | `structure` (`bracket_floor`, `bracket_ceiling` como `optional of money`, `minimum_contribution_base`, `maximum_contribution_base`); se declara en `Ss_reta_contribution` y la consume `W4-SS-05` | LGSS 308.1, párrafos tercero y cuarto; 308.1.a) reglas 1.ª y 2.ª |
| Período de disfrute de la cuota reducida a una fecha de referencia | `SsReducedQuotaPeriod` | `enumeration` (`FirstPeriod`, `SecondPeriod`, `OutsideReducedQuotaPeriod`) | LETA 38 ter.1, 2 y 10 |

## Entradas, salidas y variables (Régimen General, `Ss_general_regime_contribution_base`)

| Término BOE | Identificador Catala | Condición | Artículo |
| :--- | :--- | :--- | :--- |
| Remuneración mensual a la que el trabajador tiene derecho | `entitled_monthly_remuneration` | entrada, `money` | LGSS 147.1 |
| Remuneración efectivamente percibida | `actually_received_monthly_remuneration` | entrada, `money` | LGSS 147.1 |
| Remuneración mensual computable (la mayor de las dos) | `monthly_remuneration` | interna, `money` | LGSS 147.1 |
| Percepciones de vencimiento superior al mensual | `non_monthly_remunerations` | entrada, `list of money` | LGSS 147.1, párrafo segundo |
| Prorrateo a doce meses de esas percepciones | `prorated_non_monthly_remunerations` | interna, `money` | LGSS 147.1, párrafo segundo |
| Conceptos excluidos de la base | `excluded_remunerations` | entrada, `list of SsExcludedRemuneration` | LGSS 147.2 |
| Minoración total de los conceptos excluidos | `exclusions_applied` | interna, `money` | LGSS 147.2 |
| Base de cotización mensual depurada de exclusiones | `monthly_computable_remuneration` | salida, `money` | LGSS 147.1 y 147.2 |
| Remuneración por horas extraordinarias que solo cotiza por AT y EP | `overtime_remuneration` | salida, `money` | LGSS 147.2.e) |
| Salario mínimo interprofesional vigente | `minimum_interprofessional_wage` | entrada, `money` (parámetro del llamador) | LGSS 19.2 |
| Cuantía del tope mínimo que fija la Ley de Presupuestos | `minimum_base_fixed_by_the_budget_law` | entrada, `optional of money` | LGSS 19.2 («salvo disposición expresa en contrario») |
| Incremento de un sexto | `one_sixth_increase_factor` | interna, `decimal` | LGSS 19.2 |
| Salario mínimo incrementado en un sexto | `wage_increased_by_one_sixth` | interna, `money` | LGSS 19.2 |
| Tope mínimo de la base de cotización | `minimum_contribution_base` | salida, `money` | LGSS 148.3 con 19.2 |
| Se aplica la cuantía de la Ley de Presupuestos | `budget_law_minimum_base_applies` | salida, `boolean` | LGSS 19.2 |
| Tope máximo de la base de cotización | `maximum_contribution_base` | entrada, `money` (parámetro del llamador) | LGSS 148.1 y 148.2 |
| Base acotada por el tope mínimo | `base_after_minimum_cap` | interna, `money` | LGSS 148.3 |
| Base de cotización del Régimen General | `contribution_base` | salida, `money` | LGSS 148 |
| Se ha aplicado el tope mínimo | `minimum_cap_applied` | salida, `boolean` | LGSS 148.3 |
| Se ha aplicado el tope máximo | `maximum_cap_applied` | salida, `boolean` | LGSS 148.1 y 148.2 |
| Días de vacaciones devengadas y no disfrutadas | `vacation_days` | entrada, `integer` | LGSS 147.1, párrafo tercero |
| Retribución diaria de esas vacaciones | `daily_vacation_remuneration` | entrada, `money` | LGSS 147.1, párrafo tercero |
| Meses afectados por la liquidación complementaria | `affected_months` | entrada, `integer` | LGSS 147.1, párrafo tercero |
| Retribución de las vacaciones sin prorrateo | `settlement_remuneration` | interna, `money` | LGSS 147.1, párrafo tercero |
| Tope máximo del mes o meses afectados | `maximum_base_for_affected_months` | interna, `money` | LGSS 147.1, párrafo tercero |
| Base de la liquidación y cotización complementaria | `complementary_settlement_base` | salida, `money` | LGSS 147.1, párrafo tercero |

## Entradas y salidas (cuota del Régimen General, `Ss_contribution_quota`)

| Término BOE | Identificador Catala | Condición | Artículo |
| :--- | :--- | :--- | :--- |
| Tipos de cotización por contingencia | `contingency_rates` | entrada, `list of SsContingencyRate` (parámetro del llamador) | LGSS 145.1, 146.1 y 308.1.b) |
| Base sobre la que se aplica cada tipo | `rate_base` | interna, `money` | LGSS 147.1 y 147.2.e) |
| Aportación empresarial | `employer_contribution` | salida, `money` | LGSS 145.1 |
| Aportación del trabajador | `employee_contribution` | salida, `money` | LGSS 145.1 |
| Cuota total del Régimen General | `total_contribution` | salida, `money` | LGSS 145.1 |
| Tipo de la tarifa de primas de AT y EP | `tariff_rate` | entrada, `decimal` (parámetro del llamador) | LGSS 146.1 y 19.4 |
| Medios eficaces de prevención | `uses_effective_prevention_means` | entrada, `boolean` | LGSS 146.3 |
| Incumplimiento de las obligaciones de seguridad y salud | `breaches_occupational_safety_obligations` | entrada, `boolean` | LGSS 146.3 |
| Reiteración del incumplimiento | `repeated_breach` | entrada, `boolean` | LGSS 146.3 |
| Ajuste aplicable a la tarifa de primas | `adjustment_rate` | interna, `decimal` | LGSS 146.3 |
| Tipo de AT y EP ajustado | `adjusted_rate` | salida, `decimal` (el **máximo** que permite el apartado; el concedido llega en `tariff_rate`) | LGSS 146.3 |

## Entradas y salidas (rendimientos computables del RETA, `Ss_reta_computable_income`)

| Término BOE | Identificador Catala | Condición | Artículo |
| :--- | :--- | :--- | :--- |
| Rendimiento neto de la actividad determinado a efectos del IRPF | `net_income` | entrada, `money` (se consume de `Business_direct_estimation.DirectBusinessNetIncome.direct_business_net_income`, W1-06) | LGSS 308.1.c) regla 1.ª; LIRPF 28.1 |
| Cuotas de la Seguridad Social y aportaciones a mutualidades alternativas del titular | `social_security_and_mutual_fund_contributions` | entrada, `money` | LGSS 308.1.c) regla 1.ª, párrafo tercero |
| Método de estimación aplicable | `estimation_method` | entrada, `SsIncomeEstimationMethod` | LGSS 308.1.c) regla 1.ª |
| Rendimiento neto previo en estimación objetiva | `objective_estimation_prior_net_income` | entrada, `money` | LGSS 308.1.c) regla 1.ª, párrafo cuarto |
| Minoración del rendimiento neto previo de las actividades agrícolas, forestales y ganaderas | `agricultural_forestry_or_livestock_minimisation` | entrada, `money` | LGSS 308.1.c) regla 1.ª, párrafo cuarto |
| La actividad es agrícola, forestal o ganadera | `agricultural_forestry_or_livestock_activity` | entrada, `boolean` | LGSS 308.1.c) regla 1.ª, párrafo cuarto |
| El rendimiento lo imputa una entidad en atribución de rentas (suprime el incremento de las cuotas) | `income_imputed_by_entity_in_income_attribution` | entrada, `boolean` | LGSS 308.1.c) regla 1.ª, párrafo quinto |
| Rendimiento computable en estimación objetiva | `objective_estimation_computable_income` | interna, `money` | LGSS 308.1.c) regla 1.ª |
| Rendimiento computable de la actividad | `computable_income` | salida, `money` | LGSS 308.1.c) regla 1.ª |
| Deducción por gastos genéricos aplicable | `generic_expense_deduction_rate` | interna, `decimal` | LGSS 308.1.c) regla 2.ª |
| Autónomo de las letras b) o e) del art. 305.2 | `autonomous_worker_under_article_305_2_b_or_e` | entrada, `boolean` | LGSS 308.1.c) regla 2.ª |
| Días en alta en el régimen especial durante el período a regularizar | `days_registered_in_special_regime` | entrada, `integer` | LGSS 308.1.c) regla 2.ª y 308.1.a) regla 4.ª |
| Deducción por gastos genéricos del 7 o del 3 por ciento | `deductible_generic_expenses` | salida, `money` | LGSS 308.1.c) regla 2.ª |
| Rendimiento computable neto de la deducción genérica | `net_computable_income` | salida, `money` | LGSS 308.1.c) regla 2.ª |
| Rendimiento neto computable anual | `annual_net_computable_income` | entrada, `money` | LGSS 308.1.a) regla 1.ª |
| Meses del período a regularizar | `months_of_the_regularised_period` | entrada, `integer` (divisor blindado) | LGSS 308.1.c) regla 3.ª |
| Promedio mensual de los rendimientos netos | `monthly_average_net_income` | salida, `money` | LGSS 308.1.a) regla 1.ª |

## Entradas y salidas (base y cuota del RETA, `Ss_reta_contribution`)

| Término BOE | Identificador Catala | Condición | Artículo |
| :--- | :--- | :--- | :--- |
| Tabla general de bases de cotización | `general_table_brackets` | entrada, `list of SsRetaBracket` (parámetro del llamador) | LGSS 308.1, párrafo tercero |
| Tabla reducida de bases de cotización | `reduced_table_brackets` | entrada, `list of SsRetaBracket` (parámetro del llamador) | LGSS 308.1.a) regla 2.ª |
| Base mínima de cotización del Régimen General (límite inferior del tramo 1 general) | `general_regime_minimum_contribution_base` | entrada, `money` | LGSS 308.1, párrafo cuarto |
| Se aplica la tabla reducida | `reduced_table_applies` | salida, `boolean` | LGSS 308.1.a) regla 2.ª |
| Tramo aplicable | `applicable_bracket` | salida, `SsRetaBracket` | LGSS 308.1.a) reglas 1.ª y 2.ª |
| Base de cotización mensual elegida | `chosen_contribution_base` | entrada, `money` (en los períodos de la regla 5.ª, la base que fija expresamente la Inspección, que ha de ser superior) | LGSS 308.1.a) reglas 1.ª y 5.ª |
| Base mínima del grupo 7 del Régimen General | `general_regime_group_7_minimum_base` | entrada, `money` (parámetro del llamador) | LGSS 308.1.a) regla 4.ª |
| Base mínima del tramo 1 de la tabla general | `first_general_table_bracket_minimum_base` | entrada, `money` (parámetro del llamador) | LGSS 308.1.a) regla 5.ª |
| Autónomo de las letras b), e) o k) del art. 305.2 | `autonomous_worker_under_article_305_2_b_e_or_k` | entrada, `boolean` | LGSS 308.1.a) regla 4.ª |
| Alta de oficio | `ex_officio_registration` | entrada, `boolean` | LGSS 308.1.a) regla 5.ª |
| Cota mínima aplicable a la base elegida | `minimum_contribution_base` | interna, `money` | LGSS 308.1.a) reglas 3.ª a 5.ª |
| Cota máxima aplicable a la base elegida | `maximum_contribution_base` | interna, `money` | LGSS 308.1.a) regla 3.ª |
| Base de cotización mensual del RETA | `contribution_base` | salida, `money` | LGSS 308.1.a) |
| La base mínima se ha elevado a la del grupo 7 | `minimum_base_raised_to_group_7` | salida, `boolean` | LGSS 308.1.a) regla 4.ª |
| Cuota mensual del RETA | `monthly_quota` | salida, `money` | LGSS 308.1.b) |
| Cuota mensual desglosada por contingencia | `monthly_quota_by_contingency` | salida, `list of money` | LGSS 308.1.b) |

## Entradas y salidas (regularización anual del RETA, `Ss_reta_annual_regularisation`)

| Término BOE | Identificador Catala | Condición | Artículo |
| :--- | :--- | :--- | :--- |
| Base definitiva proporcional del período | `proportional_definitive_base` | interna, `money` | LGSS 308.1.c) regla 3.ª |
| Base de cotización mensual definitiva | `definitive_contribution_base` | salida, `money` | LGSS 308.1.c) regla 3.ª |
| Se presentó la declaración del IRPF con ingresos declarados | `income_tax_return_filed_with_declared_income` | entrada, `boolean` | LGSS 308.1.c) regla 5.ª |
| Se aplica la base mínima del grupo 7 | `minimum_base_of_group_7_applied` | salida, `boolean` | LGSS 308.1.c) regla 5.ª |
| Base mensual provisional sobre la que se cotizó | `provisional_contribution_base` | entrada, `money` | LGSS 308.1.a) regla 6.ª |
| Cuota provisional efectivamente ingresada | `provisional_quota` | entrada, `money` | LGSS 308.1.c) regla 4.ª |
| Cuotas provisionales ingresadas en período voluntario | `provisional_quota_paid_in_the_voluntary_period` | entrada, `boolean` | LGSS 308.1.c) regla 4.ª, párrafo tercero |
| Cuota mensual de la base definitiva | `definitive_monthly_quota` | interna, `money` | LGSS 308.1.c) regla 4.ª |
| Cuota total del período a la base definitiva | `definitive_total_quota` | interna, `money` | LGSS 308.1.c) regla 4.ª |
| Diferencia de regularización con signo | `regularisation_difference` | salida, `money` | LGSS 308.1.c) regla 4.ª |
| Importe a ingresar | `amount_due` | salida, `money` | LGSS 308.1.c) regla 4.ª, párrafo primero |
| Importe a devolver de oficio | `refund_due` | salida, `money` | LGSS 308.1.c) regla 4.ª, párrafo segundo |
| Meses del período a regularizar | `months_of_the_regularised_period` | entrada, `integer` (divisor blindado) | LGSS 308.1.c) regla 3.ª |

## Entradas y salidas (cuota reducida, `Ss_reta_reduced_quota`)

| Término BOE | Identificador Catala | Condición | Artículo |
| :--- | :--- | :--- | :--- |
| Alta inicial en el régimen especial | `initial_registration` | entrada, `boolean` | LETA 38 ter, párrafo introductorio |
| Años transcurridos desde la baja anterior | `years_since_previous_registration` | entrada, `integer` | LETA 38 ter, párrafo introductorio y 38 ter.4 |
| Años de baja exigidos | `required_absence_years` | salida, `integer` | LETA 38 ter, párrafo introductorio y 38 ter.4 |
| Reducción solicitada en el alta | `requested_at_registration` | entrada, `boolean` | LETA 38 ter.3 |
| Familiar hasta el segundo grado del autónomo | `family_member_up_to_second_degree` | entrada, `boolean` | LETA 38 ter.11 |
| Miembro de un instituto de vida consagrada | `member_of_consecrated_life_institute` | entrada, `boolean` | LETA 38 ter.11 |
| Disfrutó las reducciones en un alta anterior | `previously_enjoyed_reductions` | entrada, `boolean` | LETA 38 ter.4 |
| La cuota reducida es aplicable | `reduced_quota_applies` | salida, `boolean` | LETA 38 ter |
| Fecha de efectos del alta | `registration_effective_date` | entrada, `date` | LETA 38 ter.1 |
| Fecha de referencia del cómputo de meses | `reference_date` | entrada, `date` | LETA 38 ter.1, 2 y 10 |
| Meses transcurridos desde el alta | `months_since_registration` | interna, `integer` | LETA 38 ter.1, 2 y 10 |
| Período de disfrute aplicable | `applicable_period` | interna, `SsReducedQuotaPeriod` | LETA 38 ter.1, 2 y 10 |
| Discapacidad igual o superior al 33 por ciento, violencia de género o terrorismo | `severe_disability_gender_violence_or_terrorism_victim` | entrada, `boolean` | LETA 38 ter.10 |
| Rendimientos por debajo del salario mínimo interprofesional anual | `income_below_interprofessional_wage` | interna, `boolean` | LETA 38 ter.2 |
| Salario mínimo interprofesional anual | `annual_minimum_interprofessional_wage` | entrada, `money` (parámetro del llamador) | LETA 38 ter.2 |
| El segundo período abarca parte de dos años naturales | `second_period_spans_two_natural_years` | entrada, `boolean` | LETA 38 ter.2, párrafo segundo |
| Los rendimientos del año natural anterior también fueron inferiores | `prior_natural_year_income_below_interprofessional_wage` | entrada, `boolean` | LETA 38 ter.2, párrafo segundo |
| Cuantía mensual de la cuota reducida | `monthly_reduced_quota` | entrada, `money` (parámetro del llamador) | LETA 38 ter.1, párrafo segundo; RDL 13/2022 DT 5.ª |
| Cuantía mensual a partir del mes vigesimoquinto | `monthly_reduced_quota_from_twenty_fifth_month` | entrada, `money` (parámetro del llamador) | RDL 13/2022 DT 5.ª |
| Base mínima del tramo inferior de la tabla general | `first_general_table_bracket_minimum_base` | entrada, `money` (parámetro del llamador) | LETA 38 ter.5 |
| Base de cotización a efectos de prestaciones | `contribution_base_for_benefits` | salida, `money` | LETA 38 ter.5 |
| Cotización por cese de actividad y formación profesional exigible | `cessation_of_activity_and_training_contribution_due` | salida, `boolean` | LETA 38 ter.1 |
| Meses del segundo período afectados por la reducción | `months_of_the_second_period_affected_by_reduction` | entrada, `integer` (divisor blindado) | LETA 38 ter.6, párrafo tercero |
| La regularización del art. 308.1.c) procede | `regularisation_applies` | salida, `boolean` | LETA 38 ter.6 |

## Entradas y salidas (autónomo societario, `Ss_autonomo_societario`)

| Término BOE | Identificador Catala | Condición | Artículo |
| :--- | :--- | :--- | :--- |
| Participación en el capital social | `capital_share` | entrada, `decimal` | LGSS 305.2.b) y 308.1.c) regla 1.ª, párrafo quinto |
| Funciones de dirección y gerencia | `performs_direction_and_management_functions` | entrada, `boolean` | LGSS 305.2.b), presunción 3.º |
| La familia reúne al menos la mitad del capital | `family_holds_at_least_half_of_the_capital` | entrada, `boolean` | LGSS 305.2.b), presunción 1.º |
| La Administración acredita el control efectivo | `administration_proves_effective_control` | entrada, `boolean` | LGSS 305.2.b), párrafo final |
| Comprendido obligatoriamente en el RETA | `compulsorily_included_in_reta` | salida, `boolean` | LGSS 305.2.b) |
| Condición de administrador de la entidad | `is_director` | entrada, `boolean` | LGSS 308.1.c) regla 1.ª, párrafo quinto |
| Rendimientos íntegros de la participación en fondos propios | `equity_profit_distributions` | entrada, `money` (se consume de `Movable_capital_income.gross_movable_capital_income`, W1-05) | LGSS 308.1.c) regla 1.ª, párrafo quinto |
| Rendimientos de trabajo derivados de su actividad en la entidad | `work_income_from_the_entity` | entrada, `money` | LGSS 308.1.c) regla 1.ª, párrafo quinto |
| Se alcanza el umbral de participación del párrafo quinto | `participation_threshold_met` | interna, `boolean` | LGSS 308.1.c) regla 1.ª, párrafo quinto |
| Rendimiento computable del socio societario | `computable_income` | salida, `money` | LGSS 308.1.c) regla 1.ª, párrafo quinto |
| Base elevada a la mínima del grupo 7 | `definitive_base_floored_at_group_7` | salida, `money` | LGSS 308.1.a) regla 4.ª |

## Términos del BOE que no se modelan en esta oleada

| Término BOE | Motivo |
| :--- | :--- |
| Prestaciones de la Seguridad Social (incapacidad temporal, nacimiento y cuidado de menor, cese de actividad, jubilación, incapacidad permanente, muerte y supervivencia, desempleo) | No son cotización; `out_of_scope` del fragmento y del ADR 016 §9. |
| Regímenes especiales del mar, la minería del carbón, los estudiantes y los funcionarios | Fuera del alcance de la oleada (ADR 013 y ADR 016 §9). |
| Recargos e intereses de la Seguridad Social (arts. 28 y siguientes LGSS) | La instrucción de la oleada los excluye expresamente; el módulo de regularización no los cuantifica (ADR 016 §9). |
| Bonificaciones y reducciones de cuota de los arts. 31, 31 bis, 32 y 32 bis, 38 bis, 38 quater y 38 quinquies LETA, y las bonificaciones por contratación | La LETA del texto fijado solo trae el art. 38 ter con vigencia 2026; el resto se cita y no se modela (ADR 016 §3 y §9). |
| Cotización en supuestos especiales de los arts. 149 a 153 bis y 309 a 313 LGSS | Reglas de cotización de supuestos especiales, no de la base general ni de la cuota ordinaria. |
| Tablas de tramos y bases de 2023, 2024 y 2025 (RDL 13/2022 DT 1.ª) y cuota reducida de 80 y 160 euros (DT 5.ª) | Derecho no aplicable a 2026: se citan como vector de prueba y no como fuente de cifras (ADR 016 §1 y §3). |
| Ejercicios 2032 y siguientes (DA 1.ª del RDL 13/2022) | Fuera del horizonte de la oleada. |
| Cuantías de la Ley de Presupuestos Generales del Estado de 2026, Real Decreto del salario mínimo interprofesional y Orden de módulos del método de estimación objetiva | Normas no fijadas en `sources/`: entran como parámetros del llamador (ADR 016 §1). |
| Tarifa de primas de AT y EP y Real Decreto 1539/2003 | Reglamento no fijado en `sources/`: el tipo llega ya elegido en `contingency_rates` (ADR 016 §1). |
| Estatuto de los Trabajadores (cuantía de las indemnizaciones exentas del art. 147.2.c) | Norma no fijada en `sources/`: el importe excluido entra del llamador. |
| Retribución del administrador (arts. 17.2.e) y 27.2 LIRPF) y reserva legal y límites al reparto de dividendos (Ley 1/2010) | Materia de la Oleada 4D. |
