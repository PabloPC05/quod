# Glosario canónico BOE (ES) <-> Catala (EN)

Toda declaración (`scope`, `structure`, `enumeration`, campo o variable) en `src/` debe usar exactamente el identificador inglés de esta tabla.

## Tipos transversales (`Fiscal_types`)

| Término BOE / AEAT | Identificador Catala | Tipo / Notas |
| :--- | :--- | :--- |
| Período impositivo (arts. 12 y 13 LIRPF) | `TaxPeriod` | `scope` con `tax_year`, `deceased_on`, `period_start`, `accrual_date`, `period_end` |
| Ejercicio fiscal | `tax_year` | `integer` (ej. `2026`); entrada de `TaxPeriod` |
| Fecha de fallecimiento del contribuyente | `deceased_on` | `optional of date`; entrada de `TaxPeriod` (art. 13 LIRPF) |
| Inicio del período impositivo | `period_start` | `date`; salida de `TaxPeriod` (1 de enero del ejercicio) |
| Fecha de devengo | `accrual_date` | `date`; salida de `TaxPeriod` (31-12 o fecha de fallecimiento, arts. 12.2 y 13.2) |
| Fin del período impositivo | `period_end` | `date`; salida de `TaxPeriod` (coincide con `accrual_date`) |
| Edad cumplida a una fecha (art. 61.3.ª LIRPF) | `CompletedAge` | `scope` con `birth_date`, `reference_date` y `completed_age` |
| Fecha de nacimiento | `birth_date` | `date`; entrada de `CompletedAge` |
| Fecha de referencia del cómputo | `reference_date` | `date`; entrada de `CompletedAge` (usar `TaxPeriod.accrual_date`) |
| Edad cumplida | `completed_age` | `integer`; salida de `CompletedAge` |
| Comunidad Autónoma de régimen común | `CommonRegimeAutonomousCommunity` | `enumeration` de 15 valores (tabla siguiente) |
| Territorio Histórico del País Vasco | `BasqueHistoricalTerritory` | `Alava` / `Bizkaia` / `Gipuzkoa` |
| Territorio foral | `ForalTerritory` | `Navarre` / `Basque content BasqueHistoricalTerritory` |
| Ciudad con Estatuto de Autonomía | `AutonomousCity` | `Ceuta` / `Melilla` (art. 68.4 y DA 32.ª LIRPF) |
| Territorio de residencia habitual (art. 72 LIRPF) | `ResidenceTerritory` | `CommonRegime content …` / `ForalRegime content …` / `CityRegime content …` / `AbroadRegime` (arts. 8.2, 10.1 y 65) |
| Modalidad de tributación | `FilingMode` | `Individual` / `Joint` |
| Grado de discapacidad | `DisabilityLevel` | `None` / `Between33And65` / `AtLeast65` |
| Ayuda de terceras personas / movilidad reducida | `requires_assistance_or_reduced_mobility` | `boolean` |

La enumeración antigua `AutonomousCommunity` está retirada: mezclaba regímenes y territorios. Las decisiones están en `docs/ADR/001-territorio-fiscal.md`.

## Aritmética fiscal (`Fiscal_math`)

Escala progresiva por tramos, común a todas las escalas del Impuesto: la general del art. 63.1, las
del ahorro de los arts. 66.1 y 66.2, la de residentes en el extranjero del art. 65, las 15 escalas
autonómicas y la cuota de retención del art. 85.1 RIRPF. El módulo no contiene cifras legales: cada
escala entra como lista de tramos.

| Término BOE / AEAT | Identificador Catala | Tipo / Notas |
| :--- | :--- | :--- |
| Escala progresiva por tramos (arts. 63.1, 65 y 66 LIRPF) | `ProgressiveScale` | `scope` con `scale_brackets`, `base_amount` y `scale_gross_tax` |
| Tramo de la escala (fila de la tabla) | `ScaleBracket` | `structure` con `bracket_floor`, `bracket_width` y `applicable_rate` |
| Base liquidable – Hasta euros (límite inferior del tramo) | `bracket_floor` | `money`; campo de `ScaleBracket` |
| Resto base liquidable – Hasta euros (amplitud del tramo) | `bracket_width` | `optional of money`; `Absent` = «En adelante» |
| Tipo aplicable – Porcentaje | `applicable_rate` | `decimal`; tipo del tramo |
| Escala aplicada (tabla de tramos completa) | `scale_brackets` | `list of ScaleBracket`; entrada de `ProgressiveScale` |
| Base sobre la que se aplica la escala | `base_amount` | `money`; entrada de `ProgressiveScale` |
| Cuota íntegra de la escala (columna «Cuota íntegra – Euros») | `scale_gross_tax` | `money`; salida de `ProgressiveScale` |

`scale_gross_tax` no es la cuota íntegra estatal del art. 62 (`state_gross_tax`): es la cuota que
produce una escala, que la cuota íntegra estatal suma y minora con el mínimo personal y familiar
(art. 63.1.2.º).

## Comunidades Autónomas de régimen común (`CommonRegimeAutonomousCommunity`)

Las 15 comunidades autónomas del art. 4.1 LIRPF con régimen común (las 17 menos el País Vasco y Navarra):

| Término BOE | Identificador Catala |
| :--- | :--- |
| Andalucía | `Andalusia` |
| Aragón | `Aragon` |
| Asturias | `Asturias` |
| Illes Balears | `BalearicIslands` |
| Canarias | `CanaryIslands` |
| Cantabria | `Cantabria` |
| Castilla y León | `CastileAndLeon` |
| Castilla-La Mancha | `CastileLaMancha` |
| Cataluña | `Catalonia` |
| Extremadura | `Extremadura` |
| Galicia | `Galicia` |
| La Rioja | `LaRioja` |
| Madrid | `Madrid` |
| Murcia | `Murcia` |
| Comunidad Valenciana | `ValencianCommunity` |

## LIRPF — Ley 35/2006

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Rendimientos íntegros del trabajo | `gross_employment_income` | Art. 17 |
| Gastos deducibles del trabajo | `deductible_employment_expenses` | Art. 19 |
| Rendimiento neto del trabajo | `net_employment_income` | Art. 19 |
| Reducción por rendimientos del trabajo | `employment_income_reduction` | Art. 20 |
| Base imponible general | `general_tax_base` | Art. 48 |
| Base imponible del ahorro | `savings_tax_base` | Art. 49 |
| Base liquidable general | `general_taxable_base` | Art. 50 |
| Base liquidable del ahorro | `savings_taxable_base` | Art. 50 |
| Mínimo del contribuyente | `taxpayer_personal_allowance` | Art. 57 |
| Mínimo por descendientes | `descendants_allowance` | Art. 58 |
| Mínimo por ascendientes | `ascendants_allowance` | Art. 59 |
| Mínimo por discapacidad | `disability_allowance` | Art. 60 |
| Escala general estatal | `state_general_scale` | Art. 63 |
| Cuota íntegra estatal | `state_gross_tax` | Art. 62-66 |
| Cuota íntegra autonómica | `regional_gross_tax` | Art. 73-77 |
| Cuota líquida | `net_tax_liability` | Art. 67 / 77 |
| Cuota diferencial | `final_tax_due` | Art. 79 |

## Oleada 1 — identificadores por módulo


Incorporados desde `docs/glossary_proposals/` en la Wave Gate 1 (2026-12-10). Los campos son locales a su *scope*: un mismo identificador en dos módulos (p. ej. `transmission_value` en `Capital_gains_rules` y `Capital_gains_exemptions`) designa el mismo concepto legal.


### Exemptions_and_accrual (W1-01) — `src/lirpf/2026/exemptions_and_accrual.catala_en.md`

Términos nuevos que introduce `src/lirpf/2026/exemptions_and_accrual.catala_en.md`, con el formato de `docs/GLOSSARY.md`. Todos los identificadores van en inglés y ninguno reutiliza un nombre ya presente en el glosario ni en `Fiscal_types` / `Fiscal_math`.

#### Scopes

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Indemnizaciones por despido o cese del trabajador (exención) | `SeveranceExemption` | Art. 7.e LIRPF y art. 1 RIRPF |
| Rendimientos del trabajo por trabajos realizados en el extranjero (exención) | `ForeignWorkExemption` | Art. 7.p LIRPF y art. 6 RIRPF |
| Rentas exentas del contribuyente | `GeneralExemptions` | Arts. 6 y 7 LIRPF |
| Imputación temporal de rentas | `TemporalImputation` | Art. 14 LIRPF |

#### Exención por despido o cese (`SeveranceExemption`, art. 7.e LIRPF y art. 1 RIRPF)

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Indemnización por despido o cese percibida | `severance_paid` | Art. 7.e |
| Cuantía establecida con carácter obligatorio | `mandatory_severance_amount` | Art. 7.e, párrafo primero |
| Límites establecidos con carácter obligatorio para el despido improcedente | `improper_dismissal_mandatory_amount` | Art. 7.e, párrafo segundo |
| Despido colectivo o extinción del art. 52.c) del Estatuto de los Trabajadores por causas económicas, técnicas, organizativas, de producción o fuerza mayor | `is_collective_or_objective_dismissal` | Art. 7.e, párrafo segundo |
| Vuelta a prestar servicios a la misma empresa o a otra vinculada en los tres años siguientes | `resumed_service_with_same_or_linked_employer` | Art. 1 RIRPF |
| Cuantía obligatoria aplicable antes del límite de 180.000 euros | `statutory_exempt_limit` | Art. 7.e, párrafos primero y segundo |
| Límite de la indemnización exenta (180.000 euros) | `severance_exemption_limit` | Art. 7.e, párrafo cuarto |
| Indemnización exenta | `exempt_severance_income` | Art. 7.e |
| Indemnización no exenta | `taxable_severance_income` | Art. 7.e |

#### Exención por trabajos en el extranjero (`ForeignWorkExemption`, art. 7.p LIRPF y art. 6 RIRPF)

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Retribuciones no específicas devengadas en el año | `annual_fixed_employment_income` | Art. 6.2 RIRPF |
| Retribuciones específicas correspondientes a los servicios prestados en el extranjero | `specific_foreign_services_income` | Art. 6.2 RIRPF |
| Días de estancia efectiva en el extranjero | `days_abroad` | Art. 6.2 RIRPF |
| Número total de días del año | `days_in_year` | Art. 6.2 RIRPF |
| Rendimientos devengados por reparto proporcional | `prorated_foreign_income` | Art. 6.2 RIRPF |
| Rendimientos del trabajo por trabajos efectivamente realizados en el extranjero | `foreign_work_income` | Art. 7.p y art. 6.2 RIRPF |
| Trabajos realizados para una empresa o entidad no residente o un establecimiento permanente en el extranjero | `works_for_non_resident_entity` | Art. 7.p, requisito 1.º |
| Impuesto de naturaleza idéntica o análoga y convenio con cláusula de intercambio de información | `taxed_abroad_on_identical_or_analogous_tax` | Art. 7.p, requisito 2.º |
| Régimen de excesos excluidos de tributación | `excess_regime_applies` | Art. 7.p, párrafo cuarto |
| Rendimientos del trabajo exentos por trabajos en el extranjero | `foreign_work_exempt_income` | Art. 7.p |
| Resto de rendimientos del trabajo no exento | `foreign_work_taxable_income` | Art. 7.p |

