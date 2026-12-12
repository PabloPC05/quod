# W4-IVR — IVA, regímenes especiales (Oleada 4C)

Términos nuevos que introducen los nueve módulos de la Oleada 4C de regímenes especiales del IVA, en
el formato de `docs/GLOSSARY.md` (término BOE | identificador Catala | tipo | artículo). Los
identificadores son los de la `catala-metadata` congelada en
`docs/wave4_backlog/iva_regimenes.json`; las etiquetas de regla (`label`) son locales del módulo y no
forman parte de ningún contrato `produces`/`consumes`.

No se redefinen los tipos nativos (`money`, `decimal`, `integer`, `boolean`, `date`, `duration`,
`optional`, `list`) ni los de `Fiscal_types` y `Fiscal_math`: ninguno de los nueve módulos usa un tipo
compartido, porque no hay en el alcance un concepto transversal que `Fiscal_types` no cubra ya. La base
imponible y el tipo del Impuesto son del núcleo del IVA (`W4-IVA-*`) y no se duplican aquí (ADR 015 §6).

Los términos de esta propuesta son **locales de la oleada**: ninguno se comparte con la Oleada 1, la
Oleada 2 ni la 4B, y el prefijo `Iva` los separa de los `Lis` de la 4B. Si un módulo del núcleo del IVA
acaba consumiendo alguno —la cuota del recargo, el devengo diferido—, el Integrador lo sube a
`docs/GLOSSARY.md` §5 al cerrar la oleada.

## Términos transversales de la oleada

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Cuota devengada en concepto de IVA y del recargo de equivalencia por índices y módulos | `accrued_vat_and_retail_surcharge_from_modules` | `money` | Art. 123.uno.A), párrafo primero |
| Cuota soportada o satisfecha por operaciones corrientes | `input_vat_on_current_operations` | `money` | Art. 123.uno.A), párrafo segundo |
| Cuota soportada por adquisición o importación de activos fijos | `input_vat_on_fixed_assets` | `money` | Art. 123.uno.C) |
| Base imponible del Impuesto sobre el Valor Añadido | `vat_taxable_base_of_the_operation` | `money` | Arts. 78 y 79 (núcleo); art. 160 |
| Tipo impositivo aplicable a la operación | `vat_rate_of_the_operation` | `decimal` | Arts. 90 y 91 (núcleo); art. 163 terdecies.dos |
| Tipo del recargo de equivalencia | `surcharge_rate` | `decimal` | Art. 161 |
| Cuota del recargo de equivalencia repercutida | `surcharge_amount` | `money` | Arts. 161 y 162 |
| Fecha de devengo del Impuesto en el criterio de caja | `vat_accrual_date` | `date` | Art. 163 terdecies.uno |
| Fecha del auto de declaración del concurso | `insolvency_order_date` | `date` | Art. 163 sexiesdecies |
| Fecha del cobro total o parcial del precio | `collection_date` | `optional of date` | Art. 163 terdecies.uno |
| Fecha del pago total o parcial del precio | `payment_date` | `optional of date` | Art. 163 terdecies.tres.a) |

`vat_taxable_base_of_the_operation` y `vat_rate_of_the_operation` son las dos únicas magnitudes que este
fragmento espera del núcleo del IVA: no son términos nuevos del IVA, sino el contrato `consumes` que los
declara pendientes (`from: null`, `status: "pending"`) hasta que exista `docs/wave4_backlog/iva_nucleo.json`.

