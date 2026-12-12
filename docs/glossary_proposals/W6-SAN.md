# W6-SAN — LGT, sanciones y calificación (Oleada 6A)

Términos nuevos que introducen los siete módulos de la Oleada 6A, en el formato de `docs/GLOSSARY.md`
(término BOE | identificador Catala | tipo | artículo). Los identificadores son los de la
`catala-metadata` congelada en `docs/wave6_backlog/lgt_sanciones.json`; las etiquetas de regla (`label`)
son locales del módulo y no forman parte de ningún contrato `produces`/`consumes`.

Tipos nativos (`money`, `decimal`, `integer`, `boolean`, `date`) no se redefinen. No hay ningún tipo de
`Fiscal_types` ni de `Fiscal_math` en la oleada: los arts. 13 a 16, 184 y 187 a 206 bis no usan período
impositivo, escala ni edad. Por eso todos los módulos declaran `> Using Fiscal_types` solo por
uniformidad con el resto del repo y ninguna firma lo referencia.

`LgtInfringementClass` se declara una sola vez, en `Lgt_penalty_common_rules` (arts. 183.2 y 184.1), y
los otros cinco módulos la usan **cualificada**
(`Lgt_penalty_common_rules.LgtInfringementClass`), conforme a `AGENTS.md` §1.3. `LgtTaxationRegime`
vive en `Lgt_qualification_abuse_and_simulation`; `LgtImproperItemKind` en
`Lgt_penalty_improper_requests_and_offsets`; `LgtConflictPenaltySituation` en
`Lgt_penalty_norm_conflict`.

## Términos transversales de la oleada

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Clase de la infracción tributaria (leve, grave o muy grave) | `LgtInfringementClass` | `enumeration` de `Minor`, `Serious`, `VerySerious` | Arts. 183.2 y 184.1 |
| Base de la sanción | `sanction_base` | `money` | Arts. 184.1, 191.1, 192.1, 193.1, 194.1 y 195.1 |
| Ocultación de datos a la Administración tributaria | `ocultation_exists` | `boolean` | Art. 184.2 |
| Medios fraudulentos | `fraudulent_means_used` | `boolean` | Art. 184.3 |
| Incidencia de una magnitud sobre la base de la sanción | `…_incidence_share` (y `…_share` en los internos) | `decimal` o `optional of decimal` | Arts. 184.2, 184.3.a) 3.º, 184.3.b), 191.2.b), 191.3.b) y 191.3.c) |
| Porcentaje mínimo y máximo de la multa de la clase | `minimum_penalty_percentage`, `maximum_penalty_percentage` | `decimal` | Arts. 191.2 a 191.4 y 192.2 a 193.4 |
| Comisión repetida de infracciones tributarias | `repetition_criterion_applies` | `boolean` | Art. 187.1.a) |
| Perjuicio económico para la Hacienda Pública | `economic_damage_percentage` | `optional of decimal` | Art. 187.1.b) |
| Incumplimiento sustancial de la obligación de facturación | `invoicing_breach_is_substantial` | `boolean` | Art. 187.1.c) |
| Acuerdo o conformidad del interesado | `reduction_criterion_applies` | `boolean` | Art. 187.1.d) |
| Cuantía total que hubiera debido ingresarse en la autoliquidación o devolución inicialmente obtenida | `total_amount_that_should_have_been_paid` | `money` | Arts. 187.1.b) 2.º y 191.5 |
| Sanción reducida conforme al art. 188 | `reduced_sanction_amount` | `money` | Arts. 188.1 y 188.3 |

## W6-SAN-01 — `Lgt_qualification_abuse_and_simulation` (arts. 13, 15 y 16)

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Régimen de exigencia del tributo tras la calificación, el conflicto o la simulación | `LgtTaxationRegime` | `enumeration` de `DeclaredForm`, `LegalNatureRequalification`, `UsualOrProperActs`, `ActuallyPerformedAct` | Arts. 13, 15.3 y 16.1 |
| Calificación con arreglo a la naturaleza jurídica | `LgtQualification` | `scope` | Art. 13 |
| Conflicto en la aplicación de la norma tributaria | `LgtNormConflictApplication` | `scope` | Art. 15 |
| Simulación | `LgtSimulation` | `scope` | Art. 16 |
| Forma o denominación declarada que no coincide con la naturaleza jurídica | `declared_form_differs_from_legal_nature` | `boolean` | Art. 13 |
| Defectos que pudieran afectar a la validez del acto | `validity_defects_affecting_the_act` | `boolean` | Art. 13 |
| Actos o negocios notoriamente artificiosos o impropios | `acts_notoriously_artificial_or_improper` | `boolean` | Art. 15.1.a) |
| Ausencia de efectos jurídicos o económicos relevantes distintos del ahorro fiscal | `no_relevant_effects_distinct_from_tax_saving` | `boolean` | Art. 15.1.b) |
| Informe previo favorable de la Comisión consultiva | `advisory_committee_favourable_report` | `boolean` | Arts. 15.2 y 159 |
| Existencia de simulación declarada en el acto de liquidación | `simulation_exists` | `boolean` | Art. 16.2 |
| Acto efectivamente realizado por las partes | `actually_performed_act_covered_by_taxable_event` | `boolean` | Arts. 16.1 y 16.3 |

