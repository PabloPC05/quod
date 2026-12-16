# W5-ISD — Impuesto sobre Sucesiones y Donaciones, solo donaciones (Oleada 5B)

Filas nuevas que introduce la Oleada 5B, en el formato de `docs/GLOSSARY.md` (término BOE |
identificador Catala | artículo). Los nombres de los once `scope`, de sus entradas, internos y salidas
son los de la `catala-metadata` congelada por el Planner en `docs/wave5_backlog/isd_donaciones.json`
(huella `97dba0f7963e978285513dcc421084ed964e98ad4b3a570e542169cd7a58e89b` de la recongelación del
ADR 024); las decisiones de lectura están en `docs/ADR/012-dudas-planner-isd-donaciones.md` y
`docs/ADR/024-dudas-oracle-isd-donaciones.md`.

Los términos de `docs/GLOSSARY.md` que se **reutilizan sin redefinir**: `TaxPeriod` y su
`accrual_date` (arts. 12 y 13 LIRPF, usados como fecha de devengo de la donación),
`CompletedAge`/`completed_age` (arts. 61.3.ª LIRPF y ADR 002, para las edades del donante y del
donatario), `ProgressiveScale`/`ScaleBracket`/`bracket_floor`/`bracket_width`/`applicable_rate`/
`scale_gross_tax` (escala por tramos de `Fiscal_math`), `DisabilityLevel` y `net_tax_liability`
(cuota líquida, que en el ISD solo aparecería con las deducciones del art. 23, fuera de alcance).

## Tipos nuevos (enumeraciones y estructura)

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Naturaleza de la entrega: donación, donación remuneratoria, entrega gratuita que no es donación, pago de deuda exigible, transmisión onerosa, título sucesorio o seguro | `IsdTransferNature` | `enumeration` (`LucrativeInterVivos`, `RemuneratoryInterVivos`, `OtherGratuitousInterVivos`, `PayableServicePayment`, `OnerousTransmission`, `SuccessionOrLifeInsurance`) | CC 618 y 619; ISD 3.1.a) a 3.1.c) |
| Grupo de parentesco del contribuyente (grupos I a IV) | `IsdRelationshipGroup` | `enumeration` (`GroupI`, `GroupII`, `GroupIII`, `GroupIV`) | ISD 20.2 y 22.1; Galicia 6.dos y 9 |
| Sujeto pasivo de la donación: donatario o favorecido, descendiente menor de la presunción del art. 4.2, no sujeción del adquirente persona jurídica y clase de adquirente que el texto no resuelve | `IsdDonationTaxpayerKind` | `enumeration` (`DoneeOrFavouredParty`, `MinorDescendantUnderArticle4Two`, `LegalEntityNotSubjectArticle3Two`, `AcquirerNatureIndeterminate`) | ISD 3.2, 4.2 y 5.b); Reglamento RD 1629/1991 arts. 1.1 y 1.2; LGT 35.4 |
| Origen de una reducción de la base liquidable: estatal, propia de la Comunidad o mejora de una estatal | `IsdReductionOrigin` | `enumeration` (`State`, `RegionalOwn`, `RegionalImprovementOfStateReduction`) | ISD 20.1; Ley 22/2009 48.1.a) |
| Reducción de la base liquidable de la donación, con su importe, su origen y la reducción estatal que sustituye | `IsdDonationReduction` | `structure` (`reduction_amount`, `reduction_origin`, `replaced_state_reduction_amount`) | ISD 20.1 y 20.6; Ley 22/2009 48.1.a) |

