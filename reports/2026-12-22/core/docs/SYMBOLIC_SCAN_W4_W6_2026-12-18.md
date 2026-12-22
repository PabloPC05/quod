# Barrido simbólico de las oleadas 4, 5 y 6 (2026-12-18)

Extensión del barrido simbólico `scripts/scan_symbolic.py` a los módulos de las oleadas 4, 5 y 6
ya integrados en `main` (`src/lis/2026`, `src/iva/2026`, `src/lgt/2026`, `src/lgss/2026`,
`src/isd/2026`), con la clasificación por hallazgo que hasta ahora no estaba publicada para esas
áreas. El piloto original se ejecutó sobre siete módulos de `src/lirpf/2026` y cazó 36
`conflict [reproduced]` en `ObjectiveEstimationLimits`
([`SYMBOLIC_VERIFICATION.md`](SYMBOLIC_VERIFICATION.md) §10); el motor completo se barrió después
en [`SYMBOLIC_SCAN.md`](SYMBOLIC_SCAN.md) §10 con 776 *scopes*, ya sin conflictos, y sus filas de
W4, W5 y W6 son el punto de partida contra el que aquí se mide (§7). Esta rama **solo mide**: no modifica ningún fichero
de `src/`, ni corrige ninguna regla fiscal, ni cambia el verificador.

| Pieza | Ruta |
| :--- | :--- |
| Runner (sin cambios) | `scripts/scan_symbolic.py` |
| Verificador reutilizado (sin cambios) | `scripts/verify_symbolic.py` |
| Artefacto JSON de esta ejecución | [`docs/reports/symbolic_scan_w4_w6_2026-12-18.json`](reports/symbolic_scan_w4_w6_2026-12-18.json) |
| Este documento | `docs/SYMBOLIC_SCAN_W4_W6_2026-12-18.md` |

La semántica de lo que el decisor prueba y lo que no está en
[`SYMBOLIC_VERIFICATION.md`](SYMBOLIC_VERIFICATION.md); la mecánica de estados, caché y cobertura
en [`SYMBOLIC_SCAN.md`](SYMBOLIC_SCAN.md). Nada de lo que sigue añade una prueba nueva: hereda
esas garantías y esos límites.

## 1. Reproducción exacta

```bash
LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh clerk start   # crea _build/libcatala
LD_LIBRARY_PATH= nix develop --command python3 scripts/scan_symbolic.py \
    --group 02_w4c_iva --group 03_w4b_lis --group 04_w6a_lgt \
    --group 05_w4a_lgss --group 06_w5b_isd \
    --resume --scope-timeout 300 --max-workers 2
```

| Dato | Valor |
| :--- | :--- |
| Commit | `6a076f2ffcbe2ed5121dc0840d36d3fdd8596275` |
| Rama | `audit/symbolic-scan-w4-w6-20261218` |
| Árbol | limpio (`dirty: false`) |
| Catala | 1.3.2 (`sha256` del binario `50a0844b…`) |
| Python | 3.14.10 |
| Verificador | `scripts/verify_symbolic.py`, `sha256` `a613021319c72d29068361f5dfd9091d4a8372b3f077803ee5577368e45f9d57` |
| Comando del verificador | `--scope <scope> --json --strict --include-dir <dir> <módulo>` |
| Concurrencia | 2 (`clerk_slot.sh`, plazas `flock` compartidas de la máquina) |
| `--scope-timeout` | 300 s |
| Duración | 64,0 s de barrido (127,1 s de tiempo de *scope* acumulado) |
| Registros reutilizados de `state.jsonl` | 0 |
| Registros descartados | 0 |
| Código de salida | **3** — cobertura incompleta por `--group` (nunca es un verde) |

## 2. Cobertura: qué se analizó y qué no

| Métrica | Valor |
| :--- | ---: |
| *Scopes* elegibles en todo el repositorio | 778 |
| *Scopes* seleccionados por los cinco grupos | 161 |
| *Scopes* analizados | 161 |
| *Scopes* no analizados (`group_not_selected`) | 617 |
| Módulos registrados / descubiertos / sin fichero | 353 / 353 / 0 |
| Módulos huérfanos o no registrados | 0 |
| Desfases con `docs/SYMBOLS_INDEX.md` | 0 |

