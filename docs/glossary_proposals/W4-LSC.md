# W4-LSC — Ley de Sociedades de Capital (Oleada 4D)

Términos nuevos que introducen los ocho módulos de la Oleada 4D, en el formato de `docs/GLOSSARY.md`
(término BOE | identificador Catala | tipo | artículo). Los identificadores son los de la
`catala-metadata` congelada en `docs/wave4_backlog/lsc.json`; las etiquetas de regla (`label`) son
locales del módulo y no forman parte de ningún contrato `produces`/`consumes`.

Tipos nativos (`money`, `decimal`, `integer`, `boolean`, `date`) no se redefinen y no se repiten en
las tablas. Ningún tipo de `src/core/fiscal_types.catala_en.md` ni de `Fiscal_math` se declara en
esta oleada: la LSC no tiene devengo propio ni escalas de gravamen.

## Términos transversales de la oleada

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Capital social | `share_capital` | `money` | arts. 4, 146, 273.2, 274.1, 327 y 363.1.e) |
| Patrimonio neto | `net_assets` | `money` | arts. 273.2, 327 y 363.1.e) |
| Beneficio del ejercicio | `profit_of_the_year` | `money` | arts. 4.1, 273.1 y 274.1 |
| Dotación de la reserva legal | `legal_reserve_endowment` | `money` | art. 274.1 |
| Beneficio distribuible a los socios | `distributable_profit` | `money` | arts. 273.2 y 218.2 |
| Reservas de libre disposición | `freely_disposable_reserves` | `money` | art. 273.2 |
| Pérdidas de ejercicios anteriores | `prior_years_losses` | `money` | arts. 273.2 y 277.b) |
| Capital social mínimo legal | `minimum_share_capital` | `money` | arts. 4.1 y 4.2 |
| Sociedad de responsabilidad limitada (frente a anónima) | `is_limited_liability_company` | `boolean` | arts. 4.1, 218.2, 275.1 y 275.2 |

## W4-LSC-01 — `Lsc_minimum_capital` (arts. 4 y 5 LSC)

### Enumeración, estructura y scopes

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Capital social mínimo | `LscMinimumShareCapital` | `scope` | arts. 4.1 y 4.2 |
| Prohibición de capital inferior al mínimo legal | `LscCapitalBelowLegalMinimum` | `scope` | art. 5 |
| Reglas del capital inferior a tres mil euros | `LscSubMinimumCapitalRules` | `scope` | art. 4.1 |

### Campos

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Capital social mínimo legal | `minimum_share_capital` | `money` | arts. 4.1 y 4.2 |
| Capital inferior al mínimo legal | `capital_below_legal_minimum` | `boolean` | art. 5 |
| Reglas del capital inferior a tres mil euros aplicables | `sub_minimum_capital_rules_apply` | `boolean` | art. 4.1 |
| Dotación de las reservas obligatorias | `mandatory_reserve_endowment` | `money` | arts. 4.1, 274.1 y 277.b) |
| Responsabilidad solidaria de los socios en la liquidación | `partners_solidary_liability_amount` | `money` | art. 4.1 |
| Sociedad de responsabilidad limitada (frente a anónima) | `is_limited_liability_company` | `boolean` | arts. 4.1, 218.2, 275.1 y 275.2 |
| Capital social suscrito | `subscribed_capital` | `money` | art. 5 |
| Reducción como consecuencia del cumplimiento de una ley | `consequence_of_legal_compliance` | `boolean` | arts. 5 y 363.1.f) |
| Capital social | `share_capital` | `money` | arts. 4, 146, 273.2, 274.1, 327 y 363.1.e) |
| Beneficio del ejercicio | `profit_of_the_year` | `money` | arts. 4.1, 273.1 y 274.1 |
| Saldo de la reserva legal | `legal_reserve_balance` | `money` | arts. 274 y 326 |
| Patrimonio insuficiente para atender las obligaciones sociales en la liquidación | `equity_insufficient_to_meet_social_obligations` | `boolean` | art. 4.1 |
## W4-LSC-02 — `Lsc_legal_reserve` (arts. 274 y 326 LSC)

### Enumeración, estructura y scopes

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Dotación de la reserva legal | `LscLegalReserveEndowment` | `scope` | art. 274.1 |
| Disponibilidad de la reserva legal | `LscLegalReserveAvailability` | `scope` | art. 274.2 |
| Reserva legal tras la reducción de capital | `LscLegalReserveAfterCapitalReduction` | `scope` | art. 326 |