#### Resto de rentas exentas (`GeneralExemptions`, arts. 6 y 7 LIRPF)

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Renta sujeta al Impuesto sobre Sucesiones y Donaciones | `income_subject_to_inheritance_and_gift_tax` | Art. 6.4 |
| Renta sujeta al Impuesto sobre la Renta de las Personas Físicas | `income_subject_to_irpf` | Art. 6.4 |
| Indemnización por responsabilidad civil por daños personales | `damages_recognised_income` | Art. 7.d, párrafo primero |
| Cuantía legal o judicialmente reconocida | `damages_recognised_amount` | Art. 7.d, párrafo primero |
| Indemnización por daños personales derivada de acuerdo de mediación | `mediated_damages_income` | Art. 7.d, párrafo segundo |
| Intervención de un tercero neutral y acuerdo elevado a escritura pública | `mediation_requirements_met` | Art. 7.d, párrafo segundo |
| Indemnización por daños personales derivada de contrato de seguro de accidentes | `accident_insurance_damages_income` | Art. 7.d, párrafo tercero |
| Primas que hubieran podido reducir la base imponible o ser gasto deducible | `accident_insurance_premiums_deductible` | Art. 7.d, párrafo tercero |
| Importe del sistema para la valoración de los daños y perjuicios causados a las personas en accidentes de circulación | `damages_valuation_system_amount` | Art. 7.d, párrafos segundo y tercero |
| Prestación percibida por entierro o sepelio | `burial_income` | Art. 7.r |
| Gastos incurridos por entierro o sepelio | `burial_expenses_incurred` | Art. 7.r |
| Rendimientos del trabajo derivados de aportaciones a patrimonios protegidos | `protected_assets_income` | Art. 7.w |
| Renta mínima de inserción, Ingreso Mínimo Vital y demás ayudas a colectivos en riesgo de exclusión | `minimum_income_support_income` | Art. 7.y |
| Indicador público de renta de efectos múltiples (IPREM) | `public_income_indicator` | Art. 7.w y art. 7.y |
| Resto de rentas exentas del art. 7 (letras a, b, c, f, g, h, i, j, k, l, m, n, ñ, o, q, s, t, u, v, x y z) | `other_article_7_exempt_income` | Art. 7 |
| Indemnizaciones por daños personales exentas | `exempt_damages_income` | Art. 7.d |
| Prestación por entierro o sepelio exenta | `exempt_burial_income` | Art. 7.r |
| Rendimientos derivados de patrimonios protegidos exentos | `exempt_protected_assets_income` | Art. 7.w |
| Renta mínima de inserción y demás ayudas exentas | `exempt_minimum_income_support_income` | Art. 7.y |
| Rentas exentas del contribuyente | `general_exempt_income` | Art. 7 |

#### Imputación temporal (`TemporalImputation`, art. 14 LIRPF)

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Ejercicio fiscal del período analizado | `tax_year` | Art. 14 (con `Fiscal_types.TaxPeriod`) |
| Fecha en que el rendimiento del trabajo o del capital es exigible | `employment_or_capital_income_due_date` | Art. 14.1.a |
| Ganancia o pérdida patrimonial | `is_capital_gain_or_loss` | Art. 14.1.c |
| Fecha en que tiene lugar la alteración patrimonial | `capital_gain_alteration_date` | Art. 14.1.c |
| Renta pendiente de resolución judicial | `judicial_resolution_pending` | Art. 14.2.a |
| Fecha en que la resolución judicial adquiere firmeza | `judicial_resolution_final_date` | Art. 14.2.a |
| Ganancia patrimonial derivada de ayuda pública | `public_aid_capital_gain` | Art. 14.2.c |
| Fecha de cobro de la ayuda pública | `public_aid_collection_date` | Art. 14.2.c |
| Percepción de los rendimientos en un período impositivo distinto al de exigibilidad | `received_in_later_tax_period` | Art. 14.2.b |
| Pérdida de la condición de contribuyente por cambio de residencia | `loses_contributor_status` | Art. 14.3 |
| Fecha de entrega o puesta a disposición en la operación a plazos | `delivery_date` | Art. 14.2.d |
| Fecha del vencimiento del último plazo | `last_installment_due_date` | Art. 14.2.d |
| Operación a plazos o con precio aplazado (más de un año entre la entrega y el último plazo) | `installment_price_deferral_exceeds_one_year` | Art. 14.2.d |
| Fallecimiento del contribuyente en el período | `has_deceased` | Art. 14.4 |
| Fecha de imputación temporal de la renta | `imputation_date` | Art. 14 |
| Ejercicio al que se imputa la renta | `imputed_tax_year` | Art. 14 |
| Autoliquidación complementaria por percepción posterior | `complementary_self_assessment_required` | Art. 14.2.b |
| Rentas pendientes de imputación integradas en el último período | `pending_income_imputed_to_final_period` | Arts. 14.3 y 14.4 |
| Renta imputada dentro del período impositivo | `imputation_within_tax_period` | Art. 14 con arts. 12 y 13 |

#### Notas para el Integrador

- `statutory_exempt_limit`, `exempt_legally_recognised_damages`, `exempt_mediated_damages`, `exempt_accident_insurance_damages`, `requirements_met`, `requirements_not_met`, `mediation_requirements_not_met` y `has_deceased` son variables `internal`: no forman parte de la interfaz del *scope* y no hace falta que entren en el glosario si el Integrador prefiere no publicarlas.
- `deceased_on`, `tax_year`, `period`, `period_start`, `accrual_date` y `period_end` ya están en `docs/GLOSSARY.md` (§ `Fiscal_types`): aquí solo se consumen.
- Posible colisión a vigilar en la fusión: `GeneralExemptions` usa `general_exempt_income`, que resume rentas exentas del art. 7 sin incluir las de `SeveranceExemption` ni `ForeignWorkExemption`. Si otro ticket de la tanda usa un nombre parecido para un total de rentas exentas, el total completo debe componerse fuera de este módulo.
- La lista `other_article_7_exempt_income` cubre las letras del art. 7 que no tienen regla cuantitativa propia. Si un ticket posterior modela alguna de esas letras (por ejemplo, con el RIRPF art. 2 para becas), este `input` debe dejar de absorberla.


### Employment_gross (W1-02) — `src/lirpf/2026/employment_gross.catala_en.md`

Filas nuevas que necesita el ticket, en el formato de `docs/GLOSSARY.md`. Los nombres de los
tres *scopes* (`GrossEmploymentIncome`, `IrregularWorkReduction`, `InKindValuation`) no se
proponen: vienen fijados por `docs/WAVE1_BACKLOG.json`. `gross_employment_income` ya está en
`docs/GLOSSARY.md` (art. 17 LIRPF) y se reutiliza tal cual.

#### Artículo 17 LIRPF — rendimiento íntegro del trabajo (`GrossEmploymentIncome`)

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Contraprestaciones o utilidades dinerarias del trabajo | `monetary_compensations` | Art. 17.1 |
| Exceso de dietas y asignaciones para gastos de viaje sujeto a gravamen | `taxable_travel_and_subsistence_allowances` | Arts. 17.1.d) LIRPF y 9.A.6 RIRPF |
| Retribuciones en especie computables (ya valoradas y depuradas de exenciones) | `in_kind_income` | Arts. 17.1 y 42-43 |
| Rendimiento calificado como actividad económica por ordenación por cuenta propia | `reclassified_as_business_income` | Art. 17.3 |
| Total de contraprestaciones dinerarias computables | `total_compensations` | Art. 17.1 |

#### Artículo 18 LIRPF y artículo 12 RIRPF — reducción por irregularidad (`IrregularWorkReduction`)

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Reducción del 30 por ciento por rendimientos irregulares | `irregular_work_reduction` | Art. 18.2 y 18.3 |
| Cuantía total del rendimiento del trabajo a computar | `gross_amount` | Art. 18.2, último párrafo |
| Período de generación superior a dos años | `generation_period_over_two_years` | Art. 18.2, párrafo 1.º |
| Rendimiento obtenido de forma notoriamente irregular en el tiempo | `notoriously_irregular_in_time` | Art. 18.2 y art. 12.1 RIRPF |
| Rendimiento imputado en un único período impositivo | `imputed_in_single_tax_period` | Art. 18.2 y art. 12.1 RIRPF |
| Prestación percibida en forma de renta | `paid_as_income_stream` | Art. 18.1 y 18.3 |
| Prestación del artículo 17.2.a) | `article_17_2_a_benefit` | Art. 18.2, párrafo 1.º |
| Reducción ya aplicada en los cinco períodos impositivos anteriores | `reduction_applied_in_previous_five_tax_periods` | Art. 18.2, párrafo 3.º |
| Rendimiento derivado de la extinción de relación laboral o mercantil | `derives_from_termination_of_employment_or_mercantile_relationship` | Art. 18.2, párrafos 2.º, 5.º y 6.º |
| Prestación del artículo 17.2.a) 1.ª y 2.ª | `is_article_17_2_a_1_or_2_benefit` | Art. 18.3 |
| Prestación percibida en forma de capital | `received_in_capital_form` | Art. 18.3 |
| Más de dos años transcurridos desde la primera aportación | `more_than_two_years_since_first_contribution` | Art. 18.3 |
| Prestación por invalidez | `invalidity_benefit` | Art. 18.3, párrafo 2.º |
| Contribuciones empresariales imputadas que reducen la base imponible | `employer_contributions_imputed_reducing_tax_base` | Art. 18.4 |
| Período de generación que permite la reducción (ya depurado de la exclusión de cinco años) | `generation_period_allows_reduction` | Art. 18.2, párrafos 1.º y 3.º |
| Rendimiento que cumple la calificación de irregular | `qualifies_as_irregular_income` | Art. 18.2 y art. 12.1 RIRPF |
| Rendimiento que reúne los requisitos del 30 por ciento del apartado 2 | `eligible_irregular_income_art_18_2` | Art. 18.2 |
| Prestación que reúne los requisitos del 30 por ciento del apartado 3 | `eligible_capital_benefit_art_18_3` | Art. 18.3 |
| Cuantía del rendimiento sobre la que se aplica la reducción | `reduction_base_cap` | Art. 18.2, párrafos 4.º a 6.º |

#### Artículos 42 y 43 LIRPF — rentas en especie (`InKindValuation`)

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Clase de renta en especie del trabajo | `InKindEmploymentIncomeClass` (`enumeration`) | Arts. 42 y 43 |
| Vivienda utilizada que es propiedad del pagador | `PayerOwnedHousing` | Art. 43.1.1.º a) |
| Vivienda utilizada que no es propiedad del pagador | `RentedHousing` | Art. 43.1.1.º d) |
| Entrega de vehículo automóvil | `VehicleDelivery` | Art. 43.1.1.º b) |
| Uso de vehículo automóvil | `VehicleUse` | Art. 43.1.1.º b) |
| Préstamo con interés inferior al legal del dinero | `SubsidisedLoan` | Art. 43.1.1.º c) |
| Renta en especie valorada por el coste o importe para el pagador | `PayerCost` | Art. 43.1.1.º d) y e) |
| Comedor de empresa y fórmulas indirectas de comida | `CompanyCanteen` | Art. 42.3.a) y art. 45 RIRPF |
| Seguro de enfermedad satisfecho por la empresa | `HealthInsurance` | Art. 42.3.c) y art. 46 RIRPF |
| Tarjeta de transporte colectivo de viajeros | `PublicTransportCard` | Art. 42.3.e) |
| Entrega de acciones o participaciones a trabajadores | `CompanyShares` | Art. 42.3.f) y art. 43 RIRPF |
| Estudios de actualización, capacitación o reciclaje | `TrainingNotInKind` | Art. 42.2.a) y art. 44 RIRPF |
| Primas de seguro de accidente laboral o responsabilidad civil | `AccidentInsuranceNotInKind` | Art. 42.2.b) |
| Importe satisfecho por el pagador en la renta en especie | `amount_satisfied_by_payer` | Arts. 42.3 y 43.1.1.º d) |
| Pagador que tiene como actividad habitual la propia actividad de la renta | `payer_is_usual_provider` | Art. 43.1.1.º f) |
| Precio ofertado al público | `public_offer_price` | Art. 43.1.1.º f) y art. 48 RIRPF |
| Valor catastral del inmueble | `catastral_value` | Art. 43.1.1.º a) |
| El inmueble dispone de valor catastral notificado | `catastral_value_available` | Art. 43.1.1.º a), párrafo 3.º |
| Valores catastrales revisados en el período o en los diez anteriores | `catastral_value_revised_last_ten_years` | Art. 43.1.1.º a), párrafo 2.º |
| Valor comprobado por la Administración a efectos de otros tributos | `administration_checked_value` | Art. 43.1.1.º a), párrafo 3.º |
| Precio, contraprestación o valor de la adquisición | `acquisition_value` | Art. 43.1.1.º a), párrafo 3.º |
| Restantes contraprestaciones del trabajo | `remaining_employment_compensations` | Art. 43.1.1.º a), párrafo 4.º |
| Coste de adquisición del vehículo para el pagador | `vehicle_acquisition_cost` | Art. 43.1.1.º b) |
| El vehículo es propiedad del pagador | `vehicle_owned_by_payer` | Art. 43.1.1.º b), párrafo 2.º |
| Valor de mercado del vehículo si fuese nuevo | `vehicle_market_value_as_new` | Art. 43.1.1.º b), párrafo 2.º |
| Porcentaje de reducción de la valoración del vehículo eficiente | `vehicle_valuation_reduction_rate` | Art. 43.1.1.º b), párrafo 3.º |
| Interés pagado del préstamo | `interest_paid` | Art. 43.1.1.º c) |
| Interés legal del dinero vigente en el período | `legal_interest_amount` | Art. 43.1.1.º c) |
| Días con derecho al servicio de comedor | `meal_allowance_days` | Art. 45.2.1.º RIRPF |
| Personas cubiertas por el seguro de enfermedad | `insured_persons` | Art. 42.3.c) y art. 46.2 RIRPF |
| Personas cubiertas con discapacidad | `insured_disabled_persons` | Art. 42.3.c) y art. 46.2 RIRPF |
| La sociedad es una empresa emergente del art. 3 de la Ley 28/2022 | `company_is_emerging_startup` | Art. 42.3.f), párrafo 2.º |
| Oferta de acciones en las mismas condiciones para todos los trabajadores | `offer_extended_to_all_employees` | Art. 43.2.1.º RIRPF |
| Participación superior al 5 por ciento del trabajador o de sus allegados | `owns_over_five_percent_of_company` | Art. 43.2.2.º RIRPF |
| El pagador entregó metálico para adquirir los bienes o servicios | `payer_delivers_cash_to_acquire_the_goods` | Art. 42.1, párrafo 2.º |
| Ingreso a cuenta sobre la renta en especie | `withholding_on_account` | Art. 43.2 |
| Ingreso a cuenta repercutido al perceptor | `withholding_repercutido_to_recipient` | Art. 43.2 |
| Porcentaje aplicable al valor catastral | `catastral_value_percentage` | Art. 43.1.1.º a) |
| Base de cálculo del valor catastral (valor catastral o 50 % del mayor valor) | `catastral_base_amount` | Art. 43.1.1.º a) |
| Valoración de la vivienda | `housing_valuation` | Art. 43.1.1.º a) |
| Base del 20 por ciento en el uso de vehículo | `vehicle_use_base` | Art. 43.1.1.º b) |
| Valoración del uso de vehículo | `vehicle_valuation` | Art. 43.1.1.º b) |
| Valor de la renta en especie antes de la exención | `gross_value` | Art. 43.1.1.º |
| Valoración de la renta en especie | `valuation_amount` | Art. 43.1.1.º |
| Importe exento de la renta en especie | `exempt_amount` | Art. 42.3 |
| Renta en especie computable | `taxable_in_kind_income` | Art. 43.2 |
| Límite exento del seguro de enfermedad | `health_insurance_exempt_limit` | Art. 42.3.c) y art. 46.2 RIRPF |
| Límite exento de la entrega de acciones | `company_shares_exempt_limit` | Art. 42.3.f) |
| Importe exento conforme al artículo 42 | `statutory_exempt_amount` | Arts. 42.2 y 42.3 |

