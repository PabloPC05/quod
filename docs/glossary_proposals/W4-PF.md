# W4-PF — Pagos fraccionados y retenciones (Oleada 4A)

Términos nuevos que introducen los seis módulos de la Oleada 4A, en el formato de
`docs/GLOSSARY.md` (término BOE | identificador Catala | tipo | artículo). Los identificadores son
los de la `catala-metadata` congelada en `docs/wave4_backlog/pagos_a_cuenta.json`; las etiquetas de
regla (`label`) son locales del módulo y no forman parte de ningún contrato `produces`/`consumes`.

Tipos nativos (`money`, `decimal`, `integer`, `boolean`, `date`) y los de `Fiscal_types`/
`Fiscal_math` no se redefinen: se reutilizan tal cual y ninguno de los seis módulos declara tipos
propios salvo la enumeración `PfEconomicActivityClass`.

## Términos transversales de la oleada

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Tipo de retención o porcentaje de retención que fija la Oleada 1 | `withholding_rate` | `decimal` | Arts. 95.1, 100 y 101 RIRPF (consumido de `Withholdings.FixedWithholdings`, W1-18) |
| Ingresos íntegros satisfechos | `gross_income_paid` | `money` | Arts. 95.1, 101.1 y 101.2 RIRPF |
| Base de la retención o del ingreso a cuenta | `withholding_base` | `money` | Arts. 95.4, 99, 100, 101.1 y 101.2 RIRPF |
| Importe de la retención | `withholding_amount` | `money` | Arts. 95.4, 95.5, 95.6, 99, 100 y 101 RIRPF |
| Procedencia de la retención | `retention_required` | `boolean` | Arts. 75.3, 95.6.3.º y 102.2 RIRPF |
| Reducción del 60 por ciento de Ceuta y Melilla | `income_obtained_in_ceuta_or_melilla_with_deduction` | `boolean` | Arts. 95.1, párrafo final, y 110.2 RIRPF; art. 68.4 LIRPF |
| Pago fraccionado del trimestre | `installment_payment` | `money` | Art. 110.1.b) RIRPF |
| Ingreso a cuenta sobre retribuciones en especie | `payment_on_account_amount` | `money` | Arts. 102 y 103 RIRPF |

`withholding_rate`, `withholding_base`, `withholding_amount` y `retention_required` ya existen en
`docs/GLOSSARY.md` §«Withholdings (W1-18)» para el mismo concepto del BOE; aquí se reutilizan con
el mismo significado y en otros *scopes* (ver §«Reutilizaciones y colisiones»).

## W4-PF-01 — `Pf_objective_estimation_installment` (art. 110.1.b), 110.3.b) y 110.3.c) RIRPF)

### Scopes

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Pago fraccionado trimestral en estimación objetiva | `PfObjectiveEstimationInstallment` | `scope` | Art. 110.1.b) y 110.3 RIRPF |

