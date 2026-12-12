# W5-ISD-MD — Impuesto sobre Sucesiones y Donaciones, capa de la Comunidad de Madrid (Oleada 5B)

Filas nuevas que introduce la capa madrileña del ISD de donaciones, en el formato de
`docs/GLOSSARY.md` (término BOE | identificador Catala | artículo). Los nombres de los cinco
`scope`, de sus entradas, internos y salidas son los de la `catala-metadata` congelada por el
Planner en `docs/wave5_backlog/isd_donaciones_madrid.json` (huella
`0751b3fdd1d6c9f6ca477403e15c2350700c6d4cee55325a4cc5d04b41ec562f`); las decisiones de lectura
están en `docs/ADR/021-dudas-planner-isd-madrid.md`.

Los términos de `docs/GLOSSARY.md` y de `docs/glossary_proposals/W5-ISD.md` que se **reutilizan sin
redefinir**: `IsdRelationshipGroup` (los cuatro grupos del art. 20.2.a) del ISD, declarados en
`Isd_state_tariff_and_tax`), `IsdDonationReduction` e `IsdReductionOrigin` (estructura y enumerado
del art. 48.1.a de la Ley 22/2009, declarados en `Isd_donation_reductions`), `ProgressiveScale`,
`ScaleBracket`, `bracket_floor`, `bracket_width`, `applicable_rate` y `scale_gross_tax`
(`Fiscal_math`), `CompletedAge`/`completed_age` (ADR 002) y `preexisting_wealth` (art. 22.3 ISD).

## Tipos nuevos (enumeraciones y estructura)

No hay tipos nuevos. La capa de Madrid solo declara `scope`; reutiliza `IsdRelationshipGroup`,
`Fiscal_math.ScaleBracket` y (en el integrador) `IsdDonationReduction`. Es una decisión deliberada y
no un hueco: `AGENTS.md` §1.3 prohíbe duplicar tipos y los cuatro grupos madrileños son los mismos
cuatro del art. 20.2.a) del ISD (ADR 021 §2 y §8).

## Módulo `Isd_madrid_relationship_assimilation` (art. 26)

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Unión de hecho inscrita en el Registro de Uniones de Hecho o en un registro análogo, asimilada a cónyuge | `registered_de_fact_union_with_donor` | Madrid 26.1 |
| Menor vinculado al transmitente por tutela o acogimiento familiar, asimilado a descendiente o adoptado | `minor_under_guardianship_or_foster_care` | Madrid 26.2 |
| Edad cumplida del donatario a la fecha de la donación | `donee_completed_age` | ISD 20.2.a); Madrid 26.2; ADR 002 |
| Grupo de parentesco que resulta del parentesco acreditado, antes de la asimilación | `relationship_group` | ISD 20.2.a) |
| Grupo de parentesco ya asimilado con el que se aplica el capítulo III madrileño | `assimilated_group` (interno), `effective_relationship_group` | Madrid 26 |
| Asimilación aplicada | `assimilation_applied` | Madrid 26 |

## Módulo `Isd_madrid_cash_donation_reduction` (art. 22 bis)

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Importe de la donación en metálico recibida | `donation_amount` | Madrid 22 bis.Uno; ISD 9.1.b) |
| Donatario colateral de segundo grado por consanguinidad del donante | `donee_is_second_degree_collateral_by_consanguinity` | Madrid 22 bis.Uno |
| Reducciones ya practicadas por donaciones del mismo donante al mismo donatario en los tres años anteriores | `previous_reductions_to_same_donee_amount` | Madrid 22 bis.Uno, párrafo segundo |
| Destino del importe donado a vivienda habitual, acciones del art. 15 o actividad económica, dentro de un año | `donation_destined_to_eligible_purpose_within_one_year` | Madrid 22 bis.Dos |
| Manifestación del destino en el documento de la donación | `destination_manifested_in_donation_deed` | Madrid 22 bis.Tres |
| Formalización en documento público por encima de 10.000 euros | `donation_formalized_in_public_deed` | Madrid 22 bis.Tres |
| Elevación a público posterior al período voluntario de declaración | `public_deed_formalized_after_voluntary_period` | Madrid 22 bis.Tres, párrafo tercero |
| Grupo admisible (I, II o colateral de segundo grado) | `eligible_donee` (interno) | Madrid 22 bis.Uno |
| Requisitos formales cumplidos | `formal_requirements_met` (interno) | Madrid 22 bis.Tres |
| Hueco que deja el límite de 250.000 euros | `reduction_headroom` (interno) | Madrid 22 bis.Uno, párrafo segundo |
| Reducción propia por donaciones en metálico y su aplicabilidad | `cash_donation_reduction`, `cash_donation_reduction_applies` | Madrid 22 bis |