#### Nota para el Integrador

`PayerCost` agrupa las letras d) y e) del art. 43.1.1.º («por el coste para el pagador» y «por su
importe»): el valor coincide en ambos casos y separarlas obligaría a duplicar la entrada
`amount_satisfied_by_payer`. Si la tanda 2 necesita discriminarlas, se añaden dos constructores
sin cambiar la valoración.


### Employment_net (W1-03) — `src/lirpf/2026/employment_net.catala_en.md`

Términos nuevos introducidos por `src/lirpf/2026/employment_net.catala_en.md` (arts. 19 y 20 LIRPF; arts. 10 y 11 RIRPF). Los identificadores que ya figuran en `docs/GLOSSARY.md` (`gross_employment_income`, `deductible_employment_expenses`, `net_employment_income`, `employment_income_reduction`, `requires_assistance_or_reduced_mobility`, `DisabilityLevel`) se reutilizan sin cambios y no se repiten aquí.

#### Entradas de entrada (`input`)

| Término BOE | Identificador | Artículo |
| :--- | :--- | :--- |
| Cotizaciones a la Seguridad Social o a mutualidades generales obligatorias de funcionarios | `social_security_contributions` | Art. 19.2.a) LIRPF |
| Detracciones por derechos pasivos | `passive_rights_deductions` | Art. 19.2.b) LIRPF |
| Cotizaciones a colegios de huérfanos o entidades similares | `orphan_school_contributions` | Art. 19.2.c) LIRPF |
| Cuotas satisfechas a sindicatos | `union_fees` | Art. 19.2.d) LIRPF y art. 10 RIRPF |
| Cuotas satisfechas a colegios profesionales (parte correspondiente a los fines esenciales) | `professional_college_fees` | Art. 19.2.d) LIRPF y art. 10 RIRPF |
| Gastos de defensa jurídica | `legal_defence_expenses` | Art. 19.2.e) LIRPF |
| Grado de discapacidad del contribuyente | `disability_level` (`Fiscal_types.DisabilityLevel`) | Art. 19.2.f) LIRPF |
| Trabajador activo | `active_worker` | Art. 19.2.f) LIRPF, párrafo tercero |
| Desempleado inscrito en la oficina de empleo | `unemployed_registered_at_employment_office` | Art. 19.2.f) LIRPF, párrafo segundo; art. 11.1 RIRPF |
| Puesto de trabajo que exige el traslado de la residencia habitual a un nuevo municipio | `relocation_requires_change_of_residence` | Art. 19.2.f) LIRPF, párrafo segundo; art. 11.1 RIRPF |
| Período impositivo del cambio de residencia y el siguiente | `relocation_period_offset` (`optional of integer`: `0` = período del cambio, `1` = período siguiente, `Absent` = sin cambio de residencia) | Art. 19.2.f) LIRPF, párrafo segundo |
| Rentas, excluidas las exentas, distintas de las del trabajo | `non_employment_income_excluding_exempt` | Art. 20 LIRPF, primer párrafo |

#### Entradas de salida (`output`)

| Término BOE | Identificador | Artículo |
| :--- | :--- | :--- |
| Resto de gastos deducibles del art. 19.2 (letras a a e) | `expenses_excluding_other_expenses` | Art. 19.2 LIRPF y art. 20 LIRPF, párrafo final |
| Otros gastos distintos de los anteriores | `other_deductible_expenses` | Art. 19.2.f) LIRPF |

#### Variables internas (`internal`)

| Término BOE | Identificador | Artículo |
| :--- | :--- | :--- |
| Cuotas de colegios profesionales deducibles con el límite de 500 euros anuales | `professional_college_fees_deductible` | Art. 10 RIRPF |
| Gastos de defensa jurídica deducibles con el límite de 300 euros anuales | `legal_defence_expenses_deductible` | Art. 19.2.e) LIRPF |
| Persona con discapacidad | `is_disabled` | Art. 19.2.f) LIRPF |
| Grado de discapacidad igual o superior al 65 por ciento | `disability_at_least_65` | Art. 19.2.f) LIRPF |
| Incremento por discapacidad de la letra f) | `disability_increment` | Art. 19.2.f) LIRPF |
| Período impositivo cubierto por el incremento por traslado | `relocation_period_eligible` | Art. 19.2.f) LIRPF, párrafo segundo |
| Incremento por traslado de la letra f) | `relocation_increment` | Art. 19.2.f) LIRPF, párrafo segundo; art. 11.1 RIRPF |
| Letra f) del art. 19.2 antes de aplicar su límite | `other_expenses_before_limit` | Art. 19.2.f) LIRPF |
| Límite de la letra f) del art. 19.2 | `other_expenses_limit` | Art. 19.2.f) LIRPF, último párrafo |
| Rendimiento neto del trabajo a efectos de la reducción del art. 20 | `net_employment_income_for_reduction` | Art. 20 LIRPF, párrafo final |
| Requisitos de cuantía de la reducción del art. 20 | `income_limits_met` | Art. 20 LIRPF, primer párrafo |
| Cuantía de la reducción según el tramo del art. 20 | `bracket_reduction` | Art. 20 LIRPF, letras a), b) y c) |
| Rendimiento neto del trabajo antes de la reducción del art. 20 | `net_employment_income_before_reduction` | Art. 19.1 LIRPF |
| Reducción del art. 20 aplicable (mayor que cero) | `reduction_applied` | Art. 20 LIRPF, último párrafo |

#### Notas de interpretación

1. **Art. 19.2.d) LIRPF y art. 10 RIRPF (límite de 500 euros).** La Ley remite el límite a la norma reglamentaria y el Reglamento lo fija solo para las cuotas de colegios profesionales. Por eso se separan `union_fees` (sin límite, art. 10 RIRPF, primera frase) y `professional_college_fees` (con el límite de 500 euros anuales). No se aplica el límite a las cuotas sindicales.
2. **Art. 19.2.f) LIRPF, incremento por discapacidad.** El incremento de 7.750 euros sustituye al de 3.500 euros, no se acumula: ambos son «el incremento» de la misma cuantía de 2.000 euros. El modelo lo expresa con `label`/`exception` sobre `disability_increment`.
3. **Art. 19.2.f) LIRPF, límite de la letra f).** El límite (rendimiento íntegro menos el resto de gastos deducibles) se acota inferiormente en cero: un gasto deducible negativo no está previsto por el texto.
4. **Art. 20 LIRPF, umbral de 19.747,5 euros.** El texto exige rendimientos netos «inferiores a», así que el umbral es estricto; el de 6.500 euros es «superiores a», de modo que la reducción se mantiene exactamente en 6.500 euros.


### Real_estate_income (W1-04) — `src/lirpf/2026/real_estate_income.catala_en.md`

Identificadores nuevos que necesita `Real_estate_income` y que no figuran en
`docs/GLOSSARY.md`. Todos van en inglés, sin acentos y con el término del BOE al que responden.
Ninguno reutiliza ni redefine un nombre de `Fiscal_types` o `Fiscal_math`, y ninguno coincide con
los identificadores ya usados en `src/` (`gross_real_estate_income` es el único que podría
confundirse con `gross_employment_income` de la LIRPF 17 y no colisiona).

#### Scopes

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Gastos deducibles del capital inmobiliario | `RealEstateDeductibleExpenses` | LIRPF 23.1; RIRPF 13 y 14 |
| Reducción por arrendamiento de vivienda | `ResidentialLeaseReduction` | LIRPF 23.2 |
| Rendimiento neto del capital inmobiliario | `NetRealEstateIncome` | LIRPF 22, 23 y 24 |

#### Enumeración y constructores

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Clase de bien o derecho productor del rendimiento | `RealEstateIncomeAsset` | LIRPF 23.1.b); RIRPF 14.2 y 14.3 |
| Inmueble | `Property` (constructor de `RealEstateIncomeAsset`) | LIRPF 23.1.b); RIRPF 14.2.a) |
| Bienes de naturaleza mobiliaria cedidos con el inmueble | `AttachedMovableAsset` (constructor de `RealEstateIncomeAsset`) | RIRPF 14.2.b) |
| Derecho o facultad de uso o disfrute sobre el inmueble | `UseRight` (constructor de `RealEstateIncomeAsset`) | LIRPF 23.1.b); RIRPF 14.3 |