Los 161 *scopes* de estas cinco áreas están analizados al completo: no hay `error`, ni
`not_analyzed` dentro de los grupos seleccionados, ni *scopes* omitidos por el descubrimiento. Lo
que **no** cubre este documento son los 617 *scopes* restantes (núcleo LIRPF y capa territorial),
que siguen como estaban.

## 3. Resultado por impuesto

| Impuesto | Grupo | Módulos | Scopes | `clean` | `diagnosed` | `unsupported` |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| IVA | `02_w4c_iva` | 23 | 71 | 24 | 41 | 6 |
| LIS | `03_w4b_lis` | 10 | 27 | 23 | 3 | 1 |
| LGT | `04_w6a_lgt` | 14 | 33 | 32 | 0 | 1 |
| LGSS | `05_w4a_lgss` | 7 | 19 | 12 | 7 | 0 |
| ISD | `06_w5b_isd` | 5 | 11 | 11 | 0 | 0 |
| **Total** | | **59** | **161** | **102** | **51** | **8** |

`clean` es el único estado verde: el verificador terminó en 0 **con** `--strict` y sin hallazgos.
ISD está entero en verde (11/11) y LGT casi (32/33). IVA concentra 41 de los 51 `diagnosed` y 6 de
los 8 `unsupported`.

## 4. Clasificación de los hallazgos

### 4.1 Las cinco categorías del encargo

| Categoría | Hallazgos | Detalle |
| :--- | ---: | :--- |
| `reproduced` | **0** | Ningún conflicto, hueco ni violación de invariante se levantó contra el runtime real en los 161 *scopes*. |
| `symbolic` | **0** | Ninguna regla inalcanzable ni nivel muerto demostrado dentro del fragmento decidible. |
| `mismatch` | **0** | Ninguna predicción del decisor desmentida por el runtime. |
| `gap` | **0** | Ningún conjunto de reglas deja una entrada sin cubrir según el decisor. |
| `dead_level` | **0** | Ningún nivel de la cadena de excepciones es inalcanzable. |

Los 342 hallazgos emitidos son de otras dos clases, que **no** son hechos del runtime:

| Tipo | Estado | Garantía | Hallazgos | Naturaleza |
| :--- | :--- | :--- | ---: | :--- |
| `undefined_variable` | `diagnosed` | `compiler_warning` | 167 | Aviso de `catala typecheck`: variable declarada y nunca definida. Diagnóstico, no ejecución. |
| `unsupported` | `unknown` | `limit` | 175 | 167 árboles de excepciones vacíos + 8 condiciones fuera del fragmento decidible. |

### 4.2 Los 167 `undefined_variable`: quince módulos sin ninguna regla

Los 167 avisos caen en **15 módulos** y el emparejamiento es exacto: cada variable no definida
produce además un árbol de excepciones vacío (`unsupported`), de ahí que 167 + 8 = 175. La causa no
es un fallo del barrido: los 15 módulos son **esqueletos de `catala-metadata`**, con los `scope`
declarados y cero reglas. Comprobación independiente del runner:

```bash
LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh \
    clerk typecheck src/iva/2026/iva_period_settlement.catala_en.md
# ┌─[WARNING]─ "volume_of_operations_exceeds_the_limit" is declared but never defined;
```

El recuento estático coincide módulo a módulo con el del barrido: de los 59 módulos de las cinco
áreas, **15 no contienen ni una sola regla** (`equals`/`definition`), y son exactamente los 15 que
el barrido marca `diagnosed`.

| Área | Módulos | Sin ninguna regla |
| :--- | ---: | ---: |
| `src/iva/2026` | 23 | 11 |
| `src/lis/2026` | 10 | 1 |
| `src/lgt/2026` | 14 | 0 |
| `src/lgss/2026` | 7 | 3 |
| `src/isd/2026` | 5 | 0 |
| **Total** | **59** | **15** |