## Módulo `Isd_madrid_inter_vivos_business_reductions` (art. 22.Tres y 22.Cuatro)

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Valor neto de la empresa individual o negocio profesional donado | `business_net_value` | Madrid 22.Tres.3; Ley 19/1991 11 |
| Donatario colateral de cuarto grado por consanguinidad o afinidad | `donee_is_fourth_degree_collateral_by_consanguinity_or_affinity` | Madrid 22.Tres.1.a) y 22.Cuatro.1.a) |
| Ejercicio habitual, personal y directo de la actividad por el donante | `donor_exercised_activity_habitually_personally_and_directly` | Madrid 22.Tres.1.b) |
| Rendimientos de la actividad superiores al 50 % de los del trabajo y de actividades económicas | `donor_activity_income_exceeds_half_of_labour_and_economic_income` | Madrid 22.Tres.1.b); 22.Cuatro.1.c) |
| Incapacidad permanente absoluta o gran invalidez del donante | `donor_permanent_absolute_or_greater_disability` | Madrid 22.Tres.1.b), párrafo segundo |
| Requisitos cumplidos por una persona de la letra a) | `requirements_met_by_person_in_letter_a` | Madrid 22.Tres.1.b), párrafo segundo |
| Mantenimiento de los bienes cinco años con afectación a la actividad | `donee_keeps_assets_and_affectation_five_years` | Madrid 22.Tres.1.c) |
| Contrato laboral con diez años de antigüedad | `donee_has_labour_contract_with_ten_years_seniority` | Madrid 22.Tres.2.a); 22.Cuatro.2.a) |
| Cuatro años ininterrumpidos de funciones de dirección | `donee_exercised_director_functions_four_years` | Madrid 22.Tres.2.b); 22.Cuatro.2.b) |
| Opción del contribuyente por la reducción propia frente al art. 20.6 del ISD | `taxpayer_opted_for_regional_reduction` | Madrid 22.Tres.4 y 22.Cuatro.4 |
| Grupo y requisitos admisibles | `eligible_donee`, `requirements_met` (internos) | Madrid 22.Tres y 22.Cuatro |
| Reducción propia por empresa individual o negocio profesional | `business_reduction`, `business_reduction_applies` | Madrid 22.Tres |
| Valor de las participaciones en la parte afecta a la actividad | `shares_value_affected_to_business_activity` | Madrid 22.Cuatro.3 |
| Participación del donante del 5 % individual o del 20 % con el grupo de parentesco | `donor_participation_at_least_five_percent_or_twenty_percent_with_family_group` | Madrid 22.Cuatro.1.b) |
| Funciones de dirección con retribuciones superiores al 50 % | `donor_or_family_member_exercises_director_functions_with_majority_income` | Madrid 22.Cuatro.1.c) |
| Entidad sin actividad principal de gestión de patrimonio mobiliario o inmobiliario | `entity_main_activity_is_not_asset_management` | Madrid 22.Cuatro.1.d); Ley 19/1991 4.Ocho.Dos.a) |
| Mantenimiento de las participaciones cinco años y del carácter económico de la actividad | `donee_keeps_shares_five_years_and_entity_keeps_economic_activity` | Madrid 22.Cuatro.1.e) |
| Ausencia de actos de disposición que minoren sustancialmente el valor | `no_disposals_reducing_acquired_value_substantially` | Madrid 22.Cuatro.1.e), párrafo segundo |
| Reducción propia por participaciones en entidades | `shareholding_reduction`, `shareholding_reduction_applies` | Madrid 22.Cuatro |