### Campos

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Dotación de la reserva legal | `legal_reserve_endowment` | `money` | art. 274.1 |
| Límite de la reserva legal (veinte por ciento del capital) | `legal_reserve_ceiling` | `money` | art. 274.1 |
| Reserva legal que ya alcanza el límite | `legal_reserve_reaches_ceiling` | `boolean` | art. 274.1 |
| Reserva legal por debajo del límite | `legal_reserve_within_ceiling` | `boolean` | art. 274.2 |
| Reservas disponibles exigidas por el precepto | `available_reserves_required` | `money` | arts. 273.3 y 274.2 |
| Reserva legal aplicable a la compensación de pérdidas | `legal_reserve_usable_for_losses` | `money` | art. 274.2 |
| Reserva legal exigida tras la reducción de capital | `legal_reserve_required_after_reduction` | `money` | art. 326 |
| Condición de la reserva legal para repartir dividendos | `legal_reserve_condition_met` | `boolean` | art. 326 |
| Beneficio del ejercicio | `profit_of_the_year` | `money` | arts. 4.1, 273.1 y 274.1 |
| Capital social | `share_capital` | `money` | arts. 4, 146, 273.2, 274.1, 327 y 363.1.e) |
| Saldo de la reserva legal | `legal_reserve_balance` | `money` | arts. 274 y 326 |
| Reservas disponibles del balance | `available_reserves` | `money` | arts. 273.3 y 274.2 |
| Pérdidas a compensar con cargo a reservas | `losses_to_be_offset` | `money` | art. 274.2 |
| Capital social ya reducido | `new_share_capital` | `money` | art. 326 |
## W4-LSC-03 — `Lsc_dividend_distribution` (arts. 273 y 275 LSC)

### Enumeración, estructura y scopes

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Límite del reparto de dividendos | `LscDividendDistributionLimit` | `scope` | arts. 273.2 y 273.3 |
| Reservas disponibles frente a gastos de investigación y desarrollo | `LscResearchAndDevelopmentDistributionLimit` | `scope` | art. 273.3 |
| Prorrata de la distribución de dividendos | `LscDividendDistribution` | `scope` | art. 275 |

### Campos

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Beneficio distribuible a los socios | `distributable_profit` | `money` | arts. 273.2 y 218.2 |
| Beneficio destinado a compensar pérdidas anteriores | `profit_applied_to_prior_years_losses` | `money` | art. 273.2 |
| Patrimonio neto resultante del reparto | `net_assets_after_distribution` | `money` | art. 273.2 |
| Reservas disponibles exigidas por el precepto | `available_reserves_required` | `money` | arts. 273.3 y 274.2 |
| Distribución de beneficios permitida | `distribution_permitted` | `boolean` | art. 273.3 |
| Dividendo que corresponde al socio | `partner_dividend` | `money` | arts. 275.1 y 275.2 |
| Beneficio del ejercicio | `profit_of_the_year` | `money` | arts. 4.1, 273.1 y 274.1 |
| Reservas de libre disposición | `freely_disposable_reserves` | `money` | art. 273.2 |
| Dotación de la reserva legal | `legal_reserve_endowment` | `money` | art. 274.1 |
| Patrimonio neto | `net_assets` | `money` | arts. 273.2, 327 y 363.1.e) |
| Capital social | `share_capital` | `money` | arts. 4, 146, 273.2, 274.1, 327 y 363.1.e) |
| Pérdidas de ejercicios anteriores | `prior_years_losses` | `money` | arts. 273.2 y 277.b) |
| Beneficios imputados directamente al patrimonio neto (no distribuibles) | `profit_directly_recognised_in_net_assets` | `money` | art. 273.2 |
| Gastos de investigación y desarrollo del activo del balance | `research_and_development_assets` | `money` | art. 273.3 |
| Reservas disponibles del balance | `available_reserves` | `money` | arts. 273.3 y 274.2 |
| Importe acordado a repartir | `distributed_amount` | `money` | art. 275 |
| Sociedad de responsabilidad limitada (frente a anónima) | `is_limited_liability_company` | `boolean` | arts. 4.1, 218.2, 275.1 y 275.2 |
| Participación del socio en el capital social | `partner_share_in_share_capital` | `decimal` | art. 275.1 |
| Proporción del capital desembolsada por el accionista | `partner_paid_in_share` | `decimal` | art. 275.2 |
## W4-LSC-04 — `Lsc_interim_dividend` (art. 277 LSC)