## W4-IVR-01 — `Iva_simplified_scope` (art. 122 LIVA; RIVA 34 a 36)

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Causa de exclusión del régimen simplificado | `IvaSimplifiedExclusionCause` | `enumeration` de 7 constructores | Art. 122.dos; RIVA 36.1 |
| Aplicación del régimen simplificado | `IvaSimplifiedApplicability` | `scope` | Art. 122 |
| Persona física o entidad en régimen de atribución de rentas | `is_individual_or_income_attribution_entity` | `boolean` | Art. 122.uno; RIVA 34.1.º |
| Todos los socios, herederos, comuneros o partícipes son personas físicas | `all_members_are_individuals` | `boolean` | RIVA 34.1.º |
| Actividad descrita en la Orden ministerial del régimen | `carries_out_activities_listed_by_the_ministerial_order` | `boolean` | RIVA 34.2.º y 37 |
| Límites por actividad fijados por el Ministro superados | `activity_limits_fixed_by_the_minister_exceeded` | `boolean` | RIVA 36.1.a) |
| Volumen de ingresos del año anterior por actividades no agrícolas | `prior_year_income_from_general_activities` | `money` | Art. 122.dos.2.º, guion primero (150.000 €) |
| Volumen de ingresos del año anterior por actividades agrícolas | `prior_year_income_from_agricultural_activities` | `money` | Art. 122.dos.2.º, guion segundo (250.000 €) |
| Adquisiciones e importaciones del año anterior, sin inmovilizado ni IVA | `prior_year_acquisitions_and_imports_excluding_fixed_assets` | `money` | Art. 122.dos.3.º (150.000 €) |
| Otras actividades no comprendidas en el régimen simplificado | `other_activities_outside_the_simplified_regime` | `boolean` | Art. 122.dos.1.º |
| Otras actividades acogidas al régimen agrario o al recargo | `other_activities_under_agriculture_or_retail_surcharge` | `boolean` | Art. 122.dos.1.º, excepción |
| Renuncia o exclusión del régimen de estimación objetiva del IRPF | `renounced_or_excluded_from_the_objective_estimate_regime` | `boolean` | Art. 122.dos.4.º |
| Renuncia al régimen simplificado | `renounced_the_simplified_regime` | `boolean` | Art. 122.uno y tres; RIVA 35 |
| Ámbito objetivo del régimen modificado por norma | `objective_scope_amended_by_regulation` | `boolean` | RIVA 36.1.c) |
| Límite de ingresos de las actividades no agrícolas (150.000 €) | `general_activities_income_limit` | `money` | Art. 122.dos.2.º |
| Límite de ingresos de las actividades agrícolas (250.000 €) | `agricultural_activities_income_limit` | `money` | Art. 122.dos.2.º |
| Límite de adquisiciones e importaciones (150.000 €) | `acquisitions_and_imports_limit` | `money` | Art. 122.dos.3.º |
| Período mínimo de la renuncia (tres años) | `renunciation_minimum_years` | `integer` | Art. 122.tres |
| Causas de exclusión que concurren | `exclusion_causes` | `list of IvaSimplifiedExclusionCause` | Art. 122.dos |
| Procedencia del régimen simplificado | `applicable` | `boolean` | Art. 122 |