#### Campos y variables — `RealEstateDeductibleExpenses` (art. 23.1 LIRPF y arts. 13 y 14 RIRPF)

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Rendimientos íntegros del capital inmobiliario | `gross_real_estate_income` | LIRPF 22 |
| Intereses de capitales ajenos, gastos de financiación, reparación y conservación | `financing_and_repair_expenses` | LIRPF 23.1.a) 1.º; RIRPF 13.a) |
| Tributos y recargos no estatales, tasas y recargos estatales | `non_state_taxes_and_charges` | LIRPF 23.1.a) 2.º; RIRPF 13.b) |
| Saldos de dudoso cobro | `doubtful_balances` | LIRPF 23.1.a) 3.º; RIRPF 13.e) |
| Saldos de dudoso cobro suficientemente justificados | `doubtful_balances_meet_requirements` | RIRPF 13.e) |
| Cantidades devengadas por terceros por servicios personales | `third_party_personal_services` | LIRPF 23.1.a) 4.º; RIRPF 13.c) |
| Otros gastos necesarios (formalización, defensa jurídica, seguros y suministros) | `other_necessary_expenses` | RIRPF 13.d), f) y g) |
| Clase de bien o derecho que produce el rendimiento | `asset` | LIRPF 23.1.b); RIRPF 14.2 y 14.3 |
| Cantidad destinada a la amortización | `claimed_amortization` | LIRPF 23.1.b); RIRPF 14.1 |
| Coste de adquisición satisfecho | `acquisition_cost_satisfied` | LIRPF 23.1.b); RIRPF 14.2.a) |
| Valor catastral sin incluir el valor del suelo | `cadastral_value_excluding_land` | LIRPF 23.1.b); RIRPF 14.2.a) |
| Coeficiente de la tabla de amortizaciones simplificada | `simplified_amortization_coefficient` | RIRPF 14.2.b) y 30.1.ª |
| Años de duración del derecho o facultad de uso o disfrute | `use_right_term_years` | RIRPF 14.3.a) |
| Derecho o facultad de uso o disfrute vitalicio | `use_right_is_lifelong` | RIRPF 14.3.b) |
| Mayor del coste de adquisición satisfecho o del valor catastral | `greater_property_value` | LIRPF 23.1.b) |
| Amortización anual del derecho o facultad de uso o disfrute | `use_right_annual_amortization` | RIRPF 14.3 |
| Techo de la amortización deducible | `amortization_ceiling` | LIRPF 23.1.b); RIRPF 14.2 y 14.3 |
| Gastos de financiación, reparación y conservación deducibles | `deductible_financing_and_repair_expenses` | LIRPF 23.1.a) 1.º |
| Exceso deducible en los cuatro años siguientes | `financing_and_repair_carryforward` | LIRPF 23.1.a) 1.º; RIRPF 13.a) |
| Saldos de dudoso cobro deducibles | `deductible_doubtful_balances` | LIRPF 23.1.a) 3.º |
| Amortización deducible | `deductible_amortization` | LIRPF 23.1.b) |
| Total de gastos deducibles | `total_deductible_expenses` | LIRPF 23.1 |

#### Campos y variables — `ResidentialLeaseReduction` (art. 23.2 LIRPF)

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Rendimiento neto calculado con arreglo al apartado 1 | `net_income_before_reduction` | LIRPF 23.2 |
| Arrendamiento de inmueble destinado a vivienda del art. 2.1 de la Ley 29/1994 | `dwelling_lease` | LIRPF 23.2 |
| Rendimiento neto positivo calculado en autoliquidación previa al procedimiento de comprobación | `net_income_self_assessed_before_verification` | LIRPF 23.2, párrafos finales |
| Renta inicial del contrato de arrendamiento | `initial_rent` | LIRPF 23.2.a) y b) |
| Última renta del anterior contrato, ya actualizada | `previous_contract_rent` | LIRPF 23.2.a) |
| Nuevo contrato formalizado por el mismo arrendador | `new_contract_by_same_lessor` | LIRPF 23.2.a) |
| Nuevo contrato celebrado con otro arrendatario | `new_contract_with_a_different_tenant` | LIRPF 23.2.a) 1.º a´) |
| Vivienda alquilada por primera vez por el contribuyente | `first_lease_of_the_dwelling` | LIRPF 23.2.b) |
| Arrendador con la consideración de gran tenedor | `landlord_is_gran_tenedor` | LIRPF 23.2.a), b) y párrafo de la prórroga tácita |
| Plazo mínimo de cinco años o última prórroga finalizados con el mismo arrendatario | `minimum_term_or_last_extension_completed_with_same_tenant` | LIRPF 23.2.a) 1.º a´) |
| Límite máximo del precio aplicable conforme al sistema de índices de precios de referencia | `maximum_applicable_price_index_limit` | LIRPF 23.2.a) 1.º a´) y b) |
| Vivienda situada en zona de mercado residencial tensionado | `dwelling_in_tensioned_residential_market_zone` | LIRPF 23.2.a) 1.º b´) y c´); b) 2.º y 3.º |
| Edad del arrendatario | `tenant_age` | LIRPF 23.2.a) 1.º b´) y d´); b) 2.º y 4.º |
| Parte del rendimiento neto que proporcionalmente corresponde a los arrendatarios que cumplen el requisito de edad | `age_qualifying_tenant_share` | LIRPF 23.2.a) y b), párrafos finales |
| Arrendamiento acogido al supuesto de arrendatario Administración Pública o entidad sin fines lucrativos que destine la vivienda al alquiler social o al alojamiento de personas en situación de vulnerabilidad económica, o vivienda acogida a programa público de vivienda con limitación de renta | `qualifying_social_housing_arrangement` | LIRPF 23.2.c) |
| Vivienda objeto de actuación de rehabilitación en los dos años anteriores | `dwelling_rehabilitated_in_previous_two_years` | LIRPF 23.2.d); RIRPF 41.1 |
| Prórroga tácita del contrato del art. 10.1 de la Ley 29/1994 | `tacit_extension_of_lease` | LIRPF 23.2, párrafo de la prórroga tácita |
| Variación de la renta inicial respecto de la última renta del anterior contrato | `initial_rent_variation_rate` | LIRPF 23.2.a) |
| Arrendatario con edad comprendida entre 18 y 35 años | `tenant_between_18_and_35` | LIRPF 23.2.a) 1.º b´) y d´); b) 2.º y 4.º |
| Concurrencia de las premisas del apartado 2 | `reduction_premises_met` | LIRPF 23.2 |
| Reducción del art. 23.2.a) 1.º | `amount_under_letter_a_number_1` | LIRPF 23.2.a) 1.º |
| Porcentaje del art. 23.2.a) 3.º | `rate_under_letter_a_number_3` | LIRPF 23.2.a) 3.º |
| Reducción del art. 23.2.a) | `amount_under_letter_a` | LIRPF 23.2.a) |
| Reducción del art. 23.2.b) | `amount_under_letter_b` | LIRPF 23.2.b) |
| Reducción del art. 23.2.b) una vez exigida la letra b) | `amount_under_letter_b_gated` | LIRPF 23.2.b) |
| Reducción del art. 23.2.c) | `amount_under_letter_c` | LIRPF 23.2.c) |
| Reducción del art. 23.2.d) | `amount_under_letter_d` | LIRPF 23.2.d) |
| Reducción del art. 23.2 antes de exigir las premisas del apartado, incluida la del 80 por ciento de la prórroga tácita | `reduction_before_premises` | LIRPF 23.2 y párrafo de la prórroga tácita |
| Reducción de mayor cuantía | `highest_applicable_reduction` | LIRPF 23.2, párrafo final |
| Porcentaje de reducción aplicado | `lease_reduction_rate` | LIRPF 23.2 |
| Reducción por arrendamiento de vivienda | `residential_lease_reduction` | LIRPF 23.2 |
| Rendimiento neto una vez aplicada la reducción | `net_income_after_reduction` | LIRPF 23.2 |

#### Campos y variables — `NetRealEstateIncome` (arts. 22, 23 y 24 LIRPF)

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Importe que por todos los conceptos debe satisfacer el adquirente, cesionario, arrendatario o subarrendatario | `amount_paid_for_all_concepts` | LIRPF 22.2 |
| Impuesto sobre el Valor Añadido o, en su caso, Impuesto General Indirecto Canario | `value_added_tax_or_igic` | LIRPF 22.2 |
| Arrendatario cónyuge o pariente, incluidos los afines, hasta el tercer grado | `lessee_is_related_party` | LIRPF 24 |
| Renta imputada resultante de las reglas del art. 85 (módulo `Imputed_income`, W1-10) | `imputed_income` | LIRPF 24 con remisión al 85 |
| Rendimiento neto del capital inmobiliario (rendimiento neto total del art. 24) | `net_real_estate_income` | LIRPF 23.1 y 24 |

`gross_real_estate_income`, `net_income_before_reduction`, `residential_lease_reduction` y los
campos de gastos y de arrendamiento de `NetRealEstateIncome` repiten los identificadores ya
propuestos arriba para los dos *scopes* que compone: son los mismos conceptos del BOE y no
necesitan fila nueva.


### Movable_capital_income (W1-05) — `src/lirpf/2026/movable_capital_income.catala_en.md`

Identificadores nuevos que usa `src/lirpf/2026/movable_capital_income.catala_en.md`.
Ninguno repite una entrada de `docs/GLOSSARY.md`; el Integrador los incorpora al fusionar.

#### Scopes

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Rendimientos íntegros del capital mobiliario de la renta del ahorro | `SavingsMovableCapital` | Arts. 25.1, 25.2 y 25.3, y 46.a) LIRPF |
| Rendimientos íntegros del capital mobiliario de la renta general | `GeneralMovableCapital` | Arts. 25.4 y 46.a) LIRPF |
| Rendimiento neto del capital mobiliario | `NetMovableCapitalIncome` | Art. 26 LIRPF |

`SavingsMovableCapital` y `GeneralMovableCapital` recogen la clasificación del art. 46.a)
LIRPF (rendimientos de los apartados 1, 2 y 3 del art. 25 frente a los del apartado 4). El
exceso sobre el triple de los fondos propios de la entidad vinculada al que se refiere el
párrafo segundo del art. 46.a) no se modela aquí: pertenece a `Tax_bases_integration`
(W1-13), que es quien integra y compensa las rentas.

#### Campos

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Rendimientos íntegros del capital mobiliario (renta del ahorro) | `gross_savings_movable_capital_income` | Art. 25.1 a 25.3 |
| Rendimientos íntegros del capital mobiliario (renta general) | `gross_general_movable_capital_income` | Art. 25.4 |
| Rendimiento neto del capital mobiliario | `net_movable_capital_income` | Art. 26.1 |
| Reducción por rendimientos del capital mobiliario con período de generación superior a dos años o notoriamente irregulares | `movable_capital_income_reduction` | Art. 26.2 |
| Rendimientos por la participación en los fondos propios de la entidad (dividendos, primas de asistencia a juntas, participaciones en beneficios, derechos de uso o disfrute sobre valores y demás utilidades del socio) | `profit_participation_income` | Art. 25.1 a) a d) |
| Importe obtenido de la distribución de la prima de emisión | `share_premium_distribution_amount` | Art. 25.1.e) |
| Valor de adquisición de las acciones o participaciones afectadas | `share_acquisition_value` | Art. 25.1.e) |
| Valores no admitidos a negociación en mercados regulados | `share_premium_from_unlisted_securities` | Art. 25.1.e), párrafo 2.º |
| Valor de los fondos propios del último ejercicio cerrado antes de la distribución de la prima | `equity_value_of_last_closed_year` | Art. 25.1.e), párrafo 2.º |
| Beneficios repartidos procedentes de reservas incluidas en los fondos propios | `benefits_distributed_from_equity_reserves` | Art. 25.1.e), párrafo 3.º |
| Reservas legalmente indisponibles generadas con posterioridad a la adquisición | `unavailable_reserves_generated_after_acquisition` | Art. 25.1.e), párrafo 3.º |
| Rendimiento de la distribución de la prima de emisión | `share_premium_income` | Art. 25.1.e) |
| Rendimientos por la cesión a terceros de capitales propios (intereses y demás contraprestaciones) | `interest_income` | Art. 25.2 |
| Contraprestación por el aplazamiento o fraccionamiento del precio | `price_deferral_consideration` | Art. 25.5 |
| El aplazamiento o fraccionamiento corresponde a operaciones de la actividad económica habitual | `deferred_price_in_habitual_economic_activity` | Art. 25.5 |
| Rendimiento por el aplazamiento o fraccionamiento del precio | `price_deferral_income` | Art. 25.5 |
| Valor de transmisión, reembolso, amortización, canje o conversión | `debt_securities_transfer_value` | Art. 25.2.b) |
| Valor de adquisición o suscripción | `debt_securities_acquisition_value` | Art. 25.2.b) |
| Gastos accesorios de adquisición y enajenación | `debt_securities_accessory_expenses` | Art. 25.2.b) |
| Rendimiento derivado de la transmisión, reembolso, amortización, canje o conversión de valores | `debt_securities_income` | Arts. 25.2.b) y 25.6 |
| Transmisión lucrativa por causa de muerte del contribuyente | `transmission_by_reason_of_death` | Art. 25.6 |
| Transmisión lucrativa por actos «inter vivos» | `gratuitous_inter_vivos_transmission` | Art. 25.6 |
| Rendimientos de operaciones de capitalización, seguros de vida o invalidez y rentas por imposición de capitales | `capitalization_insurance_and_annuity_income` | Art. 25.3 |
| Rendimientos de la propiedad intelectual e industrial | `intellectual_property_income` | Art. 25.4.a) |
| El contribuyente es el autor | `intellectual_property_author_is_taxpayer` | Art. 25.4.a) |
| Propiedad industrial afecta a actividades económicas | `intellectual_property_affected_to_economic_activity` | Art. 25.4.a) |
| Rendimientos de la prestación de asistencia técnica | `technical_assistance_income` | Art. 25.4.b) |
| La asistencia técnica tiene lugar en el ámbito de una actividad económica | `technical_assistance_in_economic_activity` | Art. 25.4.b) |
| Rendimientos del arrendamiento de bienes muebles, negocios o minas y del subarrendamiento | `movable_property_lease_income` | Art. 25.4.c) |
| El arrendamiento constituye actividad económica | `movable_property_lease_is_economic_activity` | Art. 25.4.c) |
| Rendimientos por la cesión del derecho a la explotación de la imagen | `image_rights_income` | Art. 25.4.d) |
| La cesión de la imagen tiene lugar en el ámbito de una actividad económica | `image_rights_in_economic_activity` | Art. 25.4.d) |
| Gastos de administración y depósito de valores negociables | `administration_and_deposit_expenses` | Art. 26.1.a) |
| Gastos necesarios y deterioro de los rendimientos del art. 25.4.b) y c) | `assistance_technical_and_lease_expenses` | Art. 26.1.b) y RIRPF 20 |
| Período de generación superior a dos años | `generation_period_exceeds_two_years` | Art. 26.2 |
| Rendimiento obtenido de forma notoriamente irregular en el tiempo | `irregularly_obtained_in_time` | Art. 26.2 y RIRPF 21 |
| Imputación del rendimiento en un único período impositivo | `accrued_in_single_tax_period` | Art. 26.2 |