### Enumeración, estructura y scopes

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Máximo de las cantidades a cuenta de dividendos | `LscInterimDividendMaximum` | `scope` | art. 277.b) |
| Requisitos de las cantidades a cuenta | `LscInterimDividendRequirement` | `scope` | art. 277 |

### Campos

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Cuantía máxima de la cantidad a cuenta | `interim_dividend_maximum` | `money` | art. 277.b) |
| Cantidad a cuenta admisible | `interim_dividend_admissible` | `boolean` | art. 277 |
| Exceso de la cantidad a cuenta sobre el máximo | `interim_dividend_excess` | `money` | art. 277.b) |
| Resultados obtenidos desde el fin del último ejercicio | `results_since_last_financial_year_end` | `money` | art. 277.b) |
| Pérdidas de ejercicios anteriores | `prior_years_losses` | `money` | arts. 273.2 y 277.b) |
| Dotación de las reservas obligatorias | `mandatory_reserve_endowment` | `money` | arts. 4.1, 274.1 y 277.b) |
| Estimación del impuesto a pagar sobre los resultados | `estimated_tax_payable` | `money` | art. 277.b) |
| Cantidad a cuenta que se propone distribuir | `interim_dividend_amount` | `money` | art. 277 |
| Acuerdo de la junta general o de los administradores | `agreed_by_general_meeting_or_directors` | `boolean` | art. 277 |
| Estado contable de liquidez suficiente | `sufficient_liquidity_statement` | `boolean` | art. 277.a) |
## W4-LSC-05 — `Lsc_director_remuneration` (arts. 217 y 249 LSC)

### Enumeración, estructura y scopes

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Concepto retributivo del sistema de remuneración | `LscDirectorRemunerationConcept` | `enumeración de 7 constructores` | art. 217.2 |
| Retribución de un administrador por concepto | `LscDirectorRemunerationItem` | `estructura` | art. 217.2 |
| Gratuidad del cargo de administrador | `LscDirectorRemunerationRegime` | `scope` | art. 217.1 |
| Máximo de la remuneración anual del conjunto de administradores | `LscDirectorRemunerationMaximum` | `scope` | art. 217.3 |
| Contrato del consejero con funciones ejecutivas | `LscExecutiveDirectorContract` | `scope` | arts. 249.3 y 249.4 |

### Campos

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Carácter gratuito del cargo de administrador | `office_is_gratuitous` | `boolean` | art. 217.1 |
| Remuneración anual total del conjunto de los administradores | `total_annual_remuneration` | `money` | art. 217.3 |
| Remuneración que excede del máximo aprobado por la junta | `excess_remuneration` | `money` | art. 217.3 |
| Remuneración dentro del máximo aprobado | `remuneration_within_approved_maximum` | `boolean` | art. 217.3 |
| Retribución percibible por funciones ejecutivas | `payable_executive_remuneration` | `money` | art. 249.4 |
| Retribución no prevista en el contrato del consejero | `non_contractual_remuneration` | `money` | art. 249.4 |
| Sistema de remuneración establecido en los estatutos | `remuneration_system_set_in_bylaws` | `boolean` | art. 217.1 |
| Importe máximo de la remuneración anual del conjunto de los administradores aprobado por la junta | `annual_maximum_approved_by_general_meeting` | `money` | art. 217.3 |
| Retribuciones devengadas por cada administrador en su condición de tal | `directors_remuneration` | `list of LscDirectorRemunerationItem` | art. 217.2 |
| Contrato aprobado previamente por el consejo | `contract_approved_by_the_board` | `boolean` | art. 249.3 |
| Retribución por el desempeño de funciones ejecutivas | `executive_functions_remuneration` | `money` | art. 249.4 |
| Cuantía prevista en el contrato de funciones ejecutivas | `amount_provided_in_contract` | `money` | art. 249.4 |
| Importe devengado por los conceptos que el contrato no prevé | `unforeseeable_concepts_remuneration` | `money` | art. 249.4, párrafo primero |
| Conformidad del contrato con la política de retribuciones | `contract_conforms_to_remuneration_policy` | `boolean` | art. 249.4, párrafo último |