## W6-SAN-02 — `Lgt_penalty_common_rules` (art. 184)

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Calificación unitaria y aplicación sobre la totalidad de la base | `LgtPenaltyBaseApplication` | `scope` | Art. 184.1, párrafo segundo |
| Ocultación de datos | `LgtOcultation` | `scope` | Art. 184.2 |
| Medios fraudulentos | `LgtFraudulentMeans` | `scope` | Art. 184.3 |
| Calificación unitaria de la infracción | `unitary_classification` | `boolean` | Art. 184.1 |
| Aplicación de la multa sobre la totalidad de la base | `penalty_applies_over_whole_sanction_base` | `boolean` | Art. 184.1 |
| Supuesto del art. 191.6 | `falls_under_article_191_six` | `boolean` | Arts. 184.1 y 191.6 |
| Deuda derivada de la ocultación | `debt_derived_from_ocultation` | `money` | Art. 184.2 |
| Declaración no presentada o con hechos u operaciones inexistentes o falsos | `declaration_not_filed_or_with_inexistent_or_false_data` | `boolean` | Art. 184.2 |
| Operaciones, ingresos, rentas, productos o bienes omitidos | `operations_income_or_other_data_partially_omitted` | `boolean` | Art. 184.2 |
| Incumplimiento absoluto de la obligación de llevanza de la contabilidad | `absolute_failure_to_keep_accounting_or_books` | `boolean` | Art. 184.3.a) 1.º |
| Contabilidades distintas que no permiten conocer la verdadera situación | `separate_accountings_not_disclosing_true_position` | `boolean` | Art. 184.3.a) 2.º |
| Llevanza incorrecta de los libros o registros | `incorrect_keeping_of_books`, `incorrect_bookkeeping_affected_amount`, `incorrect_bookkeeping_share` | `boolean`, `money`, `optional of decimal` | Art. 184.3.a) 3.º |
| Facturas, justificantes o documentos falsos o falseados | `false_or_falsified_documents_used`, `false_documents_affected_amount`, `false_documents_share` | `boolean`, `money`, `optional of decimal` | Art. 184.3.b) |
| Utilización de personas o entidades interpuestas | `interposed_persons_used_to_conceal_identity` | `boolean` | Art. 184.3.c) |
| Anomalía sustancial en la contabilidad | `substantial_accounting_anomaly` | `boolean` | Art. 184.3.a) |

## W6-SAN-03 — `Lgt_penalty_failure_to_pay` (art. 191)

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Dejar de ingresar la deuda tributaria de una autoliquidación | `LgtPenaltyFailureToPay` | `scope` | Art. 191 |
| Cuantía no ingresada en la autoliquidación | `unpaid_amount` | `money` | Art. 191.1 |
| Cantidades retenidas o ingresos a cuenta repercutidos y no ingresados | `withholdings_and_payments_on_account_not_paid` | `money` | Arts. 191.3.c) y 191.4 |
| Devolución obtenida indebidamente | `refund_improperly_obtained` | `money` | Art. 191.5 |
| Perjuicio económico del 100 por ciento | `economic_damage_is_one_hundred_percent` | `boolean` | Art. 191.5 |
| Exclusión de la sanción del art. 193 | `article_193_penalty_excluded` | `boolean` | Art. 191.5 |
| Regularización posterior sin los requisitos del art. 27.4 | `self_regularisation_without_article_27_four_requirements` | `boolean` | Art. 191.6 |
| Requerimiento previo sobre los mismos conceptos y períodos | `prior_requirement_for_same_concepts_and_periods` | `boolean` | Art. 191.6 |

## W6-SAN-04 — `Lgt_penalty_assessment_and_refunds` (arts. 192 y 193)

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Declaraciones o documentos incompletos o incorrectos para practicar liquidaciones | `LgtPenaltyIncompleteDeclaration` | `scope` | Art. 192 |
| Obtención indebida de devoluciones | `LgtPenaltyImproperRefunds` | `scope` | Art. 193 |
| Declaración presentada | `declaration_filed` | `boolean` | Art. 192.1 |
| Cuantía de la liquidación | `assessment_amount` | `money` | Art. 192.1 |
| Cuantía que hubiera procedido de los datos declarados | `amount_resulting_from_declared_data` | `money` | Art. 192.1 |
| Cantidad devuelta indebidamente | `refund_obtained_amount` | `money` | Art. 193.1 |