### Campos

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Rendimientos netos de la estimación objetiva en función de los datos-base | `objective_estimation_net_income` | `money` | Art. 110.1.b) |
| Puede determinarse algún dato-base | `objective_estimation_data_base_available` | `boolean` | Art. 110.1.b), párrafo tercero |
| Número de personas asalariadas de la actividad | `salaried_workers_count` | `integer` | Art. 110.1.b), párrafo segundo |
| Volumen de ventas o ingresos del trimestre | `quarter_sales_or_income_volume` | `money` | Art. 110.1.b), párrafo tercero |
| Rendimientos netos de actividades económicas del ejercicio anterior | `prior_year_net_income` | `money` | Art. 110.3.c) |
| Retenciones e ingresos a cuenta soportados en el trimestre | `retentions_and_payments_on_account_for_quarter` | `money` | Art. 110.3.b).1.º |
| Porcentaje superior voluntario | `voluntary_higher_percentage` | `optional of decimal` | Art. 110.4 |
| Base del pago fraccionado | `installment_base` | `money` | Art. 110.1.b) |
| Porcentaje según el personal asalariado | `staff_based_percentage` | `decimal` | Art. 110.1.b), párrafo segundo |
| Porcentaje legal antes de la reducción de Ceuta y Melilla | `statutory_percentage` | `decimal` | Art. 110.1.b) |
| Porcentaje tras la reducción del 60 por ciento | `percentage_after_ceuta_or_melilla_reduction` | `decimal` | Art. 110.2 |
| Porcentaje aplicable | `applicable_percentage` | `decimal` (interno) / `applicable_installment_percentage` (salida) | Arts. 110.1.b), 110.2 y 110.4 |
| Pago fraccionado antes de las deducciones del apartado 3 | `installment_before_deductions` | `money` | Art. 110.1.b) |
| Deducción de las retenciones del trimestre | `retentions_deduction` | `money` | Art. 110.3.b).1.º |
| Minoración por rendimientos del ejercicio anterior | `prior_year_income_minoracion` | `money` | Art. 110.3.c) |
| Tope de la deducción del apartado 3 | `deduction_ceiling` | `money` | Art. 110.3.b).1.º y 110.3.c), párrafos segundos |
| Minoración efectivamente deducida en el trimestre | `prior_year_minoracion_deduction` | `money` | Art. 110.3.c) |
| Exceso de retenciones que se arrastra a pagos posteriores | `retentions_excess_carried_forward` | `money` | Art. 110.3.b).1.º |
| Exceso de minoración que se arrastra a pagos posteriores | `prior_year_minoracion_carried_forward` | `money` | Art. 110.3.c) |

## W4-PF-02 — `Pf_urban_lease_withholding` (arts. 75.2.a), 75.3.g) y 100 RIRPF)

### Scopes

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Retención sobre arrendamientos y subarrendamientos de inmuebles urbanos | `PfUrbanLeaseWithholding` | `scope` | Arts. 75.2.a), 75.3.g) y 100 RIRPF |

### Campos

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Conceptos satisfechos al arrendador, excluido el IVA | `lease_consideration_excluding_vat` | `money` | Art. 100 |
| Arrendamiento de vivienda por empresas para sus empleados | `dwelling_leased_by_company_for_its_employees` | `boolean` | Art. 75.3.g).1.º |
| Rentas satisfechas por el arrendatario a un mismo arrendador | `annual_rent_paid_by_tenant_to_same_landlord` | `money` | Art. 75.3.g).2.º |
| Actividad del arrendador en el grupo 861 del IAE con cuota no cero | `landlord_activity_under_group_861_with_non_zero_quota` | `boolean` | Art. 75.3.g).3.º |
| Se cumple la exclusión por el importe anual | `annual_amount_exclusion_applies` | `boolean` | Art. 75.3.g).2.º |
| No existe obligación de practicar retención | `retention_excluded` | `boolean` | Art. 75.3.g) |

## W4-PF-03 — `Pf_professional_activity_withholding` (arts. 75.1.c) y 95.1 RIRPF)

### Scopes

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Retención sobre rendimientos de actividades profesionales | `PfProfessionalActivityWithholding` | `scope` | Arts. 75.1.c) y 95.1 RIRPF |

### Campos

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Períodos impositivos transcurridos desde el inicio de la actividad | `tax_periods_since_activity_start` | `integer` | Art. 95.1, párrafo segundo |
| Actividad profesional ejercida en el año anterior al inicio | `professional_activity_exercised_in_year_before_start` | `boolean` | Art. 95.1, párrafo segundo |
| Circunstancias del inicio comunicadas al pagador | `start_up_conditions_communicated_to_payer` | `boolean` | Art. 95.1, párrafo segundo |
| Se está en el período de inicio o en uno de los dos siguientes | `start_up_period_applies` | `boolean` | Art. 95.1, párrafo segundo |
| Procede el 7 por ciento de inicio | `start_up_seven_percent_applies` | `boolean` | Art. 95.1, párrafo segundo |
| Tipo del 7 por ciento de inicio, con la reducción de Ceuta y Melilla | `start_up_rate` | `decimal` | Art. 95.1, párrafos segundo y final |
| Tipo de retención aplicable | `applicable_withholding_rate` | `decimal` | Art. 95.1 |