Campos de la estructura (`data`), que no son entradas ni salidas de ningún scope:

- `concept` (`LscDirectorRemunerationConcept`) — art. 217.2.
- `amount` (`money`) — art. 217.2.

> **Recongelación del 2026-12-15 (ADR 045).** `all_concepts_provided_in_contract` sale de esta lista:
> el booleano no tenía consecuencia aritmética y su lugar lo ocupa el importe devengado por los
> conceptos no previstos (`unforeseeable_concepts_remuneration`), que es el hecho del art. 249.4 con
> cifra. Entra además `contract_conforms_to_remuneration_policy`, la conformidad con la política de
> retribuciones. Se retira el `internal non_contractual_amount`, que ninguna salida leía.

## W4-LSC-06 — `Lsc_profit_sharing_remuneration` (arts. 218 y 219 LSC)

### Enumeración, estructura y scopes

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Porcentaje de participación en beneficios | `LscDirectorProfitSharingPercentage` | `scope` | arts. 218.1 y 218.2 |
| Importe de la participación en beneficios | `LscDirectorProfitSharingAmount` | `scope` | arts. 218.2 y 218.3 |
| Retribución en acciones u opciones | `LscShareBasedDirectorRemuneration` | `scope` | art. 219 |

### Campos

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Porcentaje de participación en beneficios aplicable | `percentage_applicable` | `decimal` | art. 218.1 |
| Porcentaje que excede del máximo estatutario o legal | `statutory_maximum_exceeded` | `boolean` | art. 218.2 |
| Dividendo preferente del cuatro por ciento del valor nominal | `priority_dividend_amount` | `money` | art. 218.3 |
| Participación del administrador en los beneficios | `profit_sharing_amount` | `money` | arts. 218.2 y 218.3 |
| Sistema de retribución en acciones aplicable | `share_based_remuneration_applicable` | `boolean` | art. 219 |
| Acciones que exceden del acuerdo de la junta | `shares_exceeding_agreement` | `integer` | art. 219.2 |
| Sociedad de responsabilidad limitada (frente a anónima) | `is_limited_liability_company` | `boolean` | arts. 4.1, 218.2, 275.1 y 275.2 |
| Porcentaje máximo de participación fijado por los estatutos | `statutory_maximum_percentage` | `decimal` | art. 218.1 |
| Porcentaje aplicable determinado por la junta general | `general_meeting_percentage` | `decimal` | art. 218.1 |
| Beneficio distribuible a los socios | `distributable_profit` | `money` | arts. 273.2 y 218.2 |
| Dotación de la reserva legal | `legal_reserve_endowment` | `money` | art. 274.1 |
| Dotación de la reserva estatutaria | `statutory_reserve_endowment` | `money` | art. 218.3 |
| Valor nominal de las acciones | `nominal_share_value` | `money` | art. 218.3 |
| Tipo estatutario más alto del dividendo preferente | `statutory_preferential_dividend_percentage` | `decimal` | art. 218.3 |
| Retribución en acciones prevista en los estatutos | `share_based_remuneration_set_in_bylaws` | `boolean` | art. 219.1 |
| Acuerdo de la junta general de accionistas | `general_meeting_agreement` | `boolean` | art. 219.1 |
| Número máximo de acciones que se pueden asignar en el ejercicio | `maximum_shares_agreed` | `integer` | art. 219.2 |
| Acciones asignadas en el ejercicio por el sistema de retribución | `shares_assigned_in_the_year` | `integer` | art. 219.2 |
## W4-LSC-07 — `Lsc_own_shares` (arts. 140, 146 y 148 LSC)

### Enumeración, estructura y scopes

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Supuesto de adquisición derivativa de la sociedad limitada | `LscOwnSharesAcquisitionCase` | `enumeración de 4 constructores` | art. 140.1 |
| Supuestos de autocartera de la sociedad limitada | `LscLimitedLiabilityOwnSharesAcquisition` | `scope` | art. 140 |
| Límite de autocartera de la sociedad anónima | `LscPublicLimitedOwnSharesLimit` | `scope` | art. 146 |
| Duración de la autorización de autocartera | `LscOwnSharesAuthorisationDuration` | `scope` | art. 146.1.a) |
| Reserva indisponible por autocartera | `LscOwnSharesIndisposableReserve` | `scope` | art. 148.c) |