#### Variables internas (no forman interfaz pública)

`applicable_equity_value`, `equity_value_difference`, `deductible_expenses`,
`net_income_before_reduction`, `net_general_movable_capital_income`, `reduction_qualifies`,
`reduction_base`, `qualifying_intellectual_property_income`,
`qualifying_technical_assistance_income`, `qualifying_movable_property_lease_income` y
`qualifying_image_rights_income`. Se proponen con el mismo criterio (inglés, sin abreviaturas)
solo para que el Integrador las fije si otro módulo las necesita.


### Business_direct_estimation (W1-06) — `src/lirpf/2026/business_direct_estimation.catala_en.md`

Identificadores nuevos que necesita `Business_direct_estimation` y que no figuran en
`docs/GLOSSARY.md`. Todos van en inglés, sin acentos y con el término del BOE al que responden.
Ninguno reutiliza ni redefine un nombre de `Fiscal_types` o `Fiscal_math`.

#### Scopes

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Elegibilidad del método de estimación directa y de su modalidad | `DirectEstimationEligibility` | LIRPF 27 y 30.1; RIRPF 27 a 29 |
| Provisiones deducibles y gastos de difícil justificación de la modalidad simplificada | `SimplifiedDirectExpenses` | LIRPF 30.2.4.ª; RIRPF 30 |
| Rendimiento neto de actividades económicas en estimación directa | `DirectBusinessNetIncome` | LIRPF 28 y 30.2; RIRPF 30 |

#### Enumeración y sus constructores

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Modalidad de estimación directa | `DirectEstimationModality` | LIRPF 30.1 |
| Modalidad normal | `Normal` (constructor de `DirectEstimationModality`) | LIRPF 30.1 |
| Modalidad simplificada | `Simplified` (constructor de `DirectEstimationModality`) | LIRPF 30.1 |

#### Campos y variables

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Arrendamiento de inmuebles (como posible actividad económica) | `real_estate_leasing` | LIRPF 27.2 |
| Persona empleada con contrato laboral y a jornada completa | `full_time_employee_for_leasing` | LIRPF 27.2 |
| Arrendamiento de inmuebles realizado como actividad económica | `real_estate_leasing_is_economic_activity` | LIRPF 27.2 |
| Rendimiento de actividad económica (calificación del art. 27) | `business_income_applies` | LIRPF 27.1 |
| Determinación por el método de estimación objetiva | `objectively_estimated` | RIRPF 28.1.a) |
| Importe neto de la cifra de negocios del año inmediato anterior | `net_turnover_previous_year` | RIRPF 28.1.b) |
| Importe neto de la cifra de negocios que supera el límite legal | `turnover_limit_exceeded` | RIRPF 28.1.b) |
| Renuncia a la modalidad simplificada | `renounces_simplified_modality` | RIRPF 28.1.c) y 29.1 |
| Rendimiento neto de alguna actividad determinado por la modalidad normal | `normal_modality_used_for_any_activity` | RIRPF 28.3 |
| Aplicación de la modalidad simplificada | `simplified_modality_applies` | LIRPF 30.1; RIRPF 28.1 |
| Modalidad de estimación directa aplicable al contribuyente | `direct_estimation_modality` | LIRPF 30.1 |
| Rendimiento neto previo a las provisiones y gastos de difícil justificación | `net_income_before_provisions` | RIRPF 30, regla 2.ª |
| Porcentaje del 5 por ciento sobre el rendimiento neto | `five_percent_of_net_income` | RIRPF 30, regla 2.ª |
| Importe del porcentaje acotado al límite legal | `capped_amount` | LIRPF 30.2.4.ª; RIRPF 30, regla 2.ª |
| Conjunto de provisiones deducibles y gastos de difícil justificación | `provisions_and_hard_to_justify_expenses` | LIRPF 30.2.4.ª; RIRPF 30, regla 2.ª |
| Opción por la reducción del art. 26.1 RIRPF (excluye el porcentaje) | `opts_for_art_26_1_reduction` | RIRPF 30, regla 2.ª |
| Rendimientos íntegros de actividades económicas | `gross_business_income` | LIRPF 27 |
| Gastos deducibles de actividades económicas | `deductible_business_expenses` | LIRPF 28 y 30.2; RIRPF 30 |
| Rendimiento neto de actividades económicas | `direct_business_net_income` | LIRPF 28.1 |
| Subscope de la minoración de la modalidad simplificada | `simplified_expenses` | RIRPF 30, regla 2.ª |

#### Notas para el Integrador

- `Normal` y `Simplified` son constructores de una enumeración nueva y no colisionan con
  `FilingMode` (`Individual`/`Joint`) ni con `DisabilityLevel` (`None`/`Between33And65`/
  `AtLeast65`), que son los otros dos enumerados de `Fiscal_types`.
- `capped_amount` y `five_percent_of_net_income` son `internal`: no se exportan, pero se
  documentan para que otro ticket de la misma tanda no reutilice esos nombres con otro
  significado.
- `net_income_before_provisions` describe el «rendimiento neto, excluido este concepto» del
  art. 30 RIRPF; si otro ticket necesita la misma magnitud con otro nombre, el canónico es
  éste.
- No se propone renombrar nada existente y no se toca `docs/GLOSSARY.md` (lo hace el
  Integrador al fusionar, resolviendo colisiones entre tickets).


### Business_objective_and_reductions (W1-07) — `src/lirpf/2026/business_objective_and_reductions.catala_en.md`

Términos nuevos que introduce el módulo `Business_objective_and_reductions` (LIRPF arts. 31 y
32; RIRPF arts. 32 a 39), con el formato de `docs/GLOSSARY.md`: término BOE | identificador
Catala | artículo.

#### Scopes

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Ámbito de aplicación del método de estimación objetiva (límites, renuncia y exclusión) | `ObjectiveEstimationLimits` | LIRPF 31.1.1.ª y 31.1.3.ª; RIRPF 32 a 36, 38 y 39 |
| Reducciones de los rendimientos netos de actividades económicas | `BusinessIncomeReductions` | LIRPF 32 |

#### Entradas de `ObjectiveEstimationLimits`

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Volumen de rendimientos íntegros del año inmediato anterior del conjunto de actividades económicas, excepto las agrícolas, ganaderas y forestales | `prior_year_non_agricultural_gross_income` | LIRPF 31.1.3.ª b) a´); RIRPF 32.2 a) a') |
| Volumen de rendimientos íntegros del año inmediato anterior de operaciones por las que existe obligación de expedir factura a empresario o profesional | `prior_year_invoiced_to_business_customers_income` | LIRPF 31.1.3.ª b) párrafo 3.º; RIRPF 32.2 a) |
| Volumen de rendimientos íntegros del año inmediato anterior del conjunto de actividades agrícolas, ganaderas y forestales | `prior_year_agricultural_gross_income` | LIRPF 31.1.3.ª b) b´); RIRPF 32.2 a) b') |
| Volumen de compras en bienes y servicios, excluidas las adquisiciones de inmovilizado, del ejercicio anterior | `prior_year_purchases_volume` | LIRPF 31.1.3.ª c); RIRPF 32.2 b) |
| Determinación del rendimiento neto de alguna actividad económica por el método de estimación directa | `determines_any_activity_under_direct_estimation` | LIRPF 31.1.3.ª a); RIRPF 35 |
| Actividades económicas desarrolladas total o parcialmente fuera del ámbito de aplicación del Impuesto | `activities_performed_outside_tax_scope` | LIRPF 31.1.3.ª d); RIRPF 32.2 c) |
| Renuncia al método de estimación objetiva | `waives_objective_estimation` | LIRPF 31.1.1.ª; RIRPF 33 |
| Renuncia o exclusión del régimen especial simplificado o del régimen especial de la agricultura, ganadería y pesca del IVA o del IGIC | `waives_or_is_excluded_from_vat_special_regime` | RIRPF 36 |
| Entidad en régimen de atribución de rentas con algún socio, heredero, comunero o partícipe que no es persona física contribuyente | `attribution_entity_has_non_individual_member` | RIRPF 39.1 |

#### Salida de `ObjectiveEstimationLimits`

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Aplicabilidad del método de estimación objetiva a la actividad | `objective_estimation_applies` | LIRPF 31.1.1.ª y 31.1.3.ª |

#### Entradas de `BusinessIncomeReductions`

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Rendimiento neto de las actividades económicas | `business_net_income` | LIRPF 32.2.1.º y 32.3 |
| Rendimientos netos con un período de generación superior a dos años | `long_generation_period_net_income` | LIRPF 32.1 |
| Rendimientos netos calificados reglamentariamente como obtenidos de forma notoriamente irregular en el tiempo | `notoriously_irregular_net_income` | LIRPF 32.1 |
| Imputación de los rendimientos en un único período impositivo | `imputed_in_single_tax_period` | LIRPF 32.1 |
| Actividad económica que de forma regular o habitual obtiene rendimientos con período de generación superior a dos años | `activity_regularly_obtains_such_income` | LIRPF 32.1, último párrafo |
| Rendimiento neto de la actividad determinado con arreglo al método de estimación directa | `business_income_determined_by_direct_estimation` | LIRPF 32.2.2.º a) |
| Totalidad de las entregas de bienes o prestaciones de servicios efectuadas a una única persona no vinculada, o trabajador autónomo económicamente dependiente | `all_deliveries_to_single_non_related_customer` | LIRPF 32.2.2.º b) |
| Conjunto de gastos deducibles de todas las actividades económicas que no excede del 30 por ciento de los rendimientos íntegros declarados | `deductible_expenses_within_30_percent_of_gross_income` | LIRPF 32.2.2.º c) |
| Cumplimiento durante el período impositivo de las obligaciones formales, de información, control y verificación | `all_formal_obligations_met` | LIRPF 32.2.2.º d) |
| Rendimientos del trabajo percibidos en el período impositivo (requisito de su ausencia) | `employment_income` | LIRPF 32.2.2.º e) |
| Prestaciones por desempleo o cualesquiera de las previstas en la letra a) del artículo 17.2 percibidas en el período impositivo | `public_benefits_income` | LIRPF 32.2.2.º e) |
| Al menos el 70 por ciento de los ingresos del período sujetos a retención o ingreso a cuenta | `withheld_income_at_least_70_percent` | LIRPF 32.2.2.º f) |
| Ausencia de actividad económica a través de entidades en régimen de atribución de rentas | `no_income_attribution_entity_activity` | LIRPF 32.2.2.º g) |
| Rentas, excluidas las exentas, distintas de las de actividades económicas | `other_non_exempt_income_excluding_business` | LIRPF 32.2.1.º a) |
| Rentas no exentas, incluidas las de la propia actividad económica | `non_exempt_income_including_business` | LIRPF 32.2.3.º |
| Inicio del ejercicio de una actividad económica | `started_economic_activity` | LIRPF 32.3, párrafos 1 y 2 |
| Primer período impositivo en que el rendimiento neto es positivo y el período impositivo siguiente | `within_first_or_next_positive_period` | LIRPF 32.3, párrafo 1 |
| Más del 50 por ciento de los ingresos del período procedentes de una persona o entidad de la que se obtuvieron rendimientos del trabajo el año anterior al inicio de la actividad | `prior_employment_income_from_main_customer_over_50_percent` | LIRPF 32.3, último párrafo |

