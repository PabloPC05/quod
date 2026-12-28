# W4-IS — Impuesto sobre Sociedades (Oleada 4B)

Términos nuevos que introducen los ocho módulos de la Oleada 4B, en el formato de `docs/GLOSSARY.md`
(término BOE | identificador Catala | tipo | artículo). Los identificadores son los de la
`catala-metadata` congelada en `docs/wave4_backlog/sociedades.json`; las etiquetas de regla
(`label`) son locales del módulo y no forman parte de ningún contrato `produces`/`consumes`.

Tipos nativos (`money`, `decimal`, `integer`, `boolean`, `date`) y de `Fiscal_math`
(`ScaleBracket`, `bracket_floor`, `bracket_width`, `applicable_rate`, `ProgressiveScale`) no se
redefinen: se reutilizan tal cual. `accrual_date` reutiliza el término de `Fiscal_types.TaxPeriod`
(«fecha de devengo», arts. 12 y 13 LIRPF) con el significado del art. 28 LIS.

## Términos transversales de la oleada

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Días de duración del período impositivo | `tax_period_days` | `integer` | Arts. 12.3.e), 16.4, 26.2 y 29.1 (prorrateos; ADR 011 §7) |
| Base imponible del Impuesto sobre Sociedades (renta del período minorada por la compensación de bases negativas anteriores) | `taxable_base` | `money` | Art. 10.1 |
| Cuota íntegra del último período impositivo con plazo de declaración vencido | `prior_period_gross_tax` | `money` | Art. 40.2; art. 30.1 |
| Tipo de gravamen aplicable a la base imponible | `single_tax_rate` | `decimal` | Arts. 29.1 y DT 44.ª.2 |
| Escala de gravamen aplicable a la base imponible | `applicable_scale` | `list of Fiscal_math.ScaleBracket` | Arts. 29.1.a) y DT 44.ª.2.a) |
| Pago fraccionado del Modelo 202 | `instalment_payment_amount` | `money` | Art. 40.2 y 40.3 |

## W4-IS-01 — `Lis_value_corrections` (arts. 12 y 13)

### Enumeración, estructura y scopes

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Tipo de elemento de la tabla de coeficientes de amortización lineal | `LisDepreciationAssetClass` | `enumeration` de 33 constructores | Art. 12.1.a) |
| Amortización lineal según la tabla | `LisStraightLineDepreciation` | `scope` | Art. 12.1.a) |
| Amortización por porcentaje constante | `LisConstantPercentageDepreciation` | `scope` | Art. 12.1.b) |
| Amortización por números dígitos | `LisSumOfDigitsDepreciation` | `scope` | Art. 12.1.c) |
| Límite de la veinteava parte del inmovilizado intangible y del fondo de comercio | `LisIntangibleDepreciationLimit` | `scope` | Art. 12.2 |
| Libertad de amortización de elementos nuevos de escaso valor | `LisFreeDepreciation` | `scope` | Art. 12.3.e) |
| Deducción de las pérdidas por deterioro de los créditos | `LisCreditImpairmentDeduction` | `scope` | Art. 13.1 |
| Deducción de las pérdidas por deterioro de los elementos patrimoniales | `LisAssetImpairmentDeduction` | `scope` | Art. 13.2 |

### Campos

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Tipo de elemento de la tabla (entrada) | `asset_class` | `LisDepreciationAssetClass` | Art. 12.1.a) |
| Valor del elemento amortizable | `asset_value` | `money` | Art. 12.1.a) |
| Coeficiente lineal máximo | `maximum_linear_coefficient` | `decimal` | Art. 12.1.a) |
| Periodo de años máximo | `maximum_amortisation_years` | `integer` | Art. 12.1.a) |
| Amortización lineal máxima del período | `maximum_linear_depreciation` | `money` | Art. 12.1.a) |
| Período de amortización en años | `amortisation_years` | `integer` | Art. 12.1.b) y 12.1.c) |
| Elemento que es edificio, mobiliario o enseres | `asset_is_building_furniture_or_fixtures` | `boolean` | Art. 12.1.b) y 12.1.c) |
| Coeficiente de ponderación (1,5; 2 o 2,5) | `weighting_factor` | `decimal` | Art. 12.1.b) |
| Porcentaje constante antes del suelo del 11 por ciento | `constant_percentage` | `decimal` | Art. 12.1.b) |
| Procedencia del porcentaje constante | `constant_percentage_applicable` | `boolean` | Art. 12.1.b) |
| Porcentaje constante aplicable sobre el valor pendiente | `constant_amortisation_percentage` | `decimal` | Art. 12.1.b) |
| Suma de dígitos | `sum_of_digits` | `integer` | Art. 12.1.c) |
| Procedencia del método de los números dígitos | `sum_of_digits_applicable` | `boolean` | Art. 12.1.c) |
| Proporción de la amortización que corresponde al primer año | `first_year_depreciation_share` | `decimal` | Art. 12.1.c) |
| Importe del inmovilizado intangible o del fondo de comercio | `intangible_or_goodwill_amount` | `money` | Art. 12.2 |
| Límite anual máximo de amortización (veinteava parte) | `annual_depreciation_limit` | `money` | Art. 12.2 |
| Valor unitario del elemento nuevo | `new_asset_unit_value` | `money` | Art. 12.3.e) |
| Inversión del período en elementos nuevos acogidos | `investment_in_new_assets` | `money` | Art. 12.3.e) |
| Límite de la libertad de amortización del período | `free_depreciation_period_limit` | `money` | Art. 12.3.e) |
| Libertad de amortización deducible | `deductible_free_depreciation` | `money` | Art. 12.3.e) |
| Importe de la pérdida por deterioro de créditos | `impairment_loss_amount` | `money` | Art. 13.1 |
| Fecha de vencimiento de la obligación | `due_date` | `date` | Art. 13.1.a) |
| Fecha de devengo del Impuesto | `accrual_date` | `date` | Art. 13.1.a); art. 28 |
| Deudor declarado en situación de concurso | `debtor_declared_in_insolvency_proceedings` | `boolean` | Art. 13.1.b) |
| Deudor procesado por alzamiento de bienes | `debtor_prosecuted_for_asset_concealment` | `boolean` | Art. 13.1.c) |
| Obligaciones reclamadas judicialmente o en litigio | `obligations_claimed_judicially_or_in_litigation` | `boolean` | Art. 13.1.d) |
| Crédito adeudado por entidad de derecho público | `credit_owed_by_public_law_entity` | `boolean` | Art. 13.1, párrafo segundo, 1.º |
| Crédito objeto de procedimiento arbitral o judicial sobre su existencia o cuantía | `credit_subject_to_arbitral_or_judicial_proceedings` | `boolean` | Art. 13.1, párrafo segundo, 1.º |
| Crédito adeudado por persona o entidad vinculada | `credit_owed_by_related_party` | `boolean` | Art. 13.1, párrafo segundo, 2.º |
| Apertura de la fase de liquidación del deudor vinculado | `related_party_liquidation_phase_opened` | `boolean` | Art. 13.1, párrafo segundo, 2.º |
| Estimación global del riesgo de insolvencias | `global_estimate_of_insolvency_risk` | `boolean` | Art. 13.1, párrafo segundo, 3.º |
| Plazo de seis meses transcurrido desde el vencimiento | `six_month_period_elapsed` | `boolean` | Art. 13.1.a); ADR 011 §11 |
| Concurrencia de alguna de las circunstancias de las letras a) a d) | `circumstance_concurring` | `boolean` | Art. 13.1 |
| Pérdida por deterioro de créditos deducible | `deductible_impairment_loss` | `money` | Art. 13.1 |
| Pérdida por deterioro de créditos no deducible | `non_deductible_impairment_loss` | `money` | Art. 13.1 |
| Importe de la pérdida por deterioro de elementos patrimoniales | `asset_impairment_loss_amount` | `money` | Art. 13.2 |
| Deterioro del inmovilizado material, inversiones inmobiliarias o intangible | `relates_to_property_plant_equipment_or_investment_property` | `boolean` | Art. 13.2.a) |
| Deterioro del inmovilizado intangible, incluido el fondo de comercio | `relates_to_intangible_assets_including_goodwill` | `boolean` | Art. 13.2.a) |
| Deterioro de valores representativos de la participación en fondos propios | `relates_to_equity_instruments` | `boolean` | Art. 13.2.b) |
| Deterioro de valores representativos de deuda | `relates_to_debt_securities` | `boolean` | Art. 13.2.c) |
| Requisito de la letra a) del art. 21.1 | `article_21_1_a_requirement_met` | `boolean` | Art. 13.2.b) 1.ª; art. 21.1.a) |
| Requisito de la letra b) del art. 21.1 | `article_21_1_b_requirement_met` | `boolean` | Art. 13.2.b) 2.ª; art. 21.1.b) |
| Participación en entidad no residente | `participation_in_non_resident_entity` | `boolean` | Art. 13.2.b) 2.ª |
| Pérdida por deterioro de elementos patrimoniales deducible | `deductible_asset_impairment_loss` | `money` | Art. 13.2 |
| Pérdida por deterioro de elementos patrimoniales no deducible | `non_deductible_asset_impairment_loss` | `money` | Art. 13.2 |