## Entradas, salidas y variables (capa estatal)

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Acto de liberalidad acreditado | `liberality_proven` | CC 618 |
| Aceptación del donatario acreditada | `donee_acceptance_proven` | CC 618, 622 y 623 |
| Méritos o servicios prestados al donante | `merit_or_service_rendered_to_donor` | CC 619 |
| Los servicios prestados constituyen deuda exigible | `service_constitutes_payable_debt` | CC 619 |
| Gravamen impuesto al donatario inferior al valor de lo donado | `donee_bears_charge_below_value` | CC 619 |
| Contraprestación onerosa de la adquisición | `onerous_consideration_paid` | ISD 3.1.b) |
| Título sucesorio o seguro sobre la vida | `title_is_succession_or_life_insurance` | ISD 3.1.a) y 3.1.c) |
| Bienes o derechos cubiertos por la exención del art. 4.8 de la Ley 19/1991 | `assets_covered_by_wealth_tax_business_exemption` | ISD 20.6; Galicia 8.Cuatro.d) |
| Bienes cubiertos por la protección del Patrimonio Histórico | `assets_covered_by_historical_heritage_protection` | ISD 20.7; Ley 19/1991 4.1 a 4.3 |
| Adquirente persona jurídica | `recipient_is_legal_person` | ISD 3.2 |
| Disminución de patrimonio que resulta de los registros o datos de la Administración | `wealth_decrease_recorded_by_administration` | ISD 4.1 |
| Incremento patrimonial del cónyuge, descendientes, herederos o legatarios dentro del plazo de prescripción | `related_party_wealth_increase_within_prescription` | ISD 4.1 y 25 |
| Adquisición onerosa del ascendiente como representante del descendiente menor | `onerous_acquisition_by_ascendant_as_minor_representative` | ISD 4.2 |
| Prueba de la previa existencia de bienes o medios suficientes del menor y de su aplicación | `minor_had_sufficient_prior_means_and_applied_them` | ISD 4.2 |
| Puesta en conocimiento de la presunción antes de girar la liquidación | `presumption_communicated_before_liquidation` | ISD 4.3 |
| Valor de los bienes o derechos transmitidos | `transferred_assets_and_rights_value` | ISD 4.2 |
| Contribuyente de la donación | `taxpayer_kind`, `obligation_to_pay_tax` (`optional of boolean`: `Absent` cuando el texto no resuelve el perceptor) | ISD 5; ADR 061 §1.3 |
| Presunción de transmisión lucrativa y su base | `presumption_of_lucrative_transmission`, `presumed_taxable_base`, `presumption_duly_communicated` | ISD 4 |
| Valor de mercado de los bienes y derechos | `market_value` | ISD 9.2 |
| Valor declarado por los interesados | `declared_value` | ISD 9.2 y 9.3 |
| Valor de referencia del catastro inmobiliario | `cadastral_reference_value` | ISD 9.3 |
| Valor de los bienes y derechos adquiridos | `asset_value` | ISD 9.1.b) y 9.2 |
| Cargas que reúnen los requisitos del art. 12 | `charges_amount`, `charges_meet_article_12_requirements`, `deductible_charges` | ISD 16 y 12 |
| Deudas garantizadas con derechos reales sobre los bienes donados y asumidas fehacientemente | `debts_amount`, `debts_secured_by_real_rights_on_donated_assets`, `donee_feasibly_assumed_debt_payment`, `deductible_debts` | ISD 17 |
| Importe de la deuda no deducible que da derecho a devolución | `non_deductible_debt_amount` | ISD 17, párrafo segundo |
| Base imponible de la donación | `taxable_base` | ISD 9.1.b) |
| Valor de adquisición de la empresa, negocio o participaciones donadas | `donated_business_acquisition_value` | ISD 20.6; Galicia 8.Cuatro |
| Edad del donante a la fecha de la donación | `donor_completed_age` | ISD 20.6.a); Galicia 8.Cuatro.a), 8.Cinco.a); ADR 002 |
| Incapacidad permanente absoluta o gran invalidez del donante | `donor_permanent_absolute_or_greater_disability` | ISD 20.6.a); Galicia 8.Cuatro.a) y 8.Cinco.a) |
| Cese del donante en funciones de dirección y en sus remuneraciones | `donor_ceased_director_functions_and_remuneration` | ISD 20.6.b) |
| Mantenimiento de lo adquirido y del derecho a la exención durante diez años | `donee_keeps_assets_and_wealth_tax_exemption` | ISD 20.6.c) y 20.7 |
| Cónyuge, descendientes o adoptados como donatarios | `donee_relationship_within_allowed_degrees` | ISD 20.7; Galicia 8.Cuatro.e), 8.Cinco.c), 8.Nueve.a) |
| Valor de los bienes culturales donados | `donated_cultural_assets_value` | ISD 20.7 |
| Reducción estatal por empresa familiar donada y reducción por bienes culturales | `family_business_reduction`, `family_business_reduction_applies`, `historical_heritage_reduction`, `historical_heritage_reduction_applies` | ISD 20.6 y 20.7 |
| Reducciones autonómicas de la donación reguladas y aplicables | `regional_reductions_regulated`, `regional_regulation_applicable`, `regional_reductions_apply` | ISD 20.5 y 20.1; Ley 22/2009 48 |
| Base imponible antes de las reducciones | `taxable_base_before_reductions` | ISD 20.1 |
| Base liquidable una vez aplicadas las reducciones estatales | `taxable_base_after_state_reductions` | ISD 20.1 |
| Reducciones del Estado y de la Comunidad aplicables | `state_reductions`, `regional_reductions` | ISD 20.1; Ley 22/2009 48.1.a) |
| Escala de la tarifa del impuesto | `state_scale`, `applicable_scale`, `state_tariff_applies` | ISD 21; Galicia 9 |
| Escala aprobada por la Comunidad Autónoma | `regional_scale_approved` | ISD 21.1 y 21.2 |
| Obligación real de contribuir y bienes inmuebles situados en el extranjero | `real_obligation_to_contribute`, `real_estate_located_abroad`, `taxpayer_or_donor_not_resident` | ISD 21.3 y 22.4 |
| Cuota íntegra del impuesto | `gross_tax` | ISD 21 y 22.1; Galicia 9 |
| Coeficientes y cuantías del patrimonio preexistente aprobados por la Comunidad Autónoma | `regional_coefficients_approved` | ISD 22.1 y 22.2 |
| Patrimonio preexistente del contribuyente | `preexisting_wealth` | ISD 22.1 y 22.3; Galicia 10 |
| Coeficiente multiplicador aplicable | `multiplier_coefficient` | ISD 22.2; Galicia 10 |
| Cuota tributaria antes y después de la reducción del exceso | `tax_with_multiplier`, `excess_reduction`, `tax_liability` | ISD 22.1 y 22.2, párrafo segundo; Galicia 10 |