#### Salidas de `BusinessIncomeReductions`

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Reducción del 30 por ciento por período de generación superior a dos años o rendimientos notoriamente irregulares | `generation_period_reduction` | LIRPF 32.1 |
| Reducción del apartado 2 del artículo 32 | `activity_income_reduction` | LIRPF 32.2 |
| Reducción del 20 por ciento por inicio de actividad | `startup_reduction` | LIRPF 32.3 |
| Rendimiento neto de actividades económicas una vez aplicadas las reducciones del artículo 32 | `business_net_income_after_reductions` | LIRPF 32 |

#### Identificadores internos (no forman parte del glosario público, se listan por trazabilidad)

`reducible_generation_income`, `employment_income_requirement_met`,
`reduction_requirements_met`, `low_income_addition`, `disability_addition`,
`low_total_income_amount`, `art_20_combined_limit`, `low_total_income_activity_reduction`,
`computed_activity_income_reduction`, `startup_reduction_base`.

#### Identificadores de `Fiscal_types` y del glosario reutilizados, no propuestos

- `Fiscal_types.DisabilityLevel` (`None` / `Between33And65` / `AtLeast65`) y
  `requires_assistance_or_reduced_mobility`: ya existen en `docs/GLOSSARY.md` y sostienen la
  letra b) del art. 32.2.1.º.
- `employment_income_reduction`: ya existe en `docs/GLOSSARY.md` (reducción del art. 20) y es
  la que limita conjuntamente con el número 3.º del art. 32.2 a 3.700 euros.
- `Fiscal_types` no se modifica: el módulo no declara tipos nuevos.


### Capital_gains_rules (W1-08) — `src/lirpf/2026/capital_gains_rules.catala_en.md`

Términos nuevos que necesita `Capital_gains_rules` (arts. 33 a 37 LIRPF y art. 40.1 RIRPF). Ninguno existe todavía en `docs/GLOSSARY.md`.

#### Scopes

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Ganancia o pérdida patrimonial (importe) | `CapitalGainOrLoss` | Arts. 33.1 y 34 |
| Exención de la ganancia por transmisión de la vivienda habitual por mayores de 65 años o personas en situación de dependencia severa o gran dependencia | `Over65PrimaryResidenceExemption` | Art. 33.4.b |
| Pérdidas patrimoniales que no se computan (antiaplicación por readquisición o por valores homogéneos) | `WashSaleLossBlock` | Art. 33.5.e, f y g |

#### Enumeraciones y sus constructores

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Título de la adquisición o de la transmisión: a título oneroso / a título lucrativo | `TransferTitle` — `Onerous` / `Lucrative` | Arts. 34.1.a, 35 y 36 |
| Elemento patrimonial según su negociación: valores admitidos a negociación / valores no admitidos a negociación / demás elementos patrimoniales | `CapitalAssetKind` — `ListedSecurity` / `UnlistedSecurity` / `OtherAsset` | Arts. 37.1.a, 37.1.b y 35.2 |
| Situación de dependencia (Ley 39/2006): sin dependencia / dependencia moderada (grado I) / dependencia severa (grado II) / gran dependencia (grado III) | `DependencySituation` — `NotDependent` / `ModerateDependency` / `SevereDependency` / `MajorDependency` | Art. 33.4.b |

#### Campos de `CapitalGainOrLoss`

| Término BOE / AEAT | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Clase de elemento patrimonial | `asset_kind` | `CapitalAssetKind` | Arts. 37.1.a, 37.1.b y 35.2 |
| Existencia de transmisión (frente a los "demás supuestos") | `is_transmission` | `boolean` | Art. 34.1 |
| Título de la adquisición | `acquisition_title` | `TransferTitle` | Arts. 35 y 36 |
| Título de la transmisión | `transmission_title` | `TransferTitle` | Arts. 35 y 36 |
| Importe real por el que la adquisición se efectuó | `acquisition_amount` | `money` | Art. 35.1.a |
| Valor de adquisición según el Impuesto sobre Sucesiones y Donaciones | `isd_acquisition_value` | `money` | Art. 36 |
| Valor de mercado del elemento en la adquisición | `acquisition_market_value` | `money` | Art. 36 |
| Coste de las inversiones y mejoras | `investment_and_improvement_costs` | `money` | Art. 35.1.b |
| Gastos y tributos inherentes a la adquisición, excluidos los intereses | `acquisition_expenses_and_taxes` | `money` | Art. 35.1.b |
| Amortizaciones (incluida la amortización mínima) | `amortizations` | `money` | Art. 35.1, párr. 2.º, y art. 40.1 RIRPF |
| Importe real por el que la enajenación se efectuó | `transmission_amount` | `money` | Art. 35.2 |
| Valor de transmisión según el Impuesto sobre Sucesiones y Donaciones | `isd_transmission_value` | `money` | Art. 36 |
| Valor normal de mercado en la fecha de la transmisión | `normal_market_value` | `money` | Arts. 34.1.b y 35.2, párr. 2.º |
| Gastos y tributos de la transmisión satisfechos por el transmitente | `transmission_expenses_and_taxes` | `money` | Art. 35.2 |
| Cotización en mercados regulados en la fecha de la transmisión | `quotation_value` | `money` | Art. 37.1.a |
| Valor del patrimonio neto del último ejercicio cerrado | `net_equity_value` | `money` | Art. 37.1.b |
| Promedio de los resultados de los tres ejercicios sociales cerrados | `three_year_average_results` | `money` | Art. 37.1.b |
| Prueba de precio entre partes independientes en condiciones normales de mercado | `independent_parties_price_evidence` | `boolean` | Art. 37.1.b |
| Valor de adquisición | `acquisition_value` | `money` | Arts. 35.1 y 36 |
| Valor de transmisión | `transmission_value` | `money` | Arts. 35.2 y 37 |
| Importe de la ganancia o pérdida patrimonial | `capital_gain_or_loss` | `money` | Art. 34.1 |

#### Campos de `Over65PrimaryResidenceExemption`

| Término BOE / AEAT | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Vivienda habitual del contribuyente | `is_primary_residence` | `boolean` | Art. 33.4.b |
| Edad cumplida del contribuyente en la fecha de la transmisión | `taxpayer_age` | `integer` | Art. 33.4.b |
| Situación de dependencia | `dependency_situation` | `DependencySituation` | Art. 33.4.b |
| Importe de la ganancia o pérdida patrimonial | `capital_gain_or_loss` | `money` | Art. 34.1 |
| Ganancia patrimonial exenta | `exempt_capital_gain` | `money` | Art. 33.4 |

#### Campos de `WashSaleLossBlock`

| Término BOE / AEAT | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Clase de elemento patrimonial | `asset_kind` | `CapitalAssetKind` | Art. 33.5.f y g |
| Fecha de la transmisión | `transfer_date` | `date` | Art. 33.5.e, f y g |
| Fecha en que el transmitente vuelve a adquirir el elemento | `reacquisition_date` | `optional of date` | Art. 33.5.e |
| Fecha de adquisición de valores homogéneos anterior o posterior | `homogeneous_acquisition_date` | `optional of date` | Art. 33.5.f y g |
| Importe de la ganancia o pérdida patrimonial | `capital_gain_or_loss` | `money` | Art. 34.1 |
| Pérdida patrimonial computada en el período | `computed_capital_gain_or_loss` | `money` | Art. 33.5 |
| Pérdida patrimonial pendiente de integrar (con signo negativo) | `deferred_capital_loss` | `money` | Art. 33.5.e, f y g, último párr. |

#### Notas para el Integrador

- `taxpayer_age` ya lo usa `Minimo_personal.TaxpayerPersonalAllowance` y no figura en la tabla de `docs/GLOSSARY.md`: conviene añadirlo una sola vez con el significado "edad cumplida en la fecha que fije el precepto" (art. 61.3.ª LIRPF para los mínimos; fecha de la transmisión para el art. 33.4.b).
- `capital_gain_or_loss` aparece como entrada en `Over65PrimaryResidenceExemption` y en `WashSaleLossBlock` y como salida de `CapitalGainOrLoss`: es el mismo término del art. 34 y debe tener una única fila de glosario.
- `asset_kind` es un nombre genérico. Si otro ticket de la tanda propone un identificador distinto para la misma idea (p. ej. en `Capital_gains_exemptions`), unificar en `CapitalAssetKind` para no duplicar tipos.
- No se reutiliza `Fiscal_types.DisabilityLevel`: mide el grado de discapacidad de los arts. 60 y ss. LIRPF, no la situación de dependencia de la Ley 39/2006 que cita el art. 33.4.b.


### Capital_gains_exemptions (W1-09) — `src/lirpf/2026/capital_gains_exemptions.catala_en.md`

Módulo `Capital_gains_exemptions` (arts. 38 y 39 y DT 9.ª LIRPF; arts. 41 y 42 RIRPF). Formato de `docs/GLOSSARY.md`: término BOE | identificador Catala | tipo / artículo.

#### Scopes y enumeración

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Ganancias excluidas de gravamen por reinversión en vivienda habitual | `PrimaryResidenceReinvestment` | 38.1 LIRPF, 41 y 41 bis RIRPF |
| Ganancias excluidas de gravamen por reinversión en entidades de nueva o reciente creación | `StartupReinvestmentExemption` | 38.2 LIRPF, 41.2 y 41.3 RIRPF |
| Ganancias excluidas de gravamen por reinversión en renta vitalicia | `Over65AnnuityReinvestment` | 38.3 LIRPF, 42 RIRPF |
| Coeficientes de abatimiento de elementos adquiridos antes del 31-12-1994 | `AbatementCoefficientsDT9` | DT 9.ª LIRPF |
| Ganancia patrimonial no justificada | `UnjustifiedCapitalGain` | 39 LIRPF |
| Naturaleza del elemento patrimonial transmitido a efectos de la DT 9.ª | `DT9AssetType` | `enumeration`: `RealEstate` (bienes inmuebles, 1.º), `ListedShares` (acciones admitidas a negociación, 2.º), `OtherAssets` (restantes, 3.º) — DT 9.ª, regla 1.ª, letra c) |