### Constructores de `LisDepreciationAssetClass` (art. 12.1.a)

| Fila del BOE | Constructor | Coeficiente lineal máximo | Periodo de años máximo |
| :--- | :--- | ---: | ---: |
| Obra civil general | `CivilWorksGeneral` | `2%` | `100` |
| Pavimentos | `Pavements` | `6%` | `34` |
| Infraestructuras y obras mineras | `MiningInfrastructureAndWorks` | `7%` | `30` |
| Centrales hidráulicas | `HydroelectricPowerPlants` | `2%` | `100` |
| Centrales nucleares | `NuclearPowerPlants` | `3%` | `60` |
| Centrales de carbón | `CoalPowerPlants` | `4%` | `50` |
| Centrales renovables | `RenewablePowerPlants` | `7%` | `30` |
| Otras centrales | `OtherPowerPlants` | `5%` | `40` |
| Edificios industriales | `IndustrialBuildings` | `3%` | `68` |
| Terrenos dedicados exclusivamente a escombreras | `LandExclusivelyForSlagHeaps` | `4%` | `50` |
| Almacenes y depósitos (gaseosos, líquidos y sólidos) | `WarehousesAndDeposits` | `7%` | `30` |
| Edificios comerciales, administrativos, de servicios y viviendas | `CommercialAdministrativeServiceBuildingsAndDwellings` | `2%` | `100` |
| Subestaciones. Redes de transporte y distribución de energía | `SubstationsTransmissionAndDistributionNetworks` | `5%` | `40` |
| Cables | `Cables` | `7%` | `30` |
| Resto instalaciones | `OtherInstallations` | `10%` | `20` |
| Maquinaria | `Machinery` | `12%` | `18` |
| Equipos médicos y asimilados | `MedicalAndSimilarEquipment` | `15%` | `14` |
| Locomotoras, vagones y equipos de tracción | `LocomotivesWagonsAndTractionEquipment` | `8%` | `25` |
| Buques, aeronaves | `ShipsAndAircraft` | `10%` | `20` |
| Elementos de transporte interno | `InternalTransportElements` | `10%` | `20` |
| Elementos de transporte externo | `ExternalTransportElements` | `16%` | `14` |
| Autocamiones | `Lorries` | `20%` | `10` |
| Mobiliario | `Furniture` | `10%` | `20` |
| Lencería | `Linen` | `25%` | `8` |
| Cristalería | `Glassware` | `50%` | `4` |
| Útiles y herramientas | `Tools` | `25%` | `8` |
| Moldes, matrices y modelos | `MouldsMatricesAndModels` | `33%` | `6` |
| Otros enseres | `OtherFixtures` | `15%` | `14` |
| Equipos electrónicos | `ElectronicEquipment` | `20%` | `10` |
| Equipos para procesos de información | `DataProcessingEquipment` | `25%` | `8` |
| Sistemas y programas informáticos | `ComputerSystemsAndPrograms` | `33%` | `6` |
| Producciones cinematográficas, fonográficas, videos y series audiovisuales | `CinematographicPhonographicVideoAndAudiovisualProductions` | `33%` | `6` |
| Otros elementos | `OtherElements` | `10%` | `20` |

## W4-IS-02 — `Lis_provisions` (art. 14)

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Clase de gasto por provisión u otro gasto del art. 14 | `LisProvisionClass` | `enumeration` de 9 constructores | Art. 14.1 a 14.6 |
| Deducción de los gastos por provisiones | `LisProvisionDeduction` | `scope` | Art. 14.1 a 14.6 |
| Límite de la provisión por garantías de reparación y revisión | `LisWarrantyProvisionLimit` | `scope` | Art. 14.9 |
| Importe de la dotación del período | `provision_expense_amount` | `money` | Art. 14.1 |
| Clase del gasto por provisión (entrada) | `provision_class` | `LisProvisionClass` | Art. 14.1 a 14.6 |
| Contribuciones que cumplen los requisitos del art. 14.2 | `contributions_meet_article_14_2_requirements` | `boolean` | Art. 14.2, números 1.º a 3.º (y contribuciones de promotor y de planes de previsión social empresarial, que no los exigen) |
| Plan medioambiental aceptado por la Administración tributaria | `environmental_plan_approved_by_tax_administration` | `boolean` | Art. 14.4 |
| Reestructuración referida a obligaciones legales o contractuales, no meramente tácitas | `restructuring_refers_to_legal_or_contractual_obligations` | `boolean` | Art. 14.3.c) |
| Instrumentos de patrimonio entregados a los empleados | `equity_instruments_delivered_to_employees` | `boolean` | Art. 14.6 |
| El gasto por provisión es deducible en el período | `provision_is_deductible` | `boolean` | Art. 14.1 a 14.6 |
| Gasto por provisión deducible | `deductible_provision_expense` | `money` | Art. 14.1 a 14.6 |
| Gasto por provisión no deducible | `non_deductible_provision_expense` | `money` | Art. 14.1 a 14.6 |
| Ventas con garantías vivas a la conclusión del período | `live_sales_with_warranty` | `money` | Art. 14.9 |
| Gastos de garantías del período y de los dos anteriores | `warranty_expenses_in_period_and_previous_two` | `money` | Art. 14.9 |
| Ventas con garantías del período y de los dos anteriores | `sales_with_warranty_in_period_and_previous_two` | `money` | Art. 14.9 |
| Porcentaje de gastos sobre ventas con garantías | `warranty_expense_ratio` | `decimal` | Art. 14.9 |
| Saldo máximo de la provisión por garantías | `maximum_warranty_provision_balance` | `money` | Art. 14.9 |