No es deuda nueva ni una discrepancia de registro: `check_repo.py` ya llama **esqueletos** a los
módulos que solo llevan `catala-metadata` (`has_effective_catala`, `scripts/check_repo.py:1263`) y
advierte en cada pasada de los tickets cuyo módulo aún no está implementado. Los 15 están
registrados en `clerk.toml` —el barrido cuenta 353 registrados, 0 huérfanos y 0 desfases con el
índice— y figuran como `pendiente` en [`COVERAGE.md`](COVERAGE.md):

| Módulo | Ticket |
| :--- | :--- |
| `Iva_base_modification` | `W4-IVA-03` |
| `Iva_deduction_right` | `W4-IVA-05` |
| `Iva_deduction_exercise` | `W4-IVA-08` |
| `Iva_prorrata_special` | `W4-IVA-10` |
| `Iva_investment_goods_regularisation` | `W4-IVA-11` |
| `Iva_investment_goods_delivery` | `W4-IVA-12` |
| `Iva_refund` | `W4-IVA-13` |
| `Iva_period_settlement` | `W4-IVA-14` |
| `Iva_agriculture_scope` | `W4-IVR-03` |
| `Iva_retail_trader` | `W4-IVR-05` |
| `Iva_cash_basis_accrual` | `W4-IVR-09` |
| `Lis_instalment_payment` | `W4-IS-08` |
| `Ss_reta_contribution` | `W4-SS-04` |
| `Ss_reta_annual_regularisation` | `W4-SS-05` |
| `Ss_reta_reduced_quota` | `W4-SS-06` |

El barrido no cambia ese estado: lo cuantifica por *scope* (51 de los 161) y demuestra que ninguno
de esos 51 tiene nada que decidir.