#### Campos

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Valor de transmisión | `transmission_value` | 38.1, 38.2 y 38.3 LIRPF; DT 9.ª letra b) |
| Importe total obtenido por la transmisión | `total_amount_obtained` | 38.1 y 38.2 LIRPF; 41.1 y 42.4 RIRPF |
| Ganancia patrimonial obtenida | `capital_gain` | 38 LIRPF |
| Ganancia patrimonial excluida de gravamen | `exempt_capital_gain` | 38.1, 38.2 y 38.3 LIRPF |
| Importe reinvertido | `reinvested_amount` | 38.1, 38.2 y 38.3 LIRPF |
| Utilización de financiación ajena para adquirir la vivienda transmitida | `third_party_financing_used` | 41.1 RIRPF |
| Principal del préstamo pendiente de amortizar | `outstanding_loan_principal` | 41.1 RIRPF |
| La nueva vivienda constituye vivienda habitual | `new_home_is_primary_residence` | 41 bis RIRPF |
| Reinversión en el plazo de dos años | `reinvestment_within_two_years` | 41.3 RIRPF |
| Reinversión en el plazo de un año | `reinvestment_within_one_year` | 41.3 RIRPF |
| Condiciones reglamentarias de la exención cumplidas | `legal_conditions_met` | 41.5 RIRPF |
| Adquisición de valores homogéneos | `homogeneous_securities_acquired` | 38.2.a LIRPF |
| Ganancia imputable a los valores homogéneos que permanecen en el patrimonio | `retained_homogeneous_securities_capital_gain` | 38.2.a LIRPF |
| Ganancia excluible de gravamen | `eligible_capital_gain` | 38.2.a LIRPF |
| Transmisión a cónyuge, pariente hasta el segundo grado o entidad vinculada | `transmitted_to_related_party` | 38.2.b LIRPF |
| Edad del contribuyente a la fecha de transmisión | `taxpayer_age` | 38.3 LIRPF, 42.1 RIRPF (ya usado por `Minimo_personal`) |
| Importe de las reinversiones anteriores en rentas vitalicias | `previous_reinvested_amount` | 42.4 RIRPF |
| Cantidad máxima total destinable a rentas vitalicias | `maximum_reinvestment_amount` | 38.3 LIRPF, 42.4 RIRPF |
| Importe disponible para la reinversión en renta vitalicia | `available_reinvestment_amount` | 42.4 RIRPF |
| Importe reinvertido que computa a efectos de la exención | `eligible_reinvested_amount` | 42.4 RIRPF |
| Requisitos del contrato de renta vitalicia cumplidos | `annuity_conditions_met` | 42.2 y 42.3 RIRPF |
| Anticipación de los derechos económicos de la renta vitalicia | `annuity_rights_advanced` | 38.3 LIRPF, 42.5 RIRPF |
| Ganancia patrimonial generada con anterioridad a 20 de enero de 2006 | `pre_2006_gain` | DT 9.ª, regla 1.ª, letra a) |
| Valor de transmisión de los elementos transmitidos desde el 1 de enero de 2015 | `previous_transmissions_value_from_2015` | DT 9.ª, regla 1.ª, letra b) |
| Suma del valor de transmisión y de la cuantía de la letra b) | `accumulated_transmission_value` | DT 9.ª, regla 1.ª, letras c) a e) |
| Años de permanencia anteriores al 31 de diciembre de 1996 (redondeados por exceso) | `years_of_prior_holding` | DT 9.ª, regla 1.ª, letra a) |
| Parte del valor de transmisión que no supera el límite de 400.000 euros | `protected_transmission_value` | DT 9.ª, regla 1.ª, letras c) a e) |
| Porcentaje de reducción aplicable por cada año que exceda de dos | `annual_abatement_percentage` | DT 9.ª, regla 1.ª, letra c) |
| Años de permanencia que determinan la no sujeción | `full_abatement_holding_years` | DT 9.ª, regla 1.ª, letra c), párrafo final |
| Porcentaje de abatimiento aplicable | `applied_abatement_percentage` | DT 9.ª, regla 1.ª, letra c) |
| Importe de la reducción por abatimiento | `abatement_amount` | DT 9.ª, regla 1.ª, letras c) a e) |
| Parte sujeta de la ganancia anterior a 2006 | `taxable_pre_2006_gain` | DT 9.ª, regla 1.ª |
| Valor de los bienes o derechos no justificados | `assets_or_rights_value` | 39 LIRPF |
| Deudas inexistentes incluidas en una declaración o registro | `nonexistent_liabilities_amount` | 39 LIRPF |
| Titularidad probada desde fecha anterior al período de prescripción | `title_proven_before_prescription_period` | 39 LIRPF |
| Ganancia patrimonial no justificada | `unjustified_capital_gain` | 39 LIRPF |

#### Notas de integración para el Integrador

1. **Nombres compartidos con otros tickets.** `capital_gain`, `transmission_value`, `total_amount_obtained` y `reinvested_amount` son candidatos naturales también en W1-08 (`Capital_gains_rules`), W1-16 (`StartupInvestmentDeduction`) y W1-07. Conviene fijar una sola fila para cada uno al fusionar, con estos mismos identificadores.
2. **`taxable_pre_2006_gain`** es la parte de la ganancia anterior a 2006 que sigue sujeta; su integración en la base del ahorro la decide `Tax_bases_integration` (W1-13), no este módulo.
3. **`unjustified_capital_gain`** (art. 39 LIRPF) se integra en la base liquidable general del período en que se descubre, no en la base del ahorro: dato para W1-13.
4. **`taxpayer_age`** ya existe en el repo como entrada de `Minimo_personal`. Se propone formalizarlo en el glosario como edad a la fecha de devengo calculada por `Fiscal_types.CompletedAge`.
5. **Lectura de «mayores de 65 años».** El módulo exige edad estrictamente superior a 65 (art. 38.3 LIRPF y 42.1 RIRPF, literal). Si el proyecto adopta el criterio de la AEAT (65 años cumplidos), el cambio es una comparación en `Over65AnnuityReinvestment`; debe quedar decidido antes de la integración con `Minimo_personal`, que usa `taxpayer_age > 65` para el art. 57.2.


### Imputed_income (W1-10) — `src/lirpf/2026/imputed_income.catala_en.md`

Formato de `docs/GLOSSARY.md`. Todos los identificadores están en inglés y no repiten ninguno de los ya existentes.

#### Scopes

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Renta imputada por bienes inmuebles | `ImputedRealEstateIncome` | Art. 85 |
| Régimen de atribución de rentas | `IncomeAttributionRegime` | Arts. 86 a 90 |
| Transparencia fiscal internacional y derechos de imagen | `ImageRightsAndCFC` | Arts. 91 y 92 |

`IncomeAttributionRegime` es un *scope* adicional al mínimo exigido por el ticket: los arts. 86 a 90 forman parte de los artículos asignados y no tienen cabida en `ImputedRealEstateIncome` ni en `ImageRightsAndCFC`.

#### Artículo 85. Imputación de rentas inmobiliarias

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| inmueble urbano | `is_urban_estate` | 85.1 |
| inmueble rústico con construcciones no indispensables para explotaciones agrícolas, ganaderas o forestales | `is_rustic_estate_with_non_essential_constructions` | 85.1 |
| afecto a actividades económicas | `affected_to_economic_activity` | 85.1 |
| generador de rendimientos del capital | `generates_capital_income` | 85.1 |
| vivienda habitual | `is_habitual_dwelling` | 85.1 |
| suelo no edificado | `is_non_built_land` | 85.1 |
| inmueble en construcción o no susceptible de uso por razones urbanísticas | `under_construction_or_not_susceptible_of_use` | 85.1 |
| valor catastral | `cadastral_value` | 85.1 |
| valor catastral notificado al titular | `cadastral_value_notified` | 85.1 |
| valor comprobado por la Administración a efectos de otros tributos | `value_verified_by_administration` | 85.1 |
| precio, contraprestación o valor de la adquisición | `acquisition_or_consideration_value` | 85.1 |
| períodos impositivos transcurridos desde la entrada en vigor del procedimiento de valoración colectiva | `periods_since_collective_valuation_in_force` | 85.1 |
| número de días que corresponda en cada período impositivo | `imputed_days` | 85.1 |
| días del período impositivo | `tax_period_days` | 85.1 |
| derecho de aprovechamiento por turno de bienes inmuebles | `is_shared_use_right` | 85.3 |
| duración anual del período de aprovechamiento, en días | `shared_use_right_annual_days` | 85.3 |
| precio de adquisición del derecho de aprovechamiento | `shared_use_right_acquisition_price` | 85.3 |
| renta inmobiliaria imputada | `imputed_real_estate_income` | 85.1 |

Internos: `reference_cadastral_value`, `cadastral_value_missing`, `collective_valuation_in_force`, `imputable_estate`, `non_imputable_estate`, `shared_use_right_within_two_weeks`, `imputation_base`, `imputation_rate`, `imputation_days`, `day_share`.

#### Artículos 86 a 90. Régimen de atribución de rentas

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| entidad en régimen de atribución de rentas | `is_income_attribution_entity` | 86, 87.1 |
| sociedad agraria de transformación | `is_agrarian_transformation_company` | 87.2 |
| renta total de la entidad | `entity_total_income` | 89, 90.3 |
| número de socios, herederos, comuneros o partícipes | `members_count` | 89.3 |
| pactos aplicables que constan a la Administración tributaria en forma fehaciente | `attribution_pacts_recorded` | 89.3 |
| parte atribuible según los pactos aplicables | `pact_attribution_share` | 89.3 |
| retención o ingreso a cuenta soportado por la entidad | `withholding_on_entity_income` | 89.2 |
| convenio para evitar la doble imposición con cláusula de intercambio de información | `country_has_convention_with_information_exchange_clause` | 89.1, regla 3.ª |
| rentas positivas de fuente extranjera del mismo país y fuente | `foreign_positive_income` | 89.1, regla 3.ª |
| rentas negativas de fuente extranjera del mismo país y fuente | `foreign_negative_income` | 89.1, regla 3.ª |
| actividad económica de la entidad | `exercises_economic_activity` | 90.5 |
| aplicación del régimen de atribución de rentas | `income_attribution_applies` | 86, 87.2 |
| parte de renta atribuible | `attribution_share` | 89.3 |
| renta atribuible a cada socio, heredero, comunero o partícipe | `attributed_income` | 86, 89.3 |
| retención deducible en la imposición personal del socio | `member_withholding_share` | 89.2 |
| renta computable de fuente extranjera | `computable_foreign_income` | 89.1, regla 3.ª |
| declaración informativa de las entidades en régimen de atribución de rentas | `information_return_required` | 90.1, 90.5 |

Internos: `equal_attribution_share`, `equal_attribution_required`, `regime_not_applicable`, `foreign_negative_income_limit_applies`, `information_return_exempted`.

#### Artículos 91 y 92. Transparencia fiscal internacional y derechos de imagen

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| participación en el capital, fondos propios, resultados o derechos de voto | `entity_participation` | 91.1 a) |
| importe satisfecho por la entidad no residente por gravamen análogo al Impuesto sobre Sociedades | `taxes_paid_by_non_resident_entity` | 91.1 b) |
| gravamen que hubiera correspondido de acuerdo con las normas del Impuesto sobre Sociedades | `taxes_due_under_corporate_tax_rules` | 91.1 b) |
| renta total de la entidad no residente | `non_resident_entity_total_income` | 91.2, 91.7 |
| organización de medios materiales y personales | `entity_has_material_and_personal_means` | 91.2 |
| medios del grupo o motivos económicos válidos acreditados | `accredited_group_means_or_valid_economic_motives` | 91.2 |
| renta positiva de las fuentes del apartado 3 | `positive_income_from_sources_art_91_3` | 91.3 |
| renta positiva de la letra i) del apartado 3 | `positive_income_from_source_art_91_3_i` | 91.3 i), 91.4 |
| participación en los resultados | `participation_in_results` | 91.5 |
| entidad residente en otro Estado miembro de la Unión Europea o del Espacio Económico Europeo con actividad económica acreditada o institución de inversión colectiva | `eu_or_eea_entity_with_accredited_activity_or_iic` | 91.14 |
| renta imputable por transparencia fiscal internacional | `cfc_imputed_income` | 91 |
| cesión, consentimiento o autorización de la explotación de la imagen | `image_rights_ceded_or_authorised` | 92.1 a) |
| relación laboral con la persona o entidad | `employment_relationship_with_paying_entity` | 92.1 b) |
| cesión obtenida por la empleadora o entidad vinculada mediante actos concertados | `image_rights_obtained_by_employer_or_related_entity` | 92.1 c) |
| rendimientos del trabajo obtenidos en virtud de la relación laboral | `employment_income_from_paying_entity` | 92.2 |
| total contraprestación a cargo de la persona o entidad | `image_rights_consideration_paid_by_entity` | 92.2, 92.3 |
| ingreso a cuenta de las contraprestaciones | `image_rights_payment_on_account` | 92.3, 92.8 |
| contraprestación obtenida por la persona física por la cesión | `image_rights_consideration_obtained_by_taxpayer` | 92.3 |
| contraprestación obtenida en un período impositivo en el que la persona física es contribuyente | `image_rights_consideration_obtained_while_taxpayer` | 92.3 |
| cantidad a imputar por la cesión de derechos de imagen | `image_rights_imputed_income` | 92.3 |