## Entradas, salidas y variables (capa de Galicia)

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Reducción estatal establecida en consideración a la naturaleza del bien (causa de incompatibilidad) | `state_reduction_based_on_asset_nature` | Galicia 8.Uno |
| Solicitud de la reducción por el sujeto pasivo | `reduction_requested_by_taxpayer` | Galicia 8.Dos.1 y 23 |
| Valor del bien o derecho y base de la reducción | `asset_or_right_value`, `reduction_base`, `regional_reductions_available` | Galicia 8.Dos.2 |
| Cargas y gravámenes y parte proporcional de las deudas deducibles | `charges_and_encumbrances_amount`, `proportional_deductible_debts_amount` | Galicia 8.Dos.2; ISD 12 y 17 |
| Dinero donado para la primera vivienda habitual | `donation_amount` | Galicia 8.Tres |
| Donaciones anteriores a la misma donataria | `previous_donations_to_same_donee_amount` | Galicia 8.Tres.b) y 8.Ocho.1 |
| Edad del donatario y primera vivienda habitual | `donee_completed_age`, `home_is_donee_first_habitational_home`, `donee_owns_another_home` | Galicia 8.Tres.a) |
| Víctima de violencia de género | `donee_is_gender_violence_victim` | Galicia 8.Tres.a) y f) |
| Base imponible total menos el mínimo personal y familiar del donatario en el IRPF | `donee_income_tax_base_minus_allowance` | Galicia 8.Tres.c) y 8.Ocho.2.a) |
| Escritura pública e inmediatez de la declaración de voluntad | `donation_formalized_in_public_deed`, `purpose_declaration_simultaneous_with_donation`, `acquisition_formalized_in_public_deed` | Galicia 8.Tres.d), 8.Cuatro, 8.Nueve.b) y 8.Diez.f) |
| Fecha de la primera donación y fecha de adquisición de la vivienda | `first_donation_date`, `home_acquisition_date` | Galicia 8.Tres.e) |
| Vivienda ubicada en Galicia | `home_located_in_galicia` | Galicia 8.Tres.e) |
| Donación destinada a precio aplazado o a financiación ajena | `donation_paid_pending_price_or_third_party_financing` | Galicia 8.Tres.e) |
| Reducción por dinero destinado a la primera vivienda | `first_home_donation_reduction`, `first_home_donation_reduction_applies` | Galicia 8.Tres |
| Cese del donante en la dirección dentro de un año y centro de gestión en Galicia | `donor_ceased_director_functions_within_one_year`, `management_centre_or_tax_domicile_in_galicia`, `management_centre_kept_five_years`, `management_centre_kept_four_years` | Galicia 8.Cuatro.b) y c); 8.Ocho.2.d) |
| Mantenimiento de lo adquirido y de la exención durante cinco años | `donee_keeps_assets_and_exemption_five_years` | Galicia 8.Cuatro.f) |
| Actividad económica ejercida durante más de dos años | `business_activity_period_over_two_years`, `exploitation_activity_over_two_years` | Galicia 8.Cuatro.g) y 8.Cinco.e) |
| Reducción por empresa familiar gallega | `family_business_reduction`, `family_business_reduction_applies` | Galicia 8.Cuatro |
| Valor de la explotación agraria, de las fincas forestales y de las fincas rústicas | `donated_agrarian_exploitation_value`, `forest_plots_value`, `rural_plots_value` | Galicia 8.Cinco, 8.Siete y 8.Nueve |
| Condición de agricultor profesional y su pérdida | `donor_was_professional_farmer_and_lost_condition`, `donee_keeps_exploitation_and_farmer_condition_five_years` | Galicia 8.Cinco.b) y d) |
| Agrupación de propietarios forestales y justificantes de la consellería | `plots_in_forest_owners_joint_management_association`, `association_certificate_provided`, `ownership_kept_for_remaining_commitment_term` | Galicia 8.Siete |
| Construcción sobre suelo rústico no afecta a explotación agraria | `construction_on_rural_land_value`, `construction_affect_to_operating_exploitation`, `construction_incorporated_to_land_management_instruments` | Galicia 8.Nueve, párrafos cuarto y quinto |
| Fincas rústicas no abandonadas | `plots_not_abandoned_or_abandonment_reverted_within_one_year`, `plots_kept_out_of_abandonment_five_years` | Galicia 8.Nueve.c) y d) |
| Reducciones por explotación agraria, forestal y rústica | `agrarian_exploitation_reduction`, `forest_land_reduction`, `rural_land_reduction` y sus `*_applies` | Galicia 8.Cinco, 8.Siete y 8.Nueve |
| Grado de discapacidad del donatario igual o superior al 33 % | `donee_disability_degree_at_least_33` | Galicia 8.Ocho.1 |
| Patrimonio neto del donatario excluida la vivienda habitual | `donee_net_wealth_excluding_habitual_home` | Galicia 8.Ocho.2.a) |
| Aceptación en escritura pública con expresión del destino | `acceptance_formalized_in_public_deed_with_purpose` | Galicia 8.Ocho.2.b) |
| Constitución o adquisición de la empresa en seis meses | `business_constituted_or_acquired_within_six_months` | Galicia 8.Ocho.2.c) |
| Contrato laboral y mantenimiento de la actividad y de la inversión | `employment_contract_maintained_four_years`, `activity_and_investment_level_maintained` | Galicia 8.Ocho.2.e) y f) |
| Límite de la reducción por nueva empresa | `statutory_limit`, `donations_within_statutory_limit` | Galicia 8.Ocho.1 |
| Reducción por creación de empresa o negocio profesional | `new_business_reduction`, `new_business_reduction_applies` | Galicia 8.Ocho |
| Fecha de la donación en la ventana de los incendios de 2025 | `donation_date`, `donation_within_eligibility_dates` | Galicia 8.Diez, párrafo segundo |
| Importe donado, reducciones previas y patrimonio previo del contribuyente | `donated_amount`, `previous_reductions_to_same_taxpayer_amount`, `donee_previous_wealth` | Galicia 8.Diez.a) y b) |
| Daño sufrido y ayudas o seguros recibidos | `suffered_damage_amount`, `public_aid_and_insurance_received`, `damage_not_covered_amount` | Galicia 8.Diez.c) |
| Destino a la reparación en doce meses | `goods_destined_to_repair_within_twelve_months` | Galicia 8.Diez.g) |
| Reducción por reparación de daños de los incendios forestales de 2025 | `wildfire_repair_reduction`, `wildfire_repair_reduction_applies`, `reduction_limit` | Galicia 8.Diez |
| Escala de la tarifa autonómica de la donación | `applicable_scale`, `donation_scale`, `general_scale`, `groups_iii_and_iv_scale` | Galicia 9 |
| Cuota íntegra autonómica y cuota tributaria de la donación | `gross_tax`, `tax_liability`, `multiplier_coefficient` | Galicia 9 y 10 |