## W4-PF-04 — `Pf_farming_forestry_and_objective_withholding` (arts. 95.4, 95.5 y 95.6 RIRPF)

### Enumeración y scopes

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Clase de rendimiento de actividad económica distinta de la profesional | `PfEconomicActivityClass` | `enumeration` de 4 constructores (`AgriculturalOrLivestockActivity`, `PorkOrPoultryFatteningActivity`, `ForestryActivity`, `BusinessActivityUnderObjectiveEstimation`) | Arts. 95.4, 95.5 y 95.6 |
| Retención sobre actividades agrícolas, ganaderas, forestales y en estimación objetiva | `PfFarmingForestryAndObjectiveWithholding` | `scope` | Arts. 95.4, 95.5 y 95.6 RIRPF |

### Campos

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Clase de actividad económica | `activity_class` | `PfEconomicActivityClass` | Arts. 95.4, 95.5 y 95.6 |
| Subvenciones corrientes y de capital excluidas de la base | `current_and_capital_subsidies` | `money` | Arts. 95.4, párrafo segundo, y 95.5 |
| Indemnizaciones excluidas de la base | `compensation_payments` | `money` | Arts. 95.4, párrafo segundo, y 95.5 |
| La clase excluye subvenciones e indemnizaciones | `subsidies_and_compensations_excluded` | `boolean` | Arts. 95.4 y 95.5 (no el 95.6) |
| Importe de subvenciones e indemnizaciones excluido | `subsidies_and_compensations_amount` | `money` | Arts. 95.4, párrafo segundo, y 95.5 |
| Tipo de retención de la clase, consumido de W1-18 | `withholding_rate` | `decimal` | Arts. 95.4, 95.5 y 95.6 (consumido de `Withholdings.FixedWithholdings`) |
| El contribuyente comunica que determina el rendimiento por estimación directa | `taxpayer_communicated_direct_estimation_to_payer` | `boolean` | Art. 95.6.3.º |
| Procede la no retención por la comunicación del art. 95.6.3.º | `direct_estimation_communication_applies` | `boolean` | Art. 95.6.3.º |

## W4-PF-05 — `Pf_other_income_withholding` (arts. 99 y 101 RIRPF)

### Scopes

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Retención sobre derechos de imagen y otras rentas del art. 75.2.b) | `PfImageRightsAndOtherIncomeWithholding` | `scope` | Arts. 101.1 y 101.2 RIRPF |
| Retención sobre premios | `PfPrizesWithholding` | `scope` | Art. 99.1 RIRPF y art. 75.3.f) |
| Retención sobre ganancias por transmisión de derechos de suscripción | `PfSubscriptionRightsWithholding` | `scope` | Art. 99.3 RIRPF |

### Campos

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Importe del premio | `prize_amount` | `money` | Art. 99.1 |
| Premio de juegos organizados al amparo del Real Decreto-ley 16/1977 | `prize_under_ley_16_1977_gaming_regulation` | `boolean` | Art. 75.3.f) |
| No existe obligación de practicar retención sobre el premio | `retention_excluded` | `boolean` | Art. 75.3.f) |
| Importe obtenido en la operación | `amount_obtained_in_the_operation` | `money` | Art. 99.3 |
| Importe recibido por la entidad depositaria | `amount_received_by_depositary_entity` | `money` | Art. 99.3 |
| El obligado a practicar la retención es la entidad depositaria | `withholding_obligor_is_depositary_entity` | `boolean` | Art. 99.3 |

## W4-PF-06 — `Pf_payments_in_kind_on_account` (arts. 102 y 103 RIRPF)

### Scopes

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Ingreso a cuenta sobre retribuciones en especie del trabajo | `PfEmploymentPaymentInKindOnAccount` | `scope` | Art. 102 RIRPF |
| Ingreso a cuenta sobre retribuciones en especie del capital mobiliario | `PfMovableCapitalPaymentInKindOnAccount` | `scope` | Art. 103 RIRPF |