## W6-SAN-05 — `Lgt_penalty_improper_requests_and_offsets` (arts. 194 y 195)

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Tipo de partida improcedente | `LgtImproperItemKind` | `enumeration` de `TaxableBaseOffsetOrDeductionItem`, `TaxDueDeductionItem`, `ApparentTaxCredit` | Art. 195.2 |
| Solicitud indebida de devoluciones no obtenidas | `LgtPenaltyImproperRefundRequest` | `scope` | Art. 194.1 |
| Solicitud indebida de beneficios o incentivos fiscales | `LgtPenaltyImproperBenefitRequest` | `scope` | Art. 194.2 |
| Partidas positivas o negativas y créditos tributarios aparentes | `LgtPenaltyImproperItems` | `scope` | Art. 195 |
| Cantidad indebidamente solicitada | `improperly_requested_refund_amount` | `money` | Art. 194.1 |
| Omisión de datos relevantes o inclusión de datos falsos | `relevant_data_omitted_or_false_data_included` | `boolean` | Arts. 194.1 y 194.2 |
| Devolución efectivamente obtenida | `refund_actually_obtained` | `boolean` | Art. 194.1 |
| Concurrencia de sanción por los arts. 191, 192, 195 o 194.1 | `other_penalty_under_articles_191_192_195_or_194_one` | `boolean` | Art. 194.2 |
| Multa pecuniaria fija de 300 euros | `fixed_penalty_amount` | `money` | Art. 194.2 |
| Importe de las cantidades indebidamente determinadas o acreditadas | `improperly_determined_or_credited_amount` | `money` | Art. 195.1 |
| Deducción del art. 195.3 en sanciones ulteriores | `later_penalties_deduction_applies` | `boolean` | Art. 195.3 |

## W6-SAN-06 — `Lgt_penalty_norm_conflict` (art. 206 bis)

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Infracción en supuestos de conflicto en la aplicación de la norma | `LgtPenaltyNormConflict` | `scope` | Art. 206 bis |
| Situación del apartado 1 del art. 206 bis | `LgtConflictPenaltySituation` | `enumeration` de `FailureToPay`, `ImproperRefundObtained`, `ImproperRefundRequested`, `ImproperItemsDetermined` | Art. 206 bis.1 a) a d) |
| Regularización efectuada mediante el art. 15 | `regularisation_under_article_15` | `boolean` | Arts. 206 bis.1 y 15 |
| Igualdad sustancial con un criterio administrativo | `substantially_identical_case_to_administrative_criterion` | `boolean` | Art. 206 bis.2 |
| Criterio administrativo publicado antes del plazo de presentación | `administrative_criterion_published_before_filing_deadline` | `boolean` | Art. 206 bis.2 |
| Incompatibilidad con los arts. 191, 193, 194 y 195 | `incompatible_with_articles_191_193_194_195_penalties` | `boolean` | Art. 206 bis.5 |
| Aplicación de las reducciones del art. 188 | `article_188_reductions_apply` | `boolean` | Art. 206 bis.6 |

## W6-SAN-07 — `Lgt_penalty_gradation_and_reductions` (arts. 187 y 188)

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Graduación de la sanción | `LgtPenaltyGradation` | `scope` | Art. 187 |
| Reducción de la sanción | `LgtPenaltyReduction` | `scope` | Art. 188 |
| Sanción firme en vía administrativa dentro de los cuatro años anteriores | `prior_sanction_within_four_years` | `boolean` | Art. 187.1.a) |
| Clase de la sanción anterior | `prior_sanction_class` | `Lgt_penalty_common_rules.LgtInfringementClass` | Art. 187.1.a) |
| Infracción anterior de la misma naturaleza | `prior_infringement_same_nature` | `boolean` | Art. 187.1.a) |
| Mínimo de la multa de la clase antes de graduar | `minimum_penalty_percentage` | `decimal` | Arts. 187.1 y 191.3 |
| Mínimo graduado de la multa | `graded_minimum_penalty_percentage` | `decimal` | Arts. 187.1 y 187.2 |
| Operaciones sujetas al deber de facturación | `operations_subject_to_invoicing_duty_amount` | `money` | Art. 187.1.c) |
| Importe afectado por el incumplimiento de facturación | `invoicing_breach_affected_amount` | `money` | Art. 187.1.c) |
| Imposibilidad de conocer el importe de las operaciones sujetas | `administration_cannot_know_invoicing_amount` | `boolean` | Art. 187.1.c) |
| Acta con acuerdo | `agreement_with_tax_administration` | `boolean` | Arts. 155 y 188.1.a) |
| Conformidad del interesado | `conformity_of_the_interested_party` | `boolean` | Arts. 187.1.d) y 188.1.b) |
| Pronto pago sin recurso ni reclamación | `prompt_payment_without_appeal` | `boolean` | Art. 188.3 |
| Porcentaje de la primera reducción (65 o 30 por ciento) | `first_reduction_percentage` | `decimal` | Art. 188.1 |
| Importe de la sanción tras la primera reducción | `amount_after_first_reduction` | `money` | Art. 188.3 |
| Porcentaje de la reducción por pronto pago (40 por ciento) | `prompt_payment_reduction_percentage` | `decimal` | Art. 188.3 |