## W4-IVR-02 — `Iva_simplified_settlement` (art. 123 LIVA; RIVA 38, 39 y 42)

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Liquidación anual del régimen simplificado | `IvaSimplifiedAnnualSettlement` | `scope` | Art. 123.uno |
| Ingreso a cuenta de los tres primeros trimestres | `IvaSimplifiedInstalmentPayments` | `scope` | Art. 39 RIVA |
| Cuota soportada por desplazamiento, viajes, hostelería y restauración | `input_vat_on_travel_hospitality_and_restaurants` | `money` | Art. 123.uno.A) a) |
| Actividad desarrollada en local determinado | `activity_is_carried_out_in_determined_premises` | `boolean` | Art. 123.uno.A) a) |
| Compensaciones agrícolas satisfechas y deducibles | `input_vat_on_agricultural_compensations_paid` | `money` | Art. 123.uno.A) d); art. 130 |
| Proporción de utilización efectiva de adquisiciones comunes | `effective_use_share_of_common_acquisitions` | `decimal` | Art. 123.uno.A) c) |
| Cuota devengada por adquisiciones intracomunitarias | `vat_on_intra_community_acquisitions` | `money` | Art. 123.uno.B) 1.º |
| Cuota devengada por operaciones con inversión del sujeto pasivo | `vat_on_reverse_charge_operations` | `money` | Art. 123.uno.B) 2.º; art. 84.uno.2.º |
| Cuota devengada por entrega o transmisión de activos fijos | `vat_on_fixed_asset_disposals` | `money` | Art. 123.uno.B) 3.º |
| Importe mínimo de las cuotas a ingresar por actividad | `minimum_amount_fixed_by_the_minister` | `money` | RIVA 38.1, párrafo segundo |
| Cuotas de difícil justificación (1 por ciento) | `hard_to_justify_input_vat` | `money` | Art. 123.uno.A) e) |
| Cuotas soportadas deducibles por operaciones corrientes | `deductible_input_vat_on_current_operations` | `money` | Art. 123.uno.A) |
| Cuota devengada por las operaciones de las letras B) y C) | `accrued_vat_from_article_123_operations` | `money` | Art. 123.uno.B) |
| Resultado antes del importe mínimo | `settlement_result_before_the_minimum` | `money` | RIVA 38.1 |
| Total de cuotas soportadas deducibles | `deductible_input_vat` | `money` | Art. 123.uno.A) |
| Resultado de la liquidación | `settlement_result` | `money` | Art. 123.uno |
| Cuota a ingresar | `amount_to_be_paid` | `money` | Art. 123.uno; RIVA 38.1 |
| Resultado anual que sirve de base al ingreso a cuenta | `annual_settlement_result` | `money` | Art. 39 RIVA |
| Parte del resultado que se ingresa a cuenta por trimestre | `ministerial_instalment_share` | `decimal` | Art. 39 RIVA |
| Número de ingresos a cuenta ya efectuados | `instalments_already_made` | `integer` | Art. 39 RIVA |
| Importe del ingreso a cuenta | `instalment_amount` | `money` | Art. 39 RIVA |
| Importe de la declaración-liquidación final | `final_declaration_amount` | `money` | Art. 39 RIVA |