### Campos

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Valor de la retribución en especie (art. 43.1 LIRPF) | `payment_in_kind_value` | `money` | Art. 102.1 |
| Tipo del art. 80 RIRPF aplicable a la renta | `employment_withholding_rate` | `decimal` | Art. 102.1 |
| Contribución del promotor de planes de pensiones que reduce la base imponible | `promoter_contribution_to_pension_plan_reducing_tax_base` | `boolean` | Art. 102.2 |
| Existe obligación de efectuar el ingreso a cuenta | `payment_on_account_required` | `boolean` | Art. 102.2 |
| Valor de adquisición o coste para el pagador | `acquisition_value_or_cost_for_payer` | `money` | Art. 103.1 |
| Porcentaje del art. 101.4 LIRPF | `movable_capital_withholding_rate` | `decimal` | Art. 103.1 |
| La obligación nace del ajuste secundario del art. 18.11 LIS | `secondary_adjustment_under_article_18_11_lis` | `boolean` | Art. 103.2 |
| Valor convenido | `agreed_value` | `money` | Art. 103.2 |
| Valor de mercado | `market_value` | `money` | Art. 103.2 |
| Base del ingreso a cuenta del capital mobiliario | `payment_on_account_base` | `decimal` (intermedia; se convierte a `money` una sola vez, en el importe) | Arts. 103.1 y 103.2 |

## Reutilizaciones y colisiones

1. **`withholding_rate`, `withholding_base`, `withholding_amount` y `retention_required`** ya están
   en `docs/GLOSSARY.md` para W1-18 con el mismo significado del BOE. Se reutilizan tal cual y no
   colisionan en Catala porque cada uno es un campo de un *scope* distinto. La 4A añade una sede
   más de `withholding_rate` en cinco *scopes*, siempre como **entrada consumida** de W1-18: la
   4A nunca produce un tipo y la Oleada 1 nunca produce una base ni un importe de rentas con tipo
   fijo.
2. **`income_obtained_in_ceuta_or_melilla_with_deduction`** ya existe en W1-18 con el mismo
   significado (art. 68.4 LIRPF). El glosario de W1-18 §6.3 recomendaba fijarlo como término
   transversal: la 4A lo propone como tal, con dos sedes nuevas
   (`PfObjectiveEstimationInstallment` y `PfProfessionalActivityWithholding`) y la regla de que la
   reducción del 60 por ciento se aplica en el *scope* que calcula el porcentaje, nunca en el que
   calcula la base (ADR 017 §6).
3. **`voluntary_higher_percentage`** repite el nombre que ya usa
   `QuarterlyInstallmentsMod130` (W1-18) porque es el mismo apartado del mismo artículo (art. 110.4
   RIRPF) aplicado al otro modelo de pago fraccionado. No es una colisión de tipos: no hay ningún
   tipo compartido y los dos *scopes* se refieren a actividades distintas (estimación directa y
   estimación objetiva), de modo que un contribuyente calcula uno u otro.
4. **`statutory_percentage`, `staff_based_percentage`, `start_up_rate`, `start_up_period_applies`
   y `payment_on_account_base`** son nombres nuevos y locales: describen magnitudes intermedias de
   un solo *scope* y no se proponen como término compartido. Si otro módulo necesita el tipo legal
   antes de una reducción, debe consumir el `output` del *scope*, no reutilizar el `internal`.
5. **`retention_excluded`** aparece en dos *scopes* distintos de dos módulos distintos
   (`PfUrbanLeaseWithholding` y `PfPrizesWithholding`) con el mismo significado —no existe
   obligación de practicar retención— y artículos distintos (art. 75.3.g) y art. 75.3.f)). Se admite
   el mismo identificador porque el concepto del BOE es el mismo («No existirá obligación de
   practicar retención o ingreso a cuenta») y el artículo se documenta en cada fila.
6. **`PfEconomicActivityClass`** es la única enumeración de la oleada y no colisiona con
   `WithholdingIncomeClass` (W1-18): aquella clasifica las diecisiete clases de renta con tipo fijo
   del art. 101 LIRPF y esta, las cuatro clases del art. 95.4 a 95.6 RIRPF. Fusionarlas obligaría a
   W1-18 a conocer los apartados que no modela.