Constructores: `PensionPlanContingencyProvision` (art. 14.1), `LongTermEmployeeBenefit` (14.2),
`ImplicitOrTacitObligationProvision` (14.3.a), `OnerousContractProvision` (14.3.b),
`RestructuringProvision` (14.3.c), `SalesReturnRiskProvision` (14.3.d),
`CashSettledShareBasedPaymentExpense` (14.3.e), `EquitySettledShareBasedPaymentExpense` (14.6) y
`EnvironmentalActionExpense` (14.4). Las dos clases de pagos basados en instrumentos de patrimonio
son gastos distintos, no dos lecturas del mismo: en efectivo (no deducible, art. 14.3.e) y
mediante la entrega de los instrumentos (deducible cuando se produzca la entrega, art. 14.6).

## W4-IS-03 — `Lis_non_deductible_expenses` (art. 15)

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Clase de gasto no deducible del art. 15 | `LisNonDeductibleExpenseClass` | `enumeration` de 13 constructores | Art. 15, letras a) a n) |
| Gasto del período con los hechos que el precepto exige | `LisExpenseItem` | `structure` | Art. 15 |
| Calificación de los gastos no deducibles y límite de las atenciones a clientes | `LisNonDeductibleExpenses` | `scope` | Art. 15 |
| Deducción de las indemnizaciones por extinción de la relación laboral | `LisSeverancePaymentDeduction` | `scope` | Art. 15.i) |
| Importe del gasto | `expense_amount` | `money` | Art. 15 |
| Clase del gasto (campo) | `expense_class` | `LisNonDeductibleExpenseClass` | Art. 15 |
| Operación o transacción efectivamente realizada acreditada | `effective_transaction_proven` | `boolean` | Art. 15.g) |
| Motivos económicos válidos acreditados | `valid_economic_reasons_proven` | `boolean` | Art. 15.h) |
| Gasto por atenciones a clientes o proveedores | `is_customer_or_supplier_entertainment` | `boolean` | Art. 15.e), párrafo tercero |
| Gasto conforme a los usos y costumbres con el personal | `is_customary_personnel_expense` | `boolean` | Art. 15.e), párrafo segundo |
| Gasto para promocionar la venta de bienes o servicios | `is_sales_promotion_expense` | `boolean` | Art. 15.e), párrafo segundo |
| Gasto correlacionado con los ingresos | `is_correlated_with_income` | `boolean` | Art. 15.e), párrafo segundo |
| Retribución a administradores por alta dirección o contrato laboral | `is_high_management_director_remuneration` | `boolean` | Art. 15.e), párrafo cuarto |
| Incremento de valor previo integrado en la base imponible | `prior_increase_in_taxable_base` | `money` | Art. 15.l) |
| Gastos del período (entrada) | `expenses` | `list of LisExpenseItem` | Art. 15 |
| Importe neto de la cifra de negocios del período | `net_turnover_amount` | `money` | Art. 15.e); art. 101.2 y 101.3 |
| Límite del 1 por ciento de la cifra de negocios | `customer_entertainment_limit` | `money` | Art. 15.e), párrafo tercero |
| Parte deducible de las atenciones a clientes o proveedores | `customer_entertainment_deductible_amount` | `money` | Art. 15.e), párrafo tercero |
| Parte deducible de cada gasto de la lista | `deductible_amount_by_item` | `list of money` | Art. 15 |
| Gastos deducibles del período | `deductible_expenses` | `money` | Art. 15 |
| Gastos no deducibles del período | `non_deductible_expenses` | `money` | Art. 15 |
| Indemnizaciones satisfechas a cada perceptor | `severance_payment_for_each_recipient` | `list of money` | Art. 15.i) |
| Importe obligatorio del Estatuto de los Trabajadores | `mandatory_employment_statute_amount` | `money` | Art. 15.i) 2.º |
| Umbral deducible por perceptor | `deductible_threshold_per_recipient` | `money` | Art. 15.i) |
| Indemnizaciones deducibles | `deductible_severance_payments` | `money` | Art. 15.i) |
| Indemnizaciones no deducibles | `non_deductible_severance_payments` | `money` | Art. 15.i) |

Constructores (doce): `OwnFundsRemuneration` (15.a), `CorporateIncomeTaxAccounting` (15.b),
`FinesAndPenalties` (15.c), `GamblingLosses` (15.d), `GiftsAndLiberalities` (15.e),
`ActsContraryToLegalOrder` (15.f), `TaxHavenServices` (15.g),
`IntragroupAcquisitionFinancingExpenses` (15.h), `EquityImpairmentLosses` (15.k),
`FairValueDecreases` (15.l), `DocumentedLegalActsDuty` (15.m) y `Article38BisDeductedExpenses`
(15.n).

La letra i) no tiene constructor en este enumerado porque no declara un gasto íntegramente no
deducible sino el exceso sobre el mayor de 1 millón de euros y del importe obligatorio del
Estatuto, por perceptor: su `scope` es `LisSeverancePaymentDeduction`, que ya publica
`deductible_severance_payments` y `non_deductible_severance_payments` (ADR 028 §7.1). El
`SeverancePayments` anterior se retira para que un mismo euro no se cuente deducible en un
`scope` y no deducible en el otro.