## W4-IVR-03 — `Iva_agriculture_scope` (arts. 124, 126 y 127 LIVA; RIVA 43 a 46)

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Causa de exclusión del régimen agrario | `IvaAgricultureExclusionCause` | `enumeration` de 9 constructores | Art. 124.dos; RIVA 43.2 |
| Actividad no acogida al régimen agrario | `IvaAgricultureNonEligibleActivity` | `enumeration` de 4 constructores | Art. 126.dos |
| Aplicación del régimen especial agrario | `IvaAgricultureApplicability` | `scope` | Art. 124 |
| Ámbito objetivo del régimen especial agrario | `IvaAgricultureObjectiveScope` | `scope` | Arts. 125 a 127 |
| Titular de una explotación agrícola, forestal, ganadera o pesquera | `holds_an_agricultural_forestry_livestock_or_fishing_exploitation` | `boolean` | Art. 124.uno |
| Explotación cedida en arrendamiento, aparcería o de cualquier otra forma | `leases_out_or_assigns_the_exploitation` | `boolean` | Art. 124.uno a) |
| Ganadería integrada | `integrated_livestock_farming` | `boolean` | Art. 124.uno b) |
| Sociedad mercantil | `is_merchant_company` | `boolean` | Art. 124.dos.1.º |
| Sociedad cooperativa o sociedad agraria de transformación | `is_cooperative_or_agrarian_transformation_company` | `boolean` | Art. 124.dos.2.º |
| Volumen de operaciones del año anterior del régimen | `prior_year_operations_volume` | `money` | Art. 124.dos.3.º; RIVA 43.2.a) |
| Volumen de operaciones del año anterior de otras actividades | `prior_year_other_operations_volume` | `money` | RIVA 43.2.b) |
| Límite reglamentario del volumen de operaciones | `regulation_operations_volume_limit` | `money` | RIVA 43.2.a) (250.000 €) |
| Adquisiciones e importaciones del año anterior | `prior_year_acquisitions_and_imports` | `money` | Art. 124.dos.6.º; RIVA 43.2.c) |
| Actividad iniciada en el año inmediato anterior | `activity_started_in_the_prior_year` | `boolean` | Art. 122.dos.2.º; RIVA 43.2 |
| Renuncia al régimen de estimación objetiva | `renounced_the_objective_estimate_regime` | `boolean` | Art. 124.dos.4.º |
| Renuncia al régimen simplificado | `renounced_the_simplified_regime` | `boolean` | Art. 124.dos.5.º |
| Renuncia al régimen especial agrario | `renounced_the_agriculture_regime` | `boolean` | Art. 124.uno y cuatro |
| Excluido previamente por superar los límites de volumen | `previously_excluded_for_exceeding_volume_limits` | `boolean` | Art. 124.tres |
| Límites superados otra vez en años sucesivos | `volume_limits_exceeded_in_successive_years` | `boolean` | Art. 124.tres |
| Límite de adquisiciones e importaciones (150.000 €) | `acquisitions_and_imports_limit` | `money` | Art. 124.dos.6.º |
| Exclusión del régimen | `excluded` | `boolean` | Art. 124.dos |
| Vuelta al régimen al no superar los límites | `reentry_after_limits_not_exceeded` | `boolean` | Art. 124.tres |
| Obtención directa de productos naturales | `obtains_natural_products_directly_from_crops_exploitations_or_catches` | `boolean` | Art. 125 |
| Productos utilizados para transformación, elaboración o manufactura | `products_used_for_transformation_elaboration_or_manufacture` | `boolean` | Art. 126.uno.1.º |
| Productos comercializados mezclados con otros adquiridos a terceros | `products_marketed_mixed_with_goods_acquired_from_third_parties` | `boolean` | Art. 126.uno.2.º |
| Comercialización continuada en establecimientos fijos fuera de la explotación | `products_marketed_continuously_in_fixed_establishments_outside_the_exploitation` | `boolean` | Art. 126.uno.3.º |
| Comercialización en establecimientos con otras actividades | `products_marketed_in_establishments_where_other_activities_are_performed` | `boolean` | Art. 126.uno.4.º |
| Clase de actividad excluida del régimen | `activity_class` | `IvaAgricultureNonEligibleActivity` | Art. 126.dos |
| Servicio accesorio a la explotación | `services_are_accessory_to_the_exploitation` | `boolean` | Art. 127.uno |
| Servicio prestado con los medios ordinarios de la explotación | `services_rendered_with_the_ordinary_means_of_the_exploitation` | `boolean` | Art. 127.uno |
| Servicio que contribuye a la producción del destinatario | `services_contribute_to_the_recipient_production` | `boolean` | Art. 127.uno |
| Importe de los servicios accesorios del año anterior | `prior_year_accessory_services_amount` | `money` | Art. 127.dos |
| Volumen total de operaciones de las explotaciones principales | `prior_year_main_operations_volume` | `money` | Art. 127.dos |
| Productos excluidos del régimen | `products_excluded_from_the_regime` | `boolean` | Art. 126.uno |
| Actividad incluida en el régimen | `activity_included_in_the_regime` | `boolean` | Arts. 125 a 127 |
| Servicios accesorios incluidos en el régimen | `accessory_services_included` | `boolean` | Art. 127 |