Internos: `cfc_shareholding_condition_met`, `cfc_taxation_condition_met`, `cfc_imputation_applies`, `cfc_imputation_not_applicable`, `cfc_total_income_imputation`, `cfc_de_minimis_not_exceeded`, `cfc_imputable_base`, `image_rights_conditions_met`, `image_rights_conditions_not_met`, `image_rights_employment_income_threshold_met`, `deductible_image_rights_consideration`.


### Minimo_personal (W1-11) — `src/lirpf/2026/minimo_personal.catala_en.md`

Identificadores nuevos que introduce `src/lirpf/2026/minimo_personal.catala_en.md` y que no están en `docs/GLOSSARY.md`. Todos en inglés y en el estilo del glosario; se proponen para que el Planner los incorpore antes de la integración de la tanda.

Los identificadores `taxpayer_personal_allowance`, `descendants_allowance`, `ascendants_allowance`, `disability_allowance`, `requires_assistance_or_reduced_mobility`, `DisabilityLevel`, `CompletedAge`, `accrual_date` y `period_start` ya figuran en `docs/GLOSSARY.md` y se han usado con el nombre que allí consta.

#### Scopes

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Mínimo personal y familiar (suma de los cuatro mínimos, con la modulación autonómica) | `TotalPersonalAndFamilyAllowance` | Art. 56.3 |
| Cómputo de los descendientes que generan derecho al mínimo (condiciones y exclusión del art. 61.2.ª) | `AllowanceGeneratingDescendants` | Arts. 58.1 y 61.2.ª |
| Cómputo de los ascendientes que generan derecho al mínimo (condiciones, art. 61.5.ª y exclusión del art. 61.2.ª) | `AllowanceGeneratingAscendants` | Arts. 59.1, 61.2.ª y 61.5.ª |

#### Estructuras

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Descendiente (hijo o persona asimilada por tutela o acogimiento) | `Descendant` | Arts. 58.1 y 60.2 |
| Ascendiente | `Ascendant` | Arts. 59.1 y 60.2 |

#### Campos de `Descendant`

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Fecha de nacimiento del descendiente | `descendant_birth_date` | Arts. 58.1 y 61.3.ª |
| Grado de discapacidad acreditado por el descendiente | `disability_level` | Arts. 58.1, 60.2 y 60.3 |
| Ayuda de terceras personas o movilidad reducida del descendiente | `requires_assistance_or_reduced_mobility` | Art. 60.2 |
| Convivencia del descendiente con el contribuyente | `lives_with_taxpayer` | Art. 58.1 |
| Rentas anuales del descendiente, excluidas las exentas | `non_exempt_annual_income` | Art. 58.1 |
| Presentación de declaración por el Impuesto por el descendiente | `files_declaration` | Art. 61.2.ª |
| Rentas de la declaración del descendiente | `declaration_income` | Art. 61.2.ª |
| Período impositivo con derecho al aumento por adopción o acogimiento | `adoption_or_foster_care_increase_period` | Art. 58.2, párrafo 2 |
| Fecha de fallecimiento del descendiente dentro del período impositivo | `death_date` | Art. 61.4.ª |

#### Campos de `Ascendant`

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Fecha de nacimiento del ascendiente | `ascendant_birth_date` | Arts. 59.1 y 61.3.ª |
| Grado de discapacidad acreditado por el ascendiente | `disability_level` | Arts. 59.1, 60.2 y 60.3 |
| Ayuda de terceras personas o movilidad reducida del ascendiente | `requires_assistance_or_reduced_mobility` | Art. 60.2 |
| Rentas anuales del ascendiente, excluidas las exentas | `non_exempt_annual_income` | Art. 59.1 |
| Presentación de declaración por el Impuesto por el ascendiente | `files_declaration` | Art. 61.2.ª |
| Rentas de la declaración del ascendiente | `declaration_income` | Art. 61.2.ª |
| Período de convivencia del ascendiente con el contribuyente | `cohabitation_period` | Arts. 59.1 y 61.5.ª |
| Fecha de fallecimiento del ascendiente dentro del período impositivo | `death_date` | Arts. 61.4.ª y 61.5.ª |

#### Entradas, salidas y variables

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Fecha de nacimiento del contribuyente | `taxpayer_birth_date` | Arts. 57 y 61.3.ª |
| Número de contribuyentes con derecho al mismo mínimo (prorrateo por partes iguales) | `taxpayers_sharing_minimum` | Art. 61.1.ª |
| Importe aprobado por la Comunidad Autónoma que incrementa o disminuye el mínimo | `regional_allowance_adjustment` | Art. 56.3 |
| Mínimo personal y familiar antes de la modulación autonómica | `state_personal_and_family_allowance` | Art. 56.3 |
| Mínimo personal y familiar con la modulación autonómica | `total_personal_and_family_allowance` | Art. 56.3 |
| Descendientes que generan derecho al mínimo | `allowance_generating_descendants` | Arts. 58.1 y 61.2.ª |
| Ascendientes que generan derecho al mínimo | `allowance_generating_ascendants` | Arts. 59.1, 61.2.ª y 61.5.ª |
| Grado de discapacidad del contribuyente | `contributor_disability_level` | Arts. 60.1 y 60.3 |
| Ayuda de terceras personas o movilidad reducida del contribuyente | `contributor_requires_assistance_or_reduced_mobility` | Art. 60.1 |
| Mínimo por discapacidad del contribuyente | `contributor_disability_allowance` | Art. 60.1 |
| Mínimo por discapacidad de los descendientes | `descendants_disability_allowance` | Art. 60.2 |
| Mínimo por discapacidad de los ascendientes | `ascendants_disability_allowance` | Art. 60.2 |

#### Términos del BOE que no se modelan en este ticket

| Término BOE | Motivo |
| :--- | :--- |
| «El mínimo personal y familiar formará parte de la base liquidable general / del ahorro» | Art. 56.2: depende de `general_taxable_base` y `savings_taxable_base`, que son de otros tickets de la Oleada 1. |
| «distinto grado de parentesco con el ascendiente o descendiente» | Art. 61.1.ª, párrafo 2: exige un modelo de parentescos que no es de este módulo. |
| «pensionistas de la Seguridad Social con incapacidad permanente total, absoluta o gran invalidez» | Art. 60.3, párrafo 2: supuestos de acreditación del grado, no un importe distinto; se representan con `disability_level`. |


### Joint_filing (W1-12) — `src/lirpf/2026/joint_filing.catala_en.md`

Filas nuevas en el formato de `docs/GLOSSARY.md`. Ningún identificador reutiliza ni redefine un tipo de `Fiscal_types`; `FilingMode` (`Individual` / `Joint`) se toma prestado de allí.

#### Scopes

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Personas que forman parte de una modalidad de unidad familiar y pueden optar por la tributación conjunta | `FamilyUnitEligibility` | Arts. 82 y 83 |
| Reducción de la base imponible en la tributación conjunta | `JointFilingReduction` | Art. 84.2.3.º y 4.º |

#### Tipos

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Modalidad de unidad familiar | `FamilyUnitModality` | Art. 82.1 |
| Primera modalidad de unidad familiar: la integrada por los cónyuges no separados legalmente | `SpousesModality` (constructor de `FamilyUnitModality`) | Art. 82.1.1.ª |
| Segunda modalidad de unidad familiar: la formada por el padre o la madre y todos los hijos | `ParentAndChildrenModality` (constructor de `FamilyUnitModality`) | Art. 82.1.2.ª |
| No forma parte de ninguna modalidad de unidad familiar | `NotInFamilyUnit` (constructor de `FamilyUnitModality`) | Arts. 82.1 y 83.1 |
| Hijo que puede integrar la unidad familiar | `FamilyUnitChild` | Arts. 82.1.1.ª y 82.1.2.ª |
| Hijo menor de edad | `is_minor` (campo de `FamilyUnitChild`) | Art. 82.1.1.ª a) |
| Hijo que, con el consentimiento de los padres, vive independiente de éstos | `lives_independently_with_parental_consent` (campo de `FamilyUnitChild`) | Art. 82.1.1.ª a) |
| Hijo mayor de edad incapacitado judicialmente | `judicially_incapacitated` (campo de `FamilyUnitChild`) | Art. 82.1.1.ª b) |
| Hijo mayor de edad sujeto a patria potestad prorrogada o rehabilitada | `subject_to_prorogued_or_rehabilitated_parental_authority` (campo de `FamilyUnitChild`) | Art. 82.1.1.ª b) |
| Hijo que convive con el contribuyente | `cohabits_with_taxpayer` (campo de `FamilyUnitChild`) | Art. 82.1.2.ª |

#### `FamilyUnitEligibility` — entradas

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Vínculo matrimonial | `marital_bond` | Arts. 82.1.1.ª y 82.1.2.ª |
| Separación legal | `legally_separated` | Arts. 82.1.1.ª y 82.1.2.ª |
| Hijos del contribuyente a 31 de diciembre | `children` | Arts. 82.1 y 82.3 |
| Forma parte de otra unidad familiar al mismo tiempo | `belongs_to_another_family_unit` | Art. 82.2 |
| Todos los miembros de la unidad familiar son contribuyentes por el impuesto | `all_members_are_taxpayers` | Art. 83.1 |
| Opción por la tributación conjunta expresada por el contribuyente | `joint_filing_option_expressed` | Arts. 83.1 y 83.2 |
| Uno de los miembros presenta declaración individual | `some_member_files_individually` | Art. 83.2, párrafo primero |
| Declaración por el impuesto presentada | `declaration_filed` | Art. 83.2, párrafo tercero |
| Opción manifestada expresamente en el plazo de 10 días desde el requerimiento de la Administración tributaria | `option_manifested_within_10_days_of_requirement` | Art. 83.2, párrafo tercero |

#### `FamilyUnitEligibility` — cálculos y salidas

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Hijos que reúnen los requisitos de la regla 1.ª | `children_meeting_rule_1_requirements` | Arts. 82.1.1.ª y 82.1.2.ª |
| Hijos que integran la segunda modalidad (requisitos de la regla 1.ª y convivencia) | `children_of_parent_and_children_modality` | Art. 82.1.2.ª |
| Primera modalidad disponible para el contribuyente | `spouses_modality_available` | Art. 82.1.1.ª |
| Segunda modalidad disponible para el contribuyente | `parent_and_children_modality_available` | Art. 82.1.2.ª |
| Nadie puede formar parte de dos unidades familiares al mismo tiempo | `single_family_unit_membership` | Art. 82.2 |
| Puede optar por la tributación conjunta | `may_file_jointly` | Arts. 82.2, 83.1 y 83.2 |
| Modalidad de tributación resultante (individual o conjunta) | `filing_mode` | Arts. 83.1 y 83.2 |

#### `JointFilingReduction` — entradas, cálculos y salidas

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Reducción de la base imponible por tributación conjunta | `joint_filing_reduction` | Art. 84.2.3.º y 4.º |
| Importe de la reducción aplicado a la base imponible general | `reduction_applied_to_general_base` | Art. 84.2.3.º y 4.º |
| Remanente de la reducción tras minorar la base imponible general | `reduction_remaining` | Art. 84.2.3.º y 4.º |
| Importe del remanente aplicado a la base imponible del ahorro | `reduction_applied_to_savings_base` | Art. 84.2.3.º y 4.º |
| Base imponible general una vez aplicada la reducción por tributación conjunta | `general_tax_base_after_joint_filing_reduction` | Art. 84.2.3.º y 4.º |
| Base imponible del ahorro una vez aplicada la reducción por tributación conjunta | `savings_tax_base_after_joint_filing_reduction` | Art. 84.2.3.º y 4.º |
| Convive con el padre o la madre de alguno de los hijos que forman parte de su unidad familiar | `lives_with_parent_of_a_member_child` | Art. 84.2.4.º, párrafo final |

#### Notas para el Integrador

1. `general_tax_base` y `savings_tax_base` son entradas de `JointFilingReduction` con los nombres ya fijados en `docs/GLOSSARY.md` (arts. 48 y 49), no identificadores nuevos.
2. `reduction_remaining` está declarado `internal`: solo alimenta el reparto entre las dos bases y no se consume fuera del *scope*.
3. `filing_mode` es un campo de salida, no un tipo: el tipo es `Fiscal_types.FilingMode` (`Individual` / `Joint`), que ya existe y no se redefine.