## W4-IS-04 — `Lis_related_party_transactions` (arts. 16, 17 y 18)

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Límite de la deducibilidad de gastos financieros | `LisNetFinancialExpensesDeduction` | `scope` | Art. 16 |
| Integración de la diferencia entre valor de mercado y valor fiscal | `LisMarketValueIncome` | `scope` | Art. 17.5 |
| Reducción de capital y distribución de beneficios | `LisCapitalReductionIncome` | `scope` | Art. 17.6, 17.7 y 17.10 |
| Documentación de las operaciones vinculadas | `LisRelatedPartyDocumentation` | `scope` | Art. 18.3 |
| Presunción de valor de mercado de los servicios del socio profesional | `LisRelatedPartyProfessionalServices` | `scope` | Art. 18.6 |
| Reparto de la diferencia entre valor convenido y de mercado | `LisRelatedPartyDifferenceAllocation` | `scope` | Art. 18.11 |
| Gastos financieros netos del período | `net_financial_expenses` | `money` | Art. 16.1 |
| Beneficio operativo del ejercicio | `operating_profit` | `money` | Art. 16.1, párrafo tercero |
| Entidad de crédito o aseguradora | `entity_is_credit_institution_or_insurer` | `boolean` | Art. 16.6.a) |
| Período impositivo de extinción de la entidad | `period_is_entity_extinction` | `boolean` | Art. 16.6.b) |
| Deuda de adquisición no superior al 70 por ciento del precio | `acquisition_debt_at_most_70_percent_of_price` | `boolean` | Art. 16.5, párrafo tercero |
| Límite del 30 por ciento del beneficio operativo | `thirty_percent_limit` | `money` | Art. 16.1 |
| Umbral de 1 millón de euros prorrateado | `million_euro_limit` | `money` | Art. 16.1 y 16.4 |
| Límite aplicable a los gastos financieros netos | `applicable_financial_expense_limit` | `money` | Art. 16.1 (ADR 011 §4) |
| Gastos financieros netos deducibles | `deductible_net_financial_expenses` | `money` | Art. 16.1 |
| Gastos financieros netos no deducibles | `non_deductible_net_financial_expenses` | `money` | Art. 16.1 |
| Diferencia entre el límite y los gastos del período que se adiciona al límite de los cinco años siguientes | `unused_limit_to_carry_forward` | `money` | Art. 16.2 |
| Valor de mercado del elemento patrimonial | `market_value_of_element` | `money` | Art. 17.4 y 17.5 |
| Valor fiscal del elemento patrimonial | `tax_value_of_element` | `money` | Art. 17.5 |
| Renta integrada en la base imponible | `integrated_income` | `money` | Art. 17.5, 17.6 y 17.7 |
| Valor de mercado de los elementos recibidos | `market_value_of_element_received` | `money` | Art. 17.6 |
| Valor fiscal de la participación | `tax_value_of_participation` | `money` | Art. 17.6 |
| Reducción de capital con devolución de aportaciones | `capital_reduction_returns_contributions` | `boolean` | Art. 17.6 y 17.10 |
| Operación de transmisión de negocios | `transaction_is_business_transfer` | `boolean` | Art. 18.3, párrafo tercero, 2.º |
| Operación de transmisión de valores o participaciones | `transaction_is_share_transfer` | `boolean` | Art. 18.3, párrafo tercero, 3.º |
| Operación sobre inmuebles | `transaction_is_real_estate` | `boolean` | Art. 18.3, párrafo tercero, 4.º |
| Operación sobre activos intangibles | `transaction_is_intangible_asset` | `boolean` | Art. 18.3, párrafo tercero, 5.º |
| Entidad y contraparte en el mismo grupo de consolidación fiscal | `entity_and_counterparty_in_same_fiscal_group` | `boolean` | Art. 18.3, párrafo cuarto, a) |
| Operación de un contribuyente del IRPF en estimación objetiva con entidad vinculada | `objective_estimation_related_party_transaction` | `boolean` | Art. 18.3, párrafo tercero, 1.º |
| Procedencia del contenido simplificado de la documentación | `simplified_documentation_applicable` | `boolean` | Art. 18.3, párrafo segundo |
| Contenido simplificado exigible | `simplified_documentation_required` | `boolean` | Art. 18.3, párrafo segundo |
| Documentación específica exigible | `specific_documentation_required` | `boolean` | Art. 18.3, párrafo primero y cuarto |
| Importe de la contraprestación con la misma persona o entidad vinculada | `counterparty_transactions_amount` | `money` | Art. 18.3.d) |
| Proporción de ingresos por actividades profesionales | `professional_activity_income_share` | `decimal` | Art. 18.6.a) |
| Proporción de las retribuciones de los socios-profesionales sobre el resultado previo | `partners_remuneration_over_prior_result` | `decimal` | Art. 18.6.b) |
| Retribución de cada socio-profesional | `partner_remuneration_amount` | `money` | Art. 18.6.c) |
| Salario medio de los asalariados con funciones análogas | `average_salary_of_comparable_employees` | `money` | Art. 18.6.c) 2.º |
| Indicador Público de Renta de Efectos Múltiples | `public_multiple_income_indicator` | `money` | Art. 18.6.c) 2.º |
| Existencia de asalariados con funciones análogas | `comparable_employees_exist` | `boolean` | Art. 18.6.c) 2.º |
| Retribución mínima exigida a cada socio-profesional | `minimum_remuneration_per_partner` | `money` | Art. 18.6.c) 2.º |
| Presunción de valor de mercado aplicable | `market_value_presumption_applicable` | `boolean` | Art. 18.6 |
| Valor convenido por las partes | `agreed_value` | `money` | Art. 18.11 |
| Valor de mercado de la operación vinculada | `market_value` | `money` | Art. 18.1, 18.4 y 18.11 |
| Porcentaje de participación en la entidad | `participation_percentage` | `decimal` | Art. 18.11.a) y b) |
| Diferencia a favor del socio o partícipe | `difference_favouring_partner` | `money` | Art. 18.11.a) |
| Diferencia a favor de la entidad | `difference_favouring_entity` | `money` | Art. 18.11.b) |
| Retribución de fondos propios para la entidad | `own_funds_remuneration_amount` | `money` | Art. 18.11.a); art. 15.a) |
| Participación en beneficios para el socio | `partner_profit_distribution_amount` | `money` | Art. 18.11.a); art. 25.1 LIRPF |
| Utilidad percibida por el socio por su condición de socio | `partner_income_amount` | `money` | Art. 18.11.a); art. 25.1.d) LIRPF |
| Liberalidad para el socio | `partner_liberality_amount` | `money` | Art. 18.11.b); art. 15.e) |