## W4-IVR-04 — `Iva_agriculture_compensation` (arts. 130, 131 y 134 LIVA; RIVA 48 y 49)

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Clase de operación con compensación a tanto alzado | `IvaAgricultureCompensationClass` | `enumeration` de 2 constructores | Art. 130.cinco |
| Obligado al reintegro de la compensación | `IvaAgricultureCompensationRefundObligor` | `enumeration` de 2 constructores | Art. 131 |
| Compensación a tanto alzado | `IvaAgricultureCompensation` | `scope` | Art. 130 |
| Reintegro y deducción de la compensación | `IvaAgricultureCompensationRefund` | `scope` | Arts. 131 y 134 |
| Clase de la operación | `operation_class` | `IvaAgricultureCompensationClass` | Art. 130.cinco |
| Derecho a percibir la compensación ya nacido | `compensation_right_has_arisen` | `boolean` | Art. 130.dos y tres |
| Precio de venta de los productos o de los servicios | `sale_price_of_the_products_or_services` | `money` | Art. 130.cinco, párrafo primero |
| Tributos indirectos incluidos en el precio | `indirect_taxes_included_in_the_price` | `money` | Art. 130.cinco, párrafo segundo |
| Gastos accesorios cargados separadamente al adquirente | `separately_charged_accessory_expenses` | `money` | Art. 130.cinco, párrafo segundo |
| Operación realizada sin contraprestación dineraria | `operation_without_monetary_consideration` | `boolean` | Art. 130.cinco, párrafo tercero |
| Valor de mercado de los productos o servicios | `market_value_of_the_products_or_services` | `money` | Art. 130.cinco, párrafo tercero |
| Porcentaje de compensación (12 o 10,5 por ciento) | `compensation_percentage` | `decimal` | Art. 130.cinco |
| Importe de la compensación a tanto alzado | `compensation_amount` | `money` | Art. 130.cinco |
| Entrega exportada o expedida a otro Estado miembro | `operation_is_an_export_or_a_dispatch_to_another_member_state` | `boolean` | Art. 131.1.º |
| Servicios prestados a destinatarios de fuera del territorio de aplicación | `services_rendered_to_recipients_established_outside_the_application_territory` | `boolean` | Art. 131.1.º |
| Quien satisfizo la compensación está en el recargo de equivalencia | `payer_is_under_the_retail_surcharge_regime` | `boolean` | Art. 134.dos |
| Adquisición de productos naturales para su comercialización en el recargo | `acquisition_is_of_natural_products_for_resale_under_the_retail_surcharge_regime` | `boolean` | Art. 134.dos |
| Compensación satisfecha | `compensation_paid` | `money` | Art. 134.uno |
| Obligado al reintegro | `refund_obligor` | `IvaAgricultureCompensationRefundObligor` | Art. 131 |
| Compensación deducible de las cuotas devengadas | `deductible_compensation` | `money` | Art. 134.uno |
| Deducción de la compensación excluida | `deduction_excluded` | `boolean` | Art. 134.dos |

## W4-IVR-05 — `Iva_retail_trader` (arts. 148 y 149 LIVA; RIVA 54 y 59)

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Causa por la que no se es comerciante minorista | `IvaRetailTraderExclusionCause` | `enumeration` de 5 constructores | Arts. 148 y 149 |
| Condición de comerciante minorista | `IvaRetailTraderCondition` | `scope` | Arts. 148 y 149 |
| Entregas habituales de bienes muebles o semovientes | `habitually_delivers_movable_or_livestock_goods` | `boolean` | Art. 149.uno.1.º |
| Bienes sometidos a fabricación, elaboración o manufactura | `goods_have_been_manufactured_elaborated_or_transformed` | `boolean` | Art. 149.uno.1.º; RIVA 54 |
| Contraprestaciones a la Seguridad Social y a consumidores finales | `sales_to_public_entities_or_final_consumers` | `money` | Art. 149.uno.2.º |
| Total de las entregas de esos bienes | `total_sales_of_those_goods` | `money` | Art. 149.uno.2.º |
| Sin actividad comercial en el año precedente | `no_commercial_activity_in_the_prior_year` | `boolean` | Art. 149.uno.2.º a) |
| Aplica la modalidad de signos, índices y módulos | `applies_objective_estimate_with_signs_indices_and_modules` | `boolean` | Art. 149.uno.2.º b) |
| Requisito del 80 por ciento cumplido | `eighty_percent_requirement_met` | `boolean` | Art. 149.uno.2.º |
| Es comerciante minorista | `retail_trader` | `boolean` | Arts. 148 y 149 |