### Campos

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Adquisición derivativa permitida | `acquisition_permitted` | `boolean` | art. 140.1 |
| Nulidad de pleno derecho de la adquisición no permitida | `acquisition_null` | `boolean` | art. 140.2 |
| Patrimonio neto definido por el art. 146.1.b), párrafo segundo | `net_assets_for_acquisition` | `money` | art. 146.1.b) |
| Límite del valor nominal de las acciones propias (veinte por ciento) | `own_shares_nominal_limit` | `money` | art. 146.2 |
| Patrimonio neto suficiente para la adquisición | `net_assets_condition_met_for_acquisition` | `boolean` | art. 146.1.b) |
| Adquisición de acciones propias permitida | `own_shares_acquisition_permitted` | `boolean` | arts. 146.1 y 146.2 |
| Fecha de fin de la autorización | `authorisation_end_date` | `date` | art. 146.1.a) |
| Adquisición dentro del plazo de la autorización | `acquisition_within_authorisation` | `boolean` | art. 146.1.a) |
| Reserva indisponible por autocartera de la dominante | `indisposable_reserve_amount` | `money` | art. 148.c) |
| Supuesto de adquisición derivativa del art. 140.1 | `acquisition_case` | `LscOwnSharesAcquisitionCase` | art. 140.1 |
| Autorización de la junta general | `authorised_by_general_meeting` | `boolean` | art. 140.1.d) |
| Adquisición con cargo a beneficios o reservas de libre disposición | `charged_to_profits_or_freely_disposable_reserves` | `boolean` | art. 140.1.d) |
| Participaciones de socio separado o excluido, restringidas o adquiridas mortis causa | `separated_excluded_or_restricted_shareholding` | `boolean` | art. 140.1.d) |
| Patrimonio neto calificado como tal conforme a los criterios de las cuentas anuales | `equity_recognised_in_annual_accounts` | `money` | art. 146.1.b) |
| Beneficios imputados directamente al patrimonio neto | `profit_directly_recognised_in_equity` | `money` | art. 146.1.b) |
| Capital social suscrito no exigido | `uncalled_subscribed_capital` | `money` | art. 146.1.b) |
| Nominal y primas de emisión del capital suscrito registrados como pasivo | `nominal_and_share_premium_recorded_as_liability` | `money` | art. 146.1.b) |
| Capital social | `share_capital` | `money` | arts. 4, 146, 273.2, 274.1, 327 y 363.1.e) |
| Reservas legal o estatutariamente indisponibles | `legal_and_statutory_indisposable_reserves` | `money` | art. 146.1.b) |
| Valor nominal de las acciones o participaciones que se pretende adquirir | `acquired_own_shares_nominal_value` | `money` | art. 146.2 |
| Valor nominal de las acciones propias ya poseídas | `prior_own_shares_nominal_value` | `money` | art. 146.2 |
| Valor nominal de las acciones propias del grupo | `group_own_shares_nominal_value` | `money` | art. 146.2 |
| Fecha del acuerdo de autorización de la junta general | `authorisation_date` | `date` | art. 146.1.a) |
| Fecha de la adquisición proyectada | `acquisition_date` | `date` | art. 146.1.a) |
| Importe de las participaciones o acciones de la dominante computado en el activo | `parent_shares_amount_in_assets` | `money` | art. 148.c) |
| Participaciones o acciones propias que aún se mantienen | `shares_still_held` | `boolean` | art. 148.c) |
## W4-LSC-08 — `Lsc_losses_and_dissolution` (arts. 327 y 363 LSC)

### Enumeración, estructura y scopes

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Reducción obligatoria por pérdidas | `LscMandatoryCapitalReduction` | `scope` | art. 327 |
| Disolución por pérdidas | `LscDissolutionByLosses` | `scope` | art. 363.1.e) |
| Disolución por capital inferior al mínimo legal | `LscDissolutionByCapitalBelowLegalMinimum` | `scope` | art. 363.1.f) |