| Módulo | Scopes | Variables declaradas y nunca definidas |
| :--- | ---: | :--- |
| `Iva_agriculture_scope` | 2 | `accessory_services_included`, `acquisitions_and_imports_limit`, `activity_included_in_the_regime`, `applicable`, `excluded`, `exclusion_causes`, `products_excluded_from_the_regime`, `reentry_after_limits_not_exceeded` |
| `Iva_base_modification` | 6 | `base_modification_is_prohibited`, `modifiable_amount`, `modification_deadline`, `modified_taxable_base`, `non_deductible_quota_amount`, `prohibition_applies`, `recipient_is_also_debtor`, `reduction_applies`, `reduction_deadline`, `reinstatement_required`, `six_month_term_available`, `taxable_base`, `taxable_base_is_provisional`, `term_end_date`, `term_start_date`, `total_reduction`, `treasury_credit_amount`, `two_month_period_end`, `uncollectibility_conditions_met`, `uncollectible_credit_amount`, `uncollectible_share` |
| `Iva_cash_basis_accrual` | 4 | `deductible_vat_in_the_period`, `deductible_vat_on_the_insolvency_order_date`, `deduction_right_date`, `deduction_right_lapsed`, `deduction_right_lapsed_before_the_insolvency`, `deferred_accrual_deadline`, `deferred_deduction_deadline`, `vat_accrual_date`, `vat_accrued_in_the_period`, `vat_accrued_on_the_insolvency_order_date` |
| `Iva_deduction_exercise` | 4 | `compensation_applies`, `compensation_available`, `compensation_deadline`, `deduction_exercise_deadline`, `deduction_period_rectification_available`, `deduction_right_has_lapsed`, `four_year_period_end`, `insolvency_four_year_period_end`, `pending_excess_after_compensation`, `quota_supported_date`, `rectification_required` |
| `Iva_deduction_right` | 6 | `admissible_amount`, `deductible_amount`, `deductible_percentage`, `deductible_quota_amount`, `deduction_is_admitted`, `deduction_right_arises`, `deduction_under_articles_111_to_113_applies`, `may_exercise_deduction_right`, `operation_originates_deduction_right`, `subject_operations_share` |
| `Iva_investment_goods_delivery` | 2 | `article_110_applies`, `complementary_deduction_amount`, `complementary_income_amount`, `limited_deduction_amount`, `remaining_regularisation_years`, `single_regularisation_applies` |
| `Iva_investment_goods_regularisation` | 5 | `deduction_actually_practised_amount`, `deduction_that_would_proceed_amount`, `difference_amount`, `difference_exceeds_ten_points`, `divisor`, `first_regularisation_year`, `is_investment_good`, `percentage_difference`, `regularisation_amount`, `regularisation_amount_is_complementary_income`, `regularisation_applies`, `regularisation_first_year`, `regularisation_last_year`, `regularisation_period_of_liquidation`, `regularisation_required`, `regularisation_year_count`, `regularisation_years` |
| `Iva_period_settlement` | 5 | `amount_to_compensate`, `amount_to_pay`, `amount_to_refund`, `annual_summary_return_required`, `applied_deduction_amount`, `compensation_between_both_declarations_available`, `electronic_filing_required`, `filing_day`, `filing_deadline`, `filing_deadline_day`, `filing_month`, `filing_year`, `final_balance_after_compensation`, `monthly_settlement_required`, `periodic_self_assessment_required`, `settlement_period_class`, `settlement_result`, `two_declarations_required`, `volume_of_operations_exceeds_the_limit` |
| `Iva_prorrata_special` | 4 | `deductible_amount`, `deductible_quotas_amount`, `definitive_deduction_amount`, `definitive_deduction_percentage`, `definitive_share`, `fraction`, `partial_share`, `partially_deductible_amount`, `provisional_deduction_percentage`, `provisional_percentage_is_the_previous_definitive`, `provisional_regularisation_amount`, `provisional_share` |
| `Iva_refund` | 2 | `automatic_refund_applies`, `late_payment_interest_accrual_start_date`, `period_of_liquidation_is_monthly`, `provisional_assessment_deadline`, `refund_request_available`, `refundable_amount`, `six_month_period_end`, `six_month_period_start` |
| `Iva_retail_trader` | 1 | `eighty_percent_requirement_met`, `exclusion_causes`, `retail_trader` |
| `Lis_instalment_payment` | 3 | `gross_instalment_payment`, `instalment_payment_amount`, `instalment_payment_base`, `instalment_payment_required`, `instalment_percentage`, `period_instalment_modality_applies`, `period_instalment_modality_compulsory` |
| `Ss_reta_annual_regularisation` | 2 | `amount_due`, `definitive_contribution_base`, `definitive_monthly_quota`, `definitive_total_quota`, `minimum_base_of_group_7_applied`, `proportional_definitive_base`, `refund_due`, `regularisation_difference` |
| `Ss_reta_contribution` | 3 | `applicable_bracket`, `contribution_base`, `maximum_contribution_base`, `minimum_base_raised_to_group_7`, `minimum_contribution_base`, `monthly_quota`, `monthly_quota_by_contingency`, `reduced_table_applies` |
| `Ss_reta_reduced_quota` | 2 | `applicable_period`, `cessation_of_activity_and_training_contribution_due`, `contribution_base_for_benefits`, `income_below_interprofessional_wage`, `monthly_quota`, `months_since_registration`, `reduced_quota_applies`, `regularisation_applies`, `required_absence_years` |

La tabla lista los **nombres distintos**: 157 en total. Los 167 hallazgos salen de que
`catala typecheck` emite el aviso por *scope*, así que una variable interna compartida por dos
*scopes* del mismo módulo aparece dos veces (`Iva_base_modification` 21 nombres / 25 hallazgos,
`Iva_cash_basis_accrual` 10/13, `Iva_deduction_exercise` 11/12, `Iva_deduction_right` 10/11,
`Lis_instalment_payment` 7/8). Cada aviso lleva su `fichero:línea` en el artefacto JSON. No se
corrige aquí: son módulos de otras oleadas y de otros tickets.

### 4.3 Las 8 condiciones fuera del fragmento decidible

Ocho hallazgos `unsupported [unknown]` sí corresponden a módulos **con** reglas; el decisor no
llega a su condición y por eso no puede afirmar ni negar un conflicto en ellas. Son, en la práctica,
el hueco de cobertura real de este barrido:

| Módulo | `scope.variable` | Línea | Qué queda fuera del fragmento |
| :--- | :--- | ---: | :--- |
| `Iva_base_special_rules` | `IvaNonMonetaryConsideration.taxable_base` | 246 | ternario de valores: `if agreed_amount_is_accredited then agreed_amount_in_money else value_by_self_consumption_rules` |
| `Iva_cash_basis_scope` | `IvaCashBasisApplicability.applicable` | 274 | condición no booleana: `length` |
| `Iva_cash_basis_scope` | `IvaCashBasisObjectiveScope.operation_covered_by_the_regime` | 303 | `match` sobre `optional` (`Absent`/`Present`) |
| `Iva_deduction_limits` | `IvaAffectationDeduction.deductible_share` | 284 | `match` sobre `optional` |
| `Iva_retail_surcharge_subjection` | `IvaRetailSurchargeSubjection.surcharge_applies` | 235 | `match` sobre `optional` |
| `Iva_simplified_scope` | `IvaSimplifiedApplicability.applicable` | 331 | condición no booleana: `length` |
| `Lis_value_corrections` | `LisAssetImpairmentDeduction.deductible_asset_impairment_loss` | 678 | `if participation_in_non_resident_entity then article_21_1_b_requirement_met else true` |
| `Lgt_penalty_failure_to_pay` | `LgtPenaltyFailureToPay.infringement_class` | 280 y 299 | dos `match` sobre `optional` sobre `retainable_share` |

Tres de los ocho viven en módulos que por lo demás están limpios (`Iva_deduction_limits` 2/3,
`Lis_value_corrections` 6/7, `Iva_base_special_rules` 6/7): una limpieza del resto del módulo no
dice nada de esa regla.

## 5. Por qué no hay contraejemplos

El encargo pedía un contraejemplo mínimo por hallazgo. **No hay ninguno que dar**, y no porque se
haya omitido: el verificador solo fabrica testigo cuando el hallazgo es `sat` o `reproduced`, y en
estas cinco áreas no se emitió ningún `conflict`, `gap`, `unreachable`, `dead_level` ni
`invariant_violation`. Todo lo que se publica aquí tiene garantía `compiler_warning` (aviso del
compilador) o `limit` (fuera del fragmento), y esas dos garantías no llevan testigo por
construcción ([`SYMBOLIC_VERIFICATION.md`](SYMBOLIC_VERIFICATION.md) §7). Lo más parecido a un
contraejemplo es el fragmento de condición de §4.3, que es el texto que el decisor no supo traducir,
no una entrada que lo rompa.

## 6. Qué no prueba este barrido

- **La ausencia de `conflict` no es una prueba de ausencia de conflicto.** El decisor es exacto solo
  para el fragmento declarado (booleanos, comparaciones variable-constante, comparaciones entre dos
  variables por testigo). Las 8 reglas de §4.3, y toda condición con sumas o agregados
  (`Decimal.sum of`, `number of`), quedan fuera: en ellas no se afirma nada.
- **Un `clean` dice que no se encontró nada en el fragmento, no que el módulo sea correcto.** No
  comprueba texto legal, redondeos ni devengo; eso es la auditoría de cada ticket.
- Los 167 `undefined_variable` son una consecuencia de módulos sin reglas, no 167 defectos
  independientes: el artefacto los repite porque `catala typecheck` los emite por *scope*.
- El barrido es local. GitHub Actions sigue bloqueado por facturación, así que estas cifras no
  están respaldadas por CI: son reproducibles con los comandos de §1 y el toolchain de §1.

## 7. Comparación con el barrido del 2026-12-14

El barrido del motor completo de [`SYMBOLIC_SCAN.md`](SYMBOLIC_SCAN.md) §10 (commit `969dcfdb`,
776/776 *scopes*) ya incluía estas cinco áreas. Comparar sus filas con las de §3 de este documento
dice qué ha cambiado en `main` entre ambas fechas:

| Grupo | *Scopes* 14-12 → 18-12 | `clean` 14-12 → 18-12 | `diagnosed` 14-12 → 18-12 | `unsupported` 14-12 → 18-12 |
| :--- | ---: | ---: | ---: | ---: |
| `02_w4c_iva` | 71 → 71 | 24 → 24 | 41 → 41 | 6 → 6 |
| `03_w4b_lis` | 26 → 27 | 12 → 23 | 14 → 3 | 0 → 1 |
| `04_w6a_lgt` | 33 → 33 | 26 → 32 | 6 → 0 | 1 → 1 |
| `05_w4a_lgss` | 19 → 19 | 9 → 12 | 10 → 7 | 0 → 0 |
| `06_w5b_isd` | 11 → 11 | 11 → 11 | 0 → 0 | 0 → 0 |
| **Total** | **160 → 161** | **82 → 102** | **71 → 51** | **7 → 8** |

Lectura:

1. **IVA no se ha movido en absoluto** (24/41/6 en las dos fechas). Es lo esperable: sus 41
   `diagnosed` son los 11 esqueletos de §4.2, que siguen `pendiente`.
2. **LIS y LGSS mejoran** (`clean` +11 y +3, `diagnosed` −11 y −3): el trabajo de esas oleadas
   entró en `main` entre las dos fechas. En LIS entran dos módulos nuevos (`Lis_gross_tax`,
   `Lis_net_tax`) y `Lis_taxable_base` pasa de 4 *scopes* a 3, de ahí el 26 → 27. El único
   `unsupported` de LIS es `Lis_value_corrections:LisAssetImpairmentDeduction`, que en diciembre no
   estaba fuera del fragmento: la regla se reescribió con el módulo.
3. **LGT cierra sus 6 `diagnosed`** (26 → 32 `clean`); el único `unsupported` es el `match` sobre
   `optional` de `Lgt_penalty_failure_to_pay.infringement_class` (§4.3), que ya estaba.
4. **Ninguno de los dos barridos reprodujo un solo conflicto en W4, W5 y W6.** Las cifras de motor
   completo del 14-12 fueron 274 `undefined_variable`, 300 `unsupported` (274 árboles vacíos + 26
   condiciones fuera del fragmento) y 1 `conflict [hypothesis]` en `Joint_filing`; la parte de
   W4–W6 es hoy 167, 175 (167 + 8) y 0.

El delta no es una corrección de este barrido —no se ha tocado `src/`— sino del trabajo integrado
en `main` entre `969dcfdb` y `6a076f2f`.

## 8. Trabajo siguiente (sin tocar en esta rama)

1. Implementar los 15 módulos esqueleto de §4.2 en sus tickets (`W4-IVA-*`, `W4-IS-08`,
   `W4-SS-04`…). Mientras no tengan reglas, 51 *scopes* del barrido no pueden decir nada.
2. Extender el decisor a las tres construcciones de §4.3 —`match` sobre `optional`, `length` como
   condición y ternarios con dos ramas de valor—, que es lo que convertiría esos 8 `unknown` en
   algo decidido. Es el punto 1 de `SYMBOLIC_VERIFICATION.md` §9.
3. Repetir el barrido completo (778 *scopes*, sin `--group`) cuando el cierre de la Oleada 2 lo
   permita; este documento no cubre la capa territorial ni el núcleo LIRPF.

## 9. Cifras de control del artefacto

`docs/reports/symbolic_scan_w4_w6_2026-12-18.json` es el `summary.json` del runner, copiado tal
cual: `run` (commit, rama, árbol, toolchain, `include_dirs`, línea de órdenes del verificador),
`counts`, `discovery`, `coverage`, `root_cause_groups` (21 grupos) y el detalle de los 161 *scopes*
con sus hallazgos y testigos. El estado reanudable (`state.jsonl`) se queda en `_target/`, ignorado
por git.

| Control | Valor |
| :--- | ---: |
| *Scopes* en `summary.scopes` | 161 |
| Hallazgos | 342 |
| `undefined_variable` | 167 |
| `unsupported` | 175 (167 árboles vacíos + 8 límites) |
| Grupos de causa raíz | 21 |
| Extensiones `conflict` / `gap` / `unreachable` / `dead_level` | 0 / 0 / 0 / 0 |
| `run.complete` | `false` (cobertura restringida por `--group`) |