## W4-IVR-06 — `Iva_retail_surcharge_subjection` (arts. 156, 157 y 160 LIVA; RIVA 59.2)

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Operación en la que se exige el recargo de equivalencia | `IvaRetailSurchargeOperationClass` | `enumeration` de 4 constructores | Art. 156 |
| Artículo o producto nunca sometido al recargo | `IvaRetailSurchargeExcludedProductClass` | `enumeration` de 15 constructores | RIVA 59.2 |
| Sujeción al recargo de equivalencia | `IvaRetailSurchargeSubjection` | `scope` | Arts. 156, 157 y 160 |
| Clase de la operación | `operation_class` | `IvaRetailSurchargeOperationClass` | Art. 156 |
| Operación sujeta y no exenta del Impuesto | `operation_is_subject_and_not_exempt_from_vat` | `boolean` | Art. 156 |
| Adquirente comerciante minorista que no es sociedad mercantil | `buyer_is_a_retail_trader_that_is_not_a_merchant_company` | `boolean` | Art. 156.1.º |
| El adquirente acredita no estar sometido al régimen | `buyer_accredits_not_being_under_the_retail_surcharge_regime` | `boolean` | Art. 157.1.º |
| El transmitente está en el régimen agrario | `seller_is_under_the_agriculture_regime` | `boolean` | Art. 157.2.º |
| Bienes que no son objeto del comercio del adquirente | `goods_are_not_the_object_of_the_buyer_trade` | `boolean` | Art. 157.3.º |
| Clase de producto excluido por el Reglamento | `excluded_product_class` | `optional of IvaRetailSurchargeExcludedProductClass` | Art. 157.4.º; RIVA 59.2 |
| Procedencia del recargo | `surcharge_applies` | `boolean` | Arts. 156 y 157 |
| Base imponible del recargo | `surcharge_taxable_base` | `money` | Art. 160 |

## W4-IVR-07 — `Iva_retail_surcharge_rate` (arts. 161 y 162 LIVA)

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Clase de tipo del recargo de equivalencia | `IvaRetailSurchargeRateClass` | `enumeration` de 4 constructores | Art. 161 |
| Tipo del recargo aplicable a la operación | `IvaRetailSurchargeRate` | `scope` | Art. 161 |
| Cuota del recargo repercutida | `IvaRetailSurchargeAmount` | `scope` | Arts. 161 y 162 |
| Clase de tipo | `rate_class` | `IvaRetailSurchargeRateClass` | Art. 161 |
| Tipo del recargo aplicable (5,2; 1,4; 0,50 o 1,75 por ciento) | `surcharge_rate` | `decimal` | Art. 161 |
| Tipo del recargo usado en el cálculo | `applicable_surcharge_rate` | `decimal` | Art. 161 |
| Cuota del recargo | `surcharge_amount` | `money` | Arts. 161 y 162 |

## W4-IVR-08 — `Iva_cash_basis_scope` (arts. 163 decies a 163 duodecies LIVA; RIVA 61 septies a 61 nonies)

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Causa de exclusión del criterio de caja (subjetiva) | `IvaCashBasisExclusionCause` | `enumeration` de 3 constructores | Art. 163 decies; RIVA 61 nonies |
| Operación excluida del criterio de caja | `IvaCashBasisOperationExclusion` | `enumeration` de 6 constructores | Art. 163 duodecies.dos |
| Aplicación del régimen especial del criterio de caja | `IvaCashBasisApplicability` | `scope` | Arts. 163 decies y undecies |
| Ámbito objetivo del criterio de caja | `IvaCashBasisObjectiveScope` | `scope` | Art. 163 duodecies |
| Volumen de operaciones del año natural anterior | `prior_year_operations_volume` | `money` | Art. 163 decies.uno y cuatro |
| Actividad no iniciada antes del año en curso | `activity_not_started_before_the_current_year` | `boolean` | Art. 163 decies.tres |
| Cobros en efectivo de un mismo destinatario en el año natural | `cash_collections_from_the_same_recipient` | `money` | Art. 163 decies.cinco; RIVA 61 nonies |
| Opción por el régimen | `opted_for_the_regime` | `boolean` | Art. 163 undecies; RIVA 61 septies |
| Renuncia al régimen | `renounced_the_regime` | `boolean` | RIVA 61 octies |
| Límite del volumen de operaciones (2.000.000 €) | `operations_volume_limit` | `money` | Art. 163 decies.uno; RIVA 61 nonies |
| Límite de cobros en efectivo (100.000 €) | `cash_collections_limit` | `money` | RIVA 61 nonies, párrafo tercero |
| Período mínimo de la renuncia (tres años) | `renunciation_minimum_years` | `integer` | Art. 163 undecies; RIVA 61 octies |
| Operación realizada en el territorio de aplicación del Impuesto | `operation_performed_in_the_application_territory` | `boolean` | Art. 163 duodecies.uno |
| Exclusión objetiva que concurre, si alguna | `operation_exclusion` | `optional of IvaCashBasisOperationExclusion` | Art. 163 duodecies.dos |
| Operación cubierta por el régimen | `operation_covered_by_the_regime` | `boolean` | Art. 163 duodecies |