## Términos del BOE que no se modelan en esta oleada

| Término BOE | Motivo |
| :--- | :--- |
| Adquisiciones «mortis causa», seguros sobre la vida y títulos sucesorios (arts. 3.1.a y c), 11 a 15, 20.2 a 20.4, 28 y 30 del ISD) | Fuera del alcance de la Oleada 5B, que solo modela la donación (`out_of_scope` del fragmento). |
| Exención del apartado octavo del art. 4 de la Ley 19/1991 y bienes de los apartados uno a tres | La ley no está fijada en `sources/MANIFEST.json`: entra como hecho acreditado del llamador (ADR 012 §10). |
| Plazo de prescripción de los arts. 64 y siguientes de la Ley 58/2003 (art. 25 ISD) | Norma no fijada en `sources/`: el hecho entra ya valorado (ADR 012 §4). |
| Concepto de «fincas rústicas» del art. 31 de la Ley 2/2016, del suelo de Galicia, y de «tierra agroforestal en situación de abandono» del art. 4 de la Ley 11/2021 | Normas no fijadas en `sources/`: la calificación del suelo y del abandono entra como hecho del llamador (ADR 012 §10). |
| Acreditación de la violencia de género del art. 8.Tres.f) (Ley 11/2007 gallega) | Norma no fijada en `sources/`: la condición entra como `donee_is_gender_violence_victim`. |
| Art. 29 del ISD (donaciones con causa onerosa y remuneratorias) | Su resultado coincide con el art. 9.1.b) una vez que el gravamen del art. 619 CC entra como carga del art. 16 (ADR 012 §5). |
| Art. 23 (doble imposición internacional) y art. 23 bis (Ceuta y Melilla) del ISD | Exigen la cuota líquida y las Ciudades con Estatuto de Autonomía; fuera del alcance mínimo. |
| Art. 11 del texto gallego (deducción del 99 % de la cuota) | Alcanza solo a las adquisiciones «mortis causa» del Grupo I: la donación en Galicia no tiene deducción ni bonificación de cuota. |
| Términos «usufructo», «nuda propiedad» y «desmembración» de la disposición final primera del ISD | Fuera del alcance mínimo; el art. 20.5 los salva expresamente (`out_of_scope` del fragmento). |