## W4-IS-05 — `Lis_loss_offset` (art. 26)

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Base imponible negativa de un período anterior pendiente de compensación | `LisNegativeBaseCarryforward` | `structure` | Art. 26.1 |
| Compensación de bases imponibles negativas | `LisLossOffset` | `scope` | Art. 26.1 a 26.4 |
| Período impositivo en que se generó la base negativa | `generation_tax_year` | `integer` | Art. 26.1 y 26.5 |
| Importe pendiente de compensación | `pending_amount` | `money` | Art. 26.1 |
| Base imponible previa a la reserva de capitalización y a la compensación | `prior_taxable_base` | `money` | Art. 26.1 |
| Bases imponibles negativas pendientes | `pending_negative_bases` | `list of LisNegativeBaseCarryforward` | Art. 26.1 |
| Entidad de nueva creación del art. 29.1 | `entity_is_newly_created` | `boolean` | Art. 26.3 |
| Períodos con base imponible positiva como entidad de nueva creación | `positive_base_periods_as_new_entity` | `integer` | Art. 26.3 |
| Período impositivo de extinción de la entidad | `period_is_entity_extinction` | `boolean` | Art. 26.1, párrafo cuarto |
| Rentas por quitas o esperas de un acuerdo con los acreedores | `debt_waiver_income` | `money` | Art. 26.1, párrafo tercero |
| Adquisición de la mayoría del capital tras el período de la base negativa | `ownership_acquired_after_period_end` | `boolean` | Art. 26.4.a) |
| Participación previa del adquirente inferior al 25 por ciento | `acquirer_prior_participation_below_25_percent` | `boolean` | Art. 26.4.b) |
| Entidad sin actividad económica en los tres meses anteriores | `entity_inactive_three_months_before_acquisition` | `boolean` | Art. 26.4.c) 1.º |
| Entidad patrimonial | `entity_is_asset_holding` | `boolean` | Art. 26.4.c) 3.º; art. 5.2 |
| Total de bases imponibles negativas pendientes | `total_pending_negative_bases` | `money` | Art. 26.1 |
| Cifra de negocios de los doce meses anteriores | `net_turnover_previous_twelve_months` | `money` | DA 15.ª.1 |
| Porcentaje del límite de compensación | `offset_limit_rate` | `decimal` | Art. 26.1 y DA 15.ª.1 |
| Importe del límite porcentual de compensación | `percentage_limit` | `money` | Art. 26.1 y DA 15.ª.1 |
| Límite aplicable a la compensación | `applicable_offset_limit` | `money` | Art. 26.1 (ADR 011 §4) |
| Procedencia de la limitación | `offset_limit_applies` | `boolean` | Art. 26.1 y 26.3 |
| Compensación aplicada en el período | `applied_loss_offset` | `money` | Art. 26.1 |
| Bases imponibles negativas que quedan pendientes | `remaining_negative_bases` | `list of LisNegativeBaseCarryforward` | Art. 26.1 |

## W4-IS-06 — `Lis_tax_rate` (art. 29 y DT 44.ª)

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Tipo de gravamen | `LisTaxRate` | `scope` | Art. 29.1 y DT 44.ª.2 |
| Importe neto de la cifra de negocios del período impositivo inmediato anterior | `net_turnover_previous_period` | `money` | Art. 29.1; art. 101.2 y 101.3 |
| Entidad que cumple las previsiones del art. 101 | `entity_meets_article_101` | `boolean` | Art. 29.1; art. 101.1 |
| Entidad de nueva creación | `entity_is_newly_created` | `boolean` | Art. 29.1, párrafo quinto |
| Período ordinal de la entidad de nueva creación con base positiva | `positive_base_period_ordinal_as_new_entity` | `integer` | Art. 29.1, párrafo quinto |
| Entidad patrimonial | `entity_is_asset_holding_entity` | `boolean` | Art. 29.1, último párrafo; art. 5.2 |
| Límite del primer tramo de la escala (50.000 euros prorrateados) | `microenterprise_scale_first_limit` | `money` | Art. 29.1.a); DT 44.ª.2.a) |
| Procedencia de la escala de micropymes | `microenterprise_scale_applies` | `boolean` | Art. 29.1.a); DT 44.ª.2.a) |
| Procedencia del tipo de las entidades del art. 101 | `reduced_dimension_rate_applies` | `boolean` | Art. 29.1; DT 44.ª.2.b) |
| Procedencia del tipo de las entidades de nueva creación | `new_creation_rate_applies` | `boolean` | Art. 29.1, párrafo quinto |
| Tipo único aplicable a toda la base | `single_tax_rate` | `decimal` | Art. 29.1; DT 44.ª.2.b) |
| Procedencia del tipo único | `single_tax_rate_applies` | `boolean` | Art. 29.1 |
| Procedencia de la escala | `scale_applies` | `boolean` | Art. 29.1.a) |

## W4-IS-07 — `Lis_taxable_base` (arts. 10 y 11)