## W4-IVR-09 — `Iva_cash_basis_accrual` (arts. 163 terdecies a 163 sexiesdecies LIVA)

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Devengo diferido al cobro | `IvaCashBasisAccrual` | `scope` | Art. 163 terdecies.uno y dos |
| Nacimiento y caducidad del derecho a la deducción | `IvaCashBasisDeduction` | `scope` | Art. 163 terdecies.tres |
| Derecho a la deducción del destinatario no acogido | `IvaCashBasisRecipientDeduction` | `scope` | Art. 163 quinquiesdecies.uno |
| Efectos del auto de declaración del concurso | `IvaCashBasisInsolvency` | `scope` | Art. 163 sexiesdecies |
| Fecha de realización de la operación | `operation_date` | `date` | Art. 163 terdecies.uno |
| Importe efectivamente percibido | `collected_amount` | `money` | Art. 163 terdecies.uno |
| Importe total de la operación | `total_operation_amount` | `money` | Art. 163 terdecies.uno |
| Fecha límite del devengo diferido (31 de diciembre del año siguiente) | `deferred_accrual_deadline` | `date` | Art. 163 terdecies.uno |
| Importe efectivamente satisfecho | `paid_amount` | `money` | Art. 163 terdecies.tres.a) |
| Cuota soportada de la operación | `input_vat_amount` | `money` | Art. 163 terdecies.tres |
| Fecha del nacimiento del derecho a la deducción | `deduction_right_arose_on` | `date` | Art. 163 terdecies.tres.b) |
| Fecha del ejercicio del derecho a la deducción | `deduction_exercised_on` | `date` | Art. 163 terdecies.tres.b) |
| Fecha límite del nacimiento diferido de la deducción | `deferred_deduction_deadline` | `date` | Art. 163 terdecies.tres.a) |
| Fecha del derecho a la deducción aplicable al período de liquidación | `deduction_right_date` | `date` | Art. 163 terdecies.tres.a) |
| Cuota deducible del período | `deductible_vat_in_the_period` | `money` | Art. 163 terdecies.tres |
| Derecho a la deducción caducado | `deduction_right_lapsed` | `boolean` | Art. 163 terdecies.tres.b) y c) |
| El destinatario está acogido al criterio de caja | `recipient_is_under_the_cash_basis_regime` | `boolean` | Art. 163 quinquiesdecies.uno |
| Cuota devengada en la fecha del auto de concurso | `vat_accrued_on_the_insolvency_order_date` | `money` | Art. 163 sexiesdecies.a) |
| Cuota deducible en la fecha del auto de concurso | `deductible_vat_on_the_insolvency_order_date` | `money` | Art. 163 sexiesdecies.b) y c) |
| Derecho a la deducción caducado antes del concurso | `deduction_right_lapsed_before_the_insolvency` | `boolean` | Art. 163 sexiesdecies |
| Cuota devengada del período | `vat_accrued_in_the_period` | `money` | Art. 163 terdecies.uno |
| Cuota devengada pendiente en la fecha del auto | `pending_accrued_vat_amount` | `money` | Art. 163 sexiesdecies.a) |
| Cuota soportada pendiente de pago en la fecha del auto | `pending_input_vat_amount` | `money` | Art. 163 sexiesdecies.b) y c) |