## Módulo `Isd_madrid_tariff_and_coefficient` (arts. 23 y 24)

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Base liquidable a la que se aplica la tarifa madrileña | `taxable_base` | Madrid 23; ISD 20.1 |
| Escala madrileña de dieciséis tramos | `applicable_scale` | Madrid 23 |
| Cuota íntegra | `gross_tax` | Madrid 23; ISD 21.1 |
| Coeficiente multiplicador del patrimonio preexistente | `applicable_coefficient` (interno), `multiplier_coefficient` | Madrid 24.1 |
| Coeficiente inmediato inferior y máximo de su tramo | `lower_coefficient`, `lower_band_maximum` (internos) | Madrid 24.2 |
| Cuota con el coeficiente aplicable y con el inferior | `tax_with_multiplier`, `tax_with_lower_coefficient` (interno) | Madrid 24.1 y 24.2 |
| Reducción del exceso y cuota tributaria | `excess_reduction`, `tax_liability` | Madrid 24.2 |

## Módulo `Isd_madrid_donation_bonification_and_liability` (art. 25.2)

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Cuota tributaria antes de la bonificación | `tax_liability_before_bonification` | Madrid 24; 25.2 |
| Negocio gratuito en metálico o en bienes del art. 12 de la Ley 19/1991 | `transaction_in_cash_or_article_12_assets` | Madrid 25.2.b), párrafo segundo |
| Origen de los fondos justificado y manifestado en el documento | `source_of_funds_justified_and_manifested_in_deed` | Madrid 25.2.b), párrafo segundo |
| Exigencia de documento público para la eficacia de la transmisión | `formalization_in_public_deed_required` | Madrid 25.2.b), párrafo tercero |
| Formalización en documento público por encima de 10.000 euros | `donation_formalized_in_public_deed` | Madrid 25.2.b), párrafo tercero |
| Elevación a público posterior al período voluntario | `public_deed_formalized_after_voluntary_period` | Madrid 25.2.b), párrafo cuarto |
| Parte de la cuota que proporcionalmente corresponde a los bienes declarados | `proportion_of_assets_declared_in_self_assessment` | Madrid 25.2.b), párrafo segundo |
| Bonificación del 100 % por base imponible no superior a 1.000 euros | `eligible_under_small_amount_rule`, `self_assessment_exempt_under_small_amount_rule` (internos), `self_assessment_exempt` | Madrid 25.2.a) |
| Tipo de bonificación por grupo (99 %, 50 % o ninguna) | `group_bonification_rate` (interno) | Madrid 25.2.b) |
| Tipo de bonificación aplicable y factor con la proporción | `bonification_rate`, `bonification_factor` (interno) | Madrid 25.2 |
| Bonificación de la cuota y su importe | `bonification_amount` | Madrid 25.2 |
| Cuota tributaria de la donación en Madrid | `tax_liability` | Madrid 24 y 25.2; Ley 22/2009 48 |

## Términos del BOE que no se modelan en esta capa

| Término BOE | Motivo |
| :--- | :--- |
| Reducciones «mortis causa» del art. 21 y de los apartados Uno y Dos del art. 22 del texto madrileño | Fuera del alcance de la Oleada 5B, que solo modela la donación (ADR 021 §1). |
| Bonificación del 99 % y del 50 % del art. 25.1 (mortis causa y seguros acumulados) | No es una adquisición *inter vivos* (ADR 021 §1). |
| Art. 22.Cinco y art. 22 bis.Cuatro (declaración del incumplimiento e intereses de demora) | Deberes formales y recargos, no importes del tributo. |
| Coeficiente de los seguros sobre la vida (art. 24.3) y de las sucesiones sin causahabientes conocidos (art. 24.4) | No son de donaciones. |
| Art. 48 del texto madrileño (obligaciones formales de los Notarios) | Obligación de suministro de información, sin importe del tributo. |
| Disposición transitoria primera (permanencia de cinco años del art. 21.3) | Es «mortis causa» y cita una numeración del art. 21 que no existe en el texto vigente. |
| Requisitos de la Ley 11/2001 de uniones de hecho, del art. 11 y del art. 4.Ocho de la Ley 19/1991 y de la disposición adicional vigésima tercera de la Ley 35/2006 | Normas no fijadas en `sources/MANIFEST.json`: entran como hechos acreditados o importes del llamador (ADR 021 §10). |
| Art. 30 del ISD (acumulación de donaciones en tres años) | Exige el histórico de autoliquidaciones: entra como importe del llamador. |