Spec recongelada el 2026-12-15 en su **revisión r4** por
`docs/ADR/038-recongelado-w4-is-07-renta-y-devengo.md` §17 (huella
`09e9e2410a170be1d3a8b4c0407da9df0a1ba10689d25671d53f57a601c53ad5`, revisión coordinada de `6353590828`, `6353591405` y `6353591963`). El
ticket publica el **núcleo determinista**: `LisTaxableBase` con wrapper de completitud,
`LisDeferredPriceOperation` (sin componente financiero, sin opción por el devengo y sin anticipo parcial) y
`LisAccountingImputation` **solo con la imputación temporal del art. 11.3.1.º**. El deterioro del art. 11.4,
párrafo cuarto, y las tres lecturas interpretativas restantes se modelan en `W4-IS-10`, bloqueado; la
reversión del art. 11.5 es `W4-IS-11`, bloqueado. Las salidas son **resultados discriminados**: estado
obligatorio y bloque `amounts` opcional, de modo que un estado no determinista no publica cifra. Los
nombres que la congelación anterior tenía para cobros, acumulados y estados sueltos
(`collected_instalments`, `collected_share`, `deferral_applies`, `imputable_income`,
`LisDeferredPriceInputStatus`, `income_not_yet_integrated`,
`expense_recorded_in_profit_and_loss_account`, `no_lower_taxation_evidence_periods`) ya no forman parte
del contrato, y en la r4 salen además `imputable_reversal_income`, `reversal_amount` y
`reversal_of_non_deductible_expense`, que pasan a `W4-IS-11`.

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Corrección del resultado contable por aplicación de los preceptos de la Ley | `LisTaxAdjustment` | `structure` | Art. 10.3 |
| Importe de la corrección, con su signo | `adjustment_amount` | `money` | Art. 10.3 |
| Concepto y determinación de la base imponible, con certificación de completitud | `LisTaxableBase` | `scope` | Art. 10.1 y 10.3; ADR 038 §17.2 |
| Operaciones a plazos o con precio aplazado (núcleo determinista) | `LisDeferredPriceOperation` | `scope` | Art. 11.4, párrafos primero a tercero |
| Inscripción contable de ingresos y gastos (solo imputación temporal) | `LisAccountingImputation` | `scope` | Art. 11.3.1.º; ADR 038 §17.3 |
| Resultado contable del ejercicio | `accounting_result` | `money` | Art. 10.3 |
| Correcciones al resultado contable | `tax_adjustments` | `list of LisTaxAdjustment` | Art. 10.3 |
| Compensación de bases imponibles negativas aplicada (la publica `W4-IS-05`) | `prior_period_loss_offset` | `money` | Art. 10.1; art. 26.1 |
| Certificación de que el agregado de correcciones está completo | `adjustments_certification` | `LisAdjustmentsCertification` | Art. 10.3; ADR 038 §17.2 |
| Agregado de correcciones certificado completo o incompleto | `LisAdjustmentsCertification` | `enumeration` (`AdjustmentsCertifiedComplete`, `AdjustmentsCertifiedIncomplete`) | Art. 10.3 |
| Acreditación del límite del art. 26.1 sobre la compensación aplicada | `loss_offset_limit_certification` | `LisLossOffsetLimitCertification` | Art. 10.1 y 26.1; ADR 025 §2 |
| Límite de la compensación acreditado o no | `LisLossOffsetLimitCertification` | `enumeration` (`LossOffsetLimitCertified`, `LossOffsetLimitNotCertified`) | Art. 26.1 |
| Estado del contrato de la base | `LisTaxableBaseStatus` | `enumeration` (`BaseDeterminedFromCertifiedInputs`, `AdjustmentsNotCertifiedComplete`, `LossOffsetLimitNotCertified`) | Art. 10.1 y 10.3; ADR 038 §17.2 |
| Base determinada con sus dos importes | `LisTaxableBaseAmounts` | `structure` | Art. 10.1 |
| Resultado de la base | `LisTaxableBaseOutcome` | `structure` | Art. 10.1 y 10.3 |
| Estado obligatorio de la base | `base_status` | `LisTaxableBaseStatus` | Art. 10.1; ADR 038 §17.2 |
| Importes de la base; `Absent` si el estado no es determinado | `amounts` | `optional of LisTaxableBaseAmounts` | Art. 10.1; ADR 038 §16.2 y §17.2 |
| Renta del período antes de la compensación (dentro de `LisTaxableBaseAmounts`) | `income_before_loss_offset` | `money` | Art. 10.1 |
| Pago sucesivo o único de una operación a plazos | `LisDeferredInstalment` | `structure` | Art. 11.4, párrafo segundo |
| Importe del pago | `instalment_amount` | `money` | Art. 11.4, párrafo segundo |
| Vencimiento del pago | `instalment_due_date` | `date` | Art. 11.4, párrafo segundo |
| Pagos de la operación, con su vencimiento | `instalments` | `list of LisDeferredInstalment` | Art. 11.4, párrafo segundo |
| Criterio de imputación que el núcleo puede afirmar | `LisImputationCriterion` | `enumeration` (`DueInstalmentsOfDeferredPrice`, `AccrualNotADeferredOperation`) | Art. 11.4, párrafo primero |
| Estado del contrato de la renta a plazos | `LisDeferredRentStatus` | `enumeration` (`DeterministicRentComputed`, `DeferredPriceInputsIncoherent`, `NotADeferredPriceOperation`, `FinancialComponentNotSeparable`, `AccrualElectionNotAccredited`, `PartialEarlyRealisationNotDeterminable`) | Art. 11.4; ADR 038 §12 y §16 |
| Importes del período de la operación a plazos | `LisDeferredRentAmounts` | `structure` | Art. 11.4 y arts. 10.1 y 10.3 |
| Renta imputable al período | `period_rent` | `money` | Art. 11.4, párrafo primero |
| Renta pendiente de integración | `pending_rent_not_integrated` | `money` | Art. 11.4, párrafo primero |
| Ajuste fiscal-contable de la renta a plazos (renta fiscal − contabilizada) | `tax_adjustment_amount` | `money` | Art. 10.1 y 10.3 |
| Resultado del contrato de la renta a plazos | `LisDeferredRentOutcome` | `structure` | Art. 11.4 |
| Estado del resultado de la renta a plazos | `outcome_status` | `LisDeferredRentStatus` | Art. 11.4; ADR 038 §16.2 |
| Importes del resultado; `Absent` si el estado no es determinista | `amounts` | `optional of LisDeferredRentAmounts` | Art. 11.4; ADR 038 §16.2 |
| Contraprestación total de la operación (denominador de la proporción) | `total_consideration` | `money` | Art. 11.4, párrafo primero |
| Renta de la operación que se imputa (no la contraprestación) | `operation_rent` | `money` | Art. 11.4, párrafo primero; art. 10.1 |
| Renta de la operación ya contabilizada en el período | `accounting_rent_in_period` | `money` | Art. 10.3 |
| Fecha de devengo de la operación (no la del art. 28) | `operation_accrual_date` | `date` | Art. 11.4, párrafo segundo |
| Fecha de vencimiento del último o único plazo | `last_or_only_instalment_due_date` | `date` | Art. 11.4, párrafo segundo |
| Cierre del período impositivo que se calcula | `period_end_date` | `date` | Arts. 27 y 28 |
| Cierre del período impositivo anterior | `previous_period_end_date` | `date` | Arts. 27 y 28 |
| El precio aplazado tiene componente financiero | `deferred_price_has_financial_component` | `boolean` | Art. 11.4; ADR 038 §12 O-1 |
| La entidad aplica el criterio del devengo | `entity_applies_accrual_criterion` | `boolean` | Art. 11.4, párrafo primero; ADR 038 §12 O-3 |
| Fecha del endoso, descuento o cobro anticipado | `early_realisation_date` | `optional of date` | Art. 11.4, párrafo tercero |
| El suceso alcanza a todos los importes aplazados | `early_realisation_covers_all_deferred_amounts` | `boolean` | Art. 11.4, párrafo tercero; ADR 038 §12 O-4 |
| El período entre devengo y vencimiento supera el año | `deferred_price_period_exceeds_one_year` | `boolean` | Art. 11.4, párrafo segundo |
| Cobros exigibles hasta el cierre del período | `due_instalments_through_period_end` | `money` | Art. 11.4, párrafo primero |
| Cobros exigibles hasta el cierre del período anterior | `due_instalments_through_previous_period_end` | `money` | Art. 11.4, párrafo primero |
| Proporción de la renta exigible hasta el cierre | `payable_share_through_period_end` | `decimal` | Art. 11.4, párrafo primero |
| Proporción de la renta exigible hasta el cierre anterior | `payable_share_through_previous_period_end` | `decimal` | Art. 11.4, párrafo primero |
| Renta imputable acumulada hasta el cierre del período | `rent_imputable_through_period_end` | `money` | Art. 11.4, párrafo primero |
| Renta imputable acumulada hasta el cierre anterior | `rent_imputable_through_previous_period_end` | `money` | Art. 11.4, párrafo primero |
| Registro contable del ingreso o del gasto | `LisAccountingRecord` | `enumeration` (`ProfitAndLossAccount`, `ReserveAccount`, `NotRecordedInAccounts`) | Art. 11.3.1.º, párrafo primero |
| El registro en reservas lo ampara una norma legal o reglamentaria | `reserve_account_backed_by_legal_or_regulatory_norm` | `boolean` | Art. 11.3.1.º, párrafo primero |
| El ítem es un gasto | `item_is_expense` | `boolean` | Art. 11.3.1.º, párrafo primero |
| Importe del ingreso o del gasto | `item_amount` | `money` | Art. 11.3.1.º |
| Fecha de devengo del ítem | `accrual_date` | `date` | Art. 11.3.1.º |
| Fecha de la imputación contable | `accounting_record_date` | `date` | Art. 11.3.1.º |
| Qué se integra en el período que se calcula | `LisImputationOutcome` | `enumeration` (`ImputedInPeriodByAccrual`, `ImputedInPeriodByAccountingRecord`, `ImputedInAnotherPeriod`, `ExpenseNotDeductible`) | Art. 11.3.1.º, párrafos primero y segundo |
| Comparación de cuotas de la prueba de no tributación inferior | `LisLowerTaxationComparison` | `structure` | Art. 11.3.1.º, párrafo segundo, in fine |
| Cierre del período comparado | `evidence_period_end` | `date` | Art. 11.3.1.º, párrafo segundo, in fine |
| Cuota del período por los apartados anteriores | `quota_under_preceding_apartados` | `money` | Art. 11.3.1.º, párrafo segundo, in fine |
| Cuota del período siguiendo el registro contable | `quota_under_accounting_record` | `money` | Art. 11.3.1.º, párrafo segundo, in fine |
| Comparaciones de cuotas que acreditan la prueba | `no_lower_taxation_evidence` | `list of LisLowerTaxationComparison` | Art. 11.3.1.º, párrafo segundo, in fine; ADR 038 §8.c |
| Resultado de la prueba de no tributación inferior | `LisLowerTaxationProof` | `enumeration` (`ProvenNoLowerTaxation`, `ProvenLowerTaxation`, `ProofNotAvailable`) | Art. 11.3.1.º, párrafo segundo, in fine |
| Motivo por el que la excepción del registro se aplica o no | `LisAccountingRecordExceptionStatus` | `enumeration` (`AccountingRecordExceptionNotApplicable`, `AccountingRecordExceptionApplied`, `AccountingRecordExceptionRejectedLowerTaxation`, `AccountingRecordExceptionRejectedProofNotAvailable`) | Art. 11.3.1.º, párrafo segundo |
| Determinación del período del ordinal 2.º (calificación e importes juntos) | `LisAccountingImputationDetermination` | `structure` | Art. 11.3.1.º |
| Calificación e importes; `Absent` si el estado no es determinista | `determination` | `optional of LisAccountingImputationDetermination` | Art. 11.3.1.º; ADR 038 §16.2 |
| Gasto deducible del período | `deductible_expense` | `money` | Art. 11.3.1.º |
| Ingreso integrable del período | `integrable_income` | `money` | Art. 11.3.1.º |
| Estado del contrato del ordinal 2.º | `LisAccountingImputationStatus` | `enumeration` (`ImputationDetermined`, `ImputationDatesIncoherent`) | Art. 11.3.1.º; ADR 038 §16.2 |
| Resultado del ordinal 2.º | `LisAccountingImputationOutcome` | `structure` | Art. 11.3.1.º |
| Elemento amortizable libremente o de forma acelerada | `freely_or_accelerated_depreciable_asset` | `boolean` | Art. 11.3.1.º |