### Campos

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Umbral de patrimonio neto de la reducción obligatoria | `mandatory_reduction_threshold` | `money` | art. 327 |
| Reducción de capital procedente y obligatoria | `mandatory_capital_reduction_due` | `boolean` | art. 327 |
| Umbral de patrimonio neto de la causa de disolución por pérdidas | `dissolution_threshold` | `money` | art. 363.1.e) |
| Disolución procedente por pérdidas | `dissolution_by_losses_due` | `boolean` | art. 363.1.e) |
| Disolución procedente por capital por debajo del mínimo legal | `dissolution_by_capital_below_minimum_due` | `boolean` | art. 363.1.f) |
| Sociedad anónima | `is_public_limited_company` | `boolean` | art. 327 |
| Capital social | `share_capital` | `money` | arts. 4, 146, 273.2, 274.1, 327 y 363.1.e) |
| Patrimonio neto | `net_assets` | `money` | arts. 273.2, 327 y 363.1.e) |
| Ejercicio social transcurrido sin recuperar el patrimonio neto | `financial_year_elapsed_without_recovery` | `boolean` | art. 327 |
| Capital aumentado o reducido en la medida suficiente | `capital_modified_to_sufficient_amount` | `boolean` | art. 363.1.e) |
| Procedencia de la declaración de concurso | `insolvency_proceedings_applicable` | `boolean` | art. 363.1.e) |
| Capital social mínimo legal | `minimum_share_capital` | `money` | arts. 4.1 y 4.2 |
| Reducción como consecuencia del cumplimiento de una ley | `consequence_of_legal_compliance` | `boolean` | arts. 5 y 363.1.f) |
## Notas para el Integrador

- **`share_capital` es nuevo en el vocabulario y no es `capital_social` de ninguna otra oleada.**
  Ninguna norma del repo lo definía: la LSC lo usa como cifra del balance y como denominador de los
  límites de los arts. 146.2, 273.2, 274.1, 327 y 363.1.e). Se propone `share_capital` para todos
  los módulos (no `share_capital_amount` ni `subscribed_capital`, que en el art. 5 es la cifra
  escriturada y puede no coincidir con la del balance).
- **`net_assets` es el patrimonio neto contable salvo en `LscPublicLimitedOwnSharesLimit`.** El
  art. 146.1.b), párrafo segundo, define un patrimonio neto propio (minorado en los beneficios
  imputados directamente e incrementado en el capital suscrito no exigido y en el nominal y primas
  registrados como pasivo): ese se publica como `net_assets_for_acquisition` y no se reutiliza el
  nombre desnudo. El mismo campo `equity_recognised_in_annual_accounts` es el punto de partida.
- **`legal_reserve_endowment` es una sola cifra en tres módulos.** La calcula W4-LSC-02 (art. 274.1)
  y la consumen W4-LSC-03 (art. 273.2, «atenciones previstas por la ley»), W4-LSC-04 (art. 277.b),
  «reservas obligatorias por ley») y W4-LSC-06 (art. 218.3). No se recalcula en ninguno.
- **`distributable_profit` es el máximo del art. 273.2**, no el resultado contable: es la base de la
  participación en beneficios del art. 218.2 (ADR 020 §8). El integrador de la Oleada 4B no debe
  confundirlo con el `accounting_result` del art. 10.3 LIS, que es el punto de partida de la base
  imponible.
- **`office_is_gratuitous` y los importes de retribución son hechos y cifras, no calificación
  fiscal.** El consumidor es `Lis_non_deductible_expenses` (W4-IS-03), que ya tiene los campos
  `is_high_management_director_remuneration` y la clase `OwnFundsRemuneration`.
- **`is_limited_liability_company` e `is_public_limited_company` son dos banderas y no una
  enumeración de tipo social**, por coherencia con el patrón de la Oleada 4B
  (`asset_is_building_furniture_or_fixtures`): el tipo social entra como hecho del llamador y así
  ningún módulo depende de un tipo declarado en otro.
- **`consequence_of_legal_compliance` se repite en dos módulos** (arts. 5 y 363.1.f)) porque el texto
  repite la misma excepción con las mismas palabras; no es un campo compartido y cada módulo lo
  recibe.
- **`research_and_development_assets` es un saldo del activo, no un gasto del ejercicio.** El
  art. 273.3 habla de «los gastos de investigación y desarrollo que figuren en el activo del balance»;
  el campo lleva el saldo, no el gasto devengado.
- **Términos reutilizados del glosario, sin redefinir:** `money`, `decimal`, `integer`, `boolean`, `date`
  y, del lado fiscal, los nombres de `Lis_*` que aparecen en los contratos `consumes` de la Oleada 4B.