Los scopes y estructuras del deterioro del art. 11.4, párrafo cuarto
(`LisDeferredInstalmentCreditImpairment`), del componente financiero (O-1), de la opción por el devengo
(O-3) y del anticipo parcial (O-4) **no se congelan todavía**: viven en `W4-IS-10`, con
`contract_state: bloqueado` y sin `catala_metadata`, y no forman parte de este contrato. La reversión del
art. 11.5 tampoco forma parte de este contrato: su propuesta de nombres está en la sección de `W4-IS-11`.

## W4-IS-11 (**propuesta**, sin ticket congelado) — `Lis_non_deductible_expense_reversal` (art. 11.5)

Filas que introduce el contrato escrito en `docs/ADR/039-propuesta-techo-y-reversion.md` §3, adaptado a
estado obligatorio y bloque de importes `optional`. **Ninguna está en `src/`**: el ticket existe en
`docs/wave4_backlog/sociedades.json` con `contract_state: bloqueado` y sin `catala_metadata`, y el nombre
`LisNonDeductibleExpenseReversal` es una propuesta al Planner.

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Estado de la evidencia del gasto de origen de una reversión | `LisReversalOriginEvidence` | `enumeration` | Art. 11.5 |
| La clase del gasto decide por sí sola que no era deducible | `ReversalOriginDeterminedByExpenseClass` | constructor | Art. 15, letras sin hechos ni límites |
| El llamador acredita lo deducido y lo no deducido en origen | `ReversalOriginEvidenced` | constructor | Art. 11.5 |
| No hay evidencia del gasto de origen | `ReversalOriginNotAvailable` | constructor | Art. 11.5 |
| La evidencia de origen no cuadra con sus propios importes | `ReversalOriginInconsistent` | constructor | Art. 11.5 |
| Parte del gasto de origen a la que se imputa la reversión | `LisReversalAttribution` | `enumeration` | Art. 11.5 |
| Reversión de la parte que se dedujo | `AttributedToDeductedPart` | constructor | Art. 11.5 (a contrario) |
| Reversión de la parte que no se dedujo | `AttributedToNonDeductedPart` | constructor | Art. 11.5 |
| Reversión que alcanza a las dos partes | `AttributedToBothParts` | constructor | Art. 11.5 |
| Reversión parcial cuya correspondencia no se puede acreditar | `AttributionNotTraceable` | constructor | Art. 11.5 (silencio del texto) |
| Gasto de origen y lo que en su día resultó deducible | `LisReversalOrigin` | `structure` | Art. 11.5 |
| Importe del gasto de origen | `origin_expense_amount` | `money` | Art. 11.5 |
| Importe que se dedujo en el período de origen | `origin_deducted_amount` | `money` | Art. 11.5 |
| Importe que no se dedujo en el período de origen | `origin_non_deducted_amount` | `money` | Art. 11.5 |
| Techo de la deducción de origen (art. 15.l) | `origin_deduction_cap` | `money` | Art. 15.l) |
| Reversiones anteriores ya atribuidas a la parte deducida | `already_reversed_deducted_amount` | `money` | Art. 11.5 |
| Reversiones anteriores ya atribuidas a la parte no deducida | `already_reversed_non_deducted_amount` | `money` | Art. 11.5 |
| Evidencia de origen que acompaña a la partida | `origin_evidence` | `LisReversalOriginEvidence` | Art. 11.5 |
| Reversión del período con su gasto de origen | `LisExpenseReversal` | `structure` | Art. 11.5 |
| Importe de la reversión, con el signo del abono | `reversal_amount` | `money` | Art. 11.5 |
| Clase del gasto de origen de la reversión | `reversal_expense_class` | `LisNonDeductibleExpenseClass` | Art. 15, letras |
| Atribución de la reversión a una parte del gasto de origen | `reversal_attribution` | `LisReversalAttribution` | Art. 11.5 |
| Gasto de origen al que corresponde la reversión | `origin` | `LisReversalOrigin` | Art. 11.5 |
| Estado del reparto de la reversión | `LisReversalDeterminationStatus` | `enumeration` | Art. 11.5 |
| El reparto se ha podido determinar | `ReversalDetermined` | constructor | Art. 11.5 |
| Bloqueado por falta de evidencia de origen | `ReversalBlockedByMissingOriginEvidence` | constructor | Art. 11.5 |
| Bloqueado por atribución no trazable | `ReversalBlockedByUntraceableAttribution` | constructor | Art. 11.5 |
| Bloqueado por importes incoherentes | `ReversalBlockedByInconsistentAmounts` | constructor | Art. 11.5 |
| Partes del abono, solo cuando el reparto está determinado | `LisReversalAmounts` | `structure` | Art. 11.5 |
| Parte de la reversión que no se integra en la base imponible | `non_integrated_reversal_amount` | `money` | Art. 11.5 |
| Parte de la reversión que queda en el resultado contable | `integrable_reversal_amount` | `money` | Arts. 10.3 y 11.5 |
| Resultado del reparto, con estado obligatorio | `LisReversalOutcome` | `structure` | Art. 11.5 |
| Estado del reparto (salida) | `reversal_status` | `LisReversalDeterminationStatus` | Art. 11.5 |
| Importes del reparto; `Absent` si el estado no es determinado | `amounts` | `optional of LisReversalAmounts` | Art. 11.5; ADR 039 §3.1 |

**Sustitución, no convivencia.** Las dos filas que `W4-IS-07` tenía para la reversión
(`reversal_of_non_deductible_expense` como `boolean` e `imputable_reversal_income` como `money`) quedan
**retiradas** en la r4: el booleano no puede expresar una reversión parcial ni una con reversiones previas,
y el importe pasa a publicarlo `non_integrated_reversal_amount`, con `W4-IS-11` como único dueño.

## W4-IS-08 — `Lis_instalment_payment` (art. 40)

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Obligación de efectuar el pago fraccionado y modalidad aplicable | `LisInstalmentPaymentObligation` | `scope` | Art. 40.1 y 40.3 |
| Pago fraccionado sobre la cuota íntegra del último período | `LisPriorPeriodInstalmentPayment` | `scope` | Art. 40.2 |
| Pago fraccionado sobre la base imponible del período | `LisPeriodInstalmentPayment` | `scope` | Art. 40.3 |
| Entidad a la que se refieren los apartados 4 y 5 del art. 29 | `entity_under_article_29_4_or_5` | `boolean` | Art. 40.1, párrafo segundo |
| Cifra de negocios de los doce meses anteriores | `net_turnover_previous_twelve_months` | `money` | Art. 40.3, párrafo sexto |
| Opción por la modalidad del art. 40.3 ejercida en la declaración censal | `period_instalment_option_exercised` | `boolean` | Art. 40.3, párrafo cuarto |
| Obligación de efectuar el pago | `instalment_payment_required` | `boolean` | Art. 40.1 |
| Modalidad del art. 40.3 obligatoria | `period_instalment_modality_compulsory` | `boolean` | Art. 40.3, párrafo sexto |
| Modalidad del art. 40.3 aplicable | `period_instalment_modality_applies` | `boolean` | Art. 40.3 |
| Deducciones y bonificaciones del último período | `prior_period_deductions_and_bonuses` | `money` | Art. 40.2 |
| Retenciones e ingresos a cuenta del último período | `prior_period_withholdings_and_payments_on_account` | `money` | Art. 40.2 |
| Base del pago fraccionado del art. 40.2 | `instalment_payment_base` | `money` | Art. 40.2 |
| Base imponible de los 3, 9 u 11 primeros meses | `partial_period_taxable_base` | `money` | Art. 40.3, párrafo primero |
| Tipo de gravamen aplicable (entrada) | `applicable_tax_rate` | `decimal` | Art. 40.3; art. 29 |
| Bonificaciones del período | `period_bonuses` | `money` | Art. 40.3, párrafo quinto |
| Retenciones e ingresos a cuenta del período | `withholdings_and_payments_on_account` | `money` | Art. 40.3, párrafo quinto |
| Pagos fraccionados previos del período | `prior_instalments_of_the_period` | `money` | Art. 40.3, párrafo quinto |
| Cinco séptimos del tipo, redondeados por defecto a puntos enteros | `instalment_percentage` | `decimal` | Art. 40.3, párrafo quinto |
| Cuota del pago fraccionado antes de las minoraciones | `gross_instalment_payment` | `money` | Art. 40.3, párrafo quinto |

## Notas para el Integrador

- **`taxable_base` es polisémico.** En `docs/GLOSSARY.md` §5 el identificador `taxable_base`
  significa «base liquidable del tipo de renta de que se trate» (arts. 80.2 LIRPF) en
  `Beckham_regime` y `Differential_deductions`; en la Oleada 4B es la **base imponible del Impuesto
  sobre Sociedades** (art. 10.1 LIS), que no es una base liquidable y no se minora con el mínimo
  ni con reducciones del IRPF. Se propone mantener el identificador en los dos sentidos y dejar el
  significado al módulo que lo publica, porque ningún `scope` de esta oleada consume el del IRPF ni
  al contrario; si el Integrador prefiere desambiguarlo, el nombre que este Planner propone para el
  de sociedades es `taxable_base` en el módulo y `lis_taxable_base` en el contrato del `engine/`.
- **`million_euro_limit` se repite en dos módulos** (`LisNetFinancialExpensesDeduction` y
  `LisLossOffset`) con el mismo significado legal —«En todo caso … 1 millón de euros»— y el mismo
  prorrateo, pero con límites distintos: no es un campo compartido y cada módulo lo calcula.
- **Términos reutilizados del glosario, sin redefinir:** `accrual_date` (fecha de devengo, arts. 12
  y 13 LIRPF, aquí art. 28 LIS), `taxable_base` (con la salvedad de la nota anterior), `money`,
  `decimal`, `integer`, `boolean`, `date` y la familia de `Fiscal_math` (`ScaleBracket`,
  `bracket_floor`, `bracket_width`, `applicable_rate`, `ProgressiveScale`).
- **Dos nombres distintos para la cifra de negocios, y es a propósito:** `net_turnover_amount`
  es la «cifra de negocios del período impositivo» del art. 15.e) y `net_turnover_previous_period`
  la del «período impositivo inmediato anterior» del art. 29.1, que puede ser otro importe. Ni
  uno ni otro figuran todavía en `docs/GLOSSARY.md` y se proponen aquí.
- **Nombres de la enumeración de amortizaciones.** Los 33 constructores traducen literalmente la
  columna «Tipo de elemento» de la tabla del art. 12.1.a); las filas de cabecera no generan
  constructor porque no llevan coeficiente ni período (ADR 011 §10).
