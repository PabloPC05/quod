> Using Business_objective_and_reductions
> Using Fiscal_types

# Tests W1-07 — Estimación objetiva (módulos) y reducciones del art. 32 LIRPF

Cada umbral `u` del texto legal se prueba en `0`, `u - 0.01`, `u` y `u + 0.01`. Los importes
esperados no se redondean a mano: `money` redondea a céntimos en cada operación y el resultado
depende de ese redondeo (por ejemplo, 30 % de 299.999,99 euros da 90.000,00 euros).

En los tests de `BusinessIncomeReductions` los datos que no son objeto del caso se fijan en
los valores que hacen aplicable la reducción del art. 32.2.1.º con los requisitos del número
2.º cumplidos, salvo indicación en el título del test.

Los cuatro umbrales de `ObjectiveEstimationLimits` son los de la disposición transitoria
trigésimo segunda de la LIRPF para el ejercicio 2026 —250.000 euros de rendimientos íntegros
no agrícolas, 125.000 de operaciones facturadas a empresarios y profesionales, 250.000 de
rendimientos agrícolas, ganaderos y forestales y 250.000 de compras—, no las cuantías del
cuerpo del art. 31.1.3.ª (150.000, 75.000, 250.000 y 150.000). La disposición está desplazada
por imperativo legal y la lectura se decide en `docs/ADR/037-duda-oracle-limites-transitorios-w1-07.md`;
los títulos de cada caso la citan como «DT 32.ª».

# Sin volumen de rendimientos ni compras el método se aplica

```catala
#[test]
declaration scope Test_Objective_Zero_Values:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Zero_Values:
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = true
```
# Actividades no agrícolas, 250.000 euros (DT 32.ª): $249,999.99

```catala
#[test]
declaration scope Test_Objective_NonAgricultural_Below:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_NonAgricultural_Below:
  definition result.prior_year_non_agricultural_gross_income equals $249,999.99
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = true
```
# Actividades no agrícolas, 250.000 euros (DT 32.ª): $250,000.00

```catala
#[test]
declaration scope Test_Objective_NonAgricultural_Exact:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_NonAgricultural_Exact:
  definition result.prior_year_non_agricultural_gross_income equals $250,000.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = true
```
# Actividades no agrícolas, 250.000 euros (DT 32.ª): $250,000.01

```catala
#[test]
declaration scope Test_Objective_NonAgricultural_Above:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_NonAgricultural_Above:
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
# Operaciones con factura a empresarios, 125.000 euros (DT 32.ª): $124,999.99

```catala
#[test]
declaration scope Test_Objective_InvoicedBusiness_Below:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_InvoicedBusiness_Below:
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $124,999.99
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = true
```
# Operaciones con factura a empresarios, 125.000 euros (DT 32.ª): $125,000.00

```catala
#[test]
declaration scope Test_Objective_InvoicedBusiness_Exact:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_InvoicedBusiness_Exact:
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = true
```
# Operaciones con factura a empresarios, 125.000 euros (DT 32.ª): $125,000.01

```catala
#[test]
declaration scope Test_Objective_InvoicedBusiness_Above:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_InvoicedBusiness_Above:
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
# Actividades agrícolas, ganaderas y forestales, 250.000 euros: $249,999.99

```catala
#[test]
declaration scope Test_Objective_Agricultural_Below:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Agricultural_Below:
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $249,999.99
  definition result.prior_year_purchases_volume equals $0.00
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = true
```
# Actividades agrícolas, ganaderas y forestales, 250.000 euros: $250,000.00

```catala
#[test]
declaration scope Test_Objective_Agricultural_Exact:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Agricultural_Exact:
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = true
```
# Actividades agrícolas, ganaderas y forestales, 250.000 euros: $250,000.01

```catala
#[test]
declaration scope Test_Objective_Agricultural_Above:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Agricultural_Above:
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
# Volumen de compras, 250.000 euros (DT 32.ª): $249,999.99

```catala
#[test]
declaration scope Test_Objective_Purchases_Below:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Purchases_Below:
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $249,999.99
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = true
```
# Volumen de compras, 250.000 euros (DT 32.ª): $250,000.00

```catala
#[test]
declaration scope Test_Objective_Purchases_Exact:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Purchases_Exact:
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.00
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = true
```
# Volumen de compras, 250.000 euros (DT 32.ª): $250,000.01

```catala
#[test]
declaration scope Test_Objective_Purchases_Above:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Purchases_Above:
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
# Estimación directa en alguna actividad (art. 31.1.3.ª a LIRPF)

```catala
#[test]
declaration scope Test_Objective_Direct_Excludes:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Direct_Excludes:
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
# Actividades fuera del ámbito del Impuesto (art. 31.1.3.ª d LIRPF)

```catala
#[test]
declaration scope Test_Objective_Outside_Excludes:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Outside_Excludes:
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
# Renuncia al método (art. 31.1.1.ª LIRPF y art. 33 RIRPF)

```catala
#[test]
declaration scope Test_Objective_Waives_Excludes:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Waives_Excludes:
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
# Renuncia o exclusión del régimen especial de IVA o IGIC (art. 36 RIRPF)

```catala
#[test]
declaration scope Test_Objective_Vat_Excludes:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Vat_Excludes:
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
# Entidad en atribución con socio no persona física (art. 39.1 RIRPF)

```catala
#[test]
declaration scope Test_Objective_Entity_Excludes:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Entity_Excludes:
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
# Las circunstancias de exclusión del art. 31.1.3.ª LIRPF concurren entre sí

El precepto dice «cuando concurra cualquiera de las siguientes circunstancias», así que las
nueve causas son alternativas y pueden darse a la vez. Los 36 pares se prueban aquí uno a uno:
antes del arreglo de `ObjectiveEstimationLimits` cada pareja abortaba con `ConflictError`
(`conflict between multiple valid consequences`, código 123).

# Pareja de exclusiones: renuncia al método (art. 31.1.1.ª LIRPF y art. 33 RIRPF) y renuncia o exclusión del régimen especial de IVA o IGIC (art. 36 RIRPF)

```catala
#[test]
declaration scope Test_Objective_Pair_Waiver_Vat:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Pair_Waiver_Vat:
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```

# Pareja de exclusiones: renuncia al método (art. 31.1.1.ª LIRPF y art. 33 RIRPF) y estimación directa en alguna actividad (art. 31.1.3.ª a) LIRPF y art. 35 RIRPF)

```catala
#[test]
declaration scope Test_Objective_Pair_Waiver_Direct:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Pair_Waiver_Direct:
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```

# Pareja de exclusiones: renuncia al método (art. 31.1.1.ª LIRPF y art. 33 RIRPF) y límite de 250.000 euros de rendimientos íntegros no agrícolas (DT 32.ª) (art. 31.1.3.ª b) a´) LIRPF)

```catala
#[test]
declaration scope Test_Objective_Pair_Waiver_NonAgricultural:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Pair_Waiver_NonAgricultural:
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```

# Pareja de exclusiones: renuncia al método (art. 31.1.1.ª LIRPF y art. 33 RIRPF) y límite de 125.000 euros de operaciones facturadas a empresarios (DT 32.ª) (art. 31.1.3.ª b) LIRPF)

```catala
#[test]
declaration scope Test_Objective_Pair_Waiver_InvoicedBusiness:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Pair_Waiver_InvoicedBusiness:
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```

# Pareja de exclusiones: renuncia al método (art. 31.1.1.ª LIRPF y art. 33 RIRPF) y límite de 250.000 euros de rendimientos agrícolas, ganaderos y forestales (art. 31.1.3.ª b) b´) LIRPF)

```catala
#[test]
declaration scope Test_Objective_Pair_Waiver_Agricultural:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Pair_Waiver_Agricultural:
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```

# Pareja de exclusiones: renuncia al método (art. 31.1.1.ª LIRPF y art. 33 RIRPF) y límite de 250.000 euros de compras (DT 32.ª) (art. 31.1.3.ª c) LIRPF)

```catala
#[test]
declaration scope Test_Objective_Pair_Waiver_Purchases:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Pair_Waiver_Purchases:
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```

# Pareja de exclusiones: renuncia al método (art. 31.1.1.ª LIRPF y art. 33 RIRPF) y actividades fuera del ámbito del Impuesto (art. 31.1.3.ª d) LIRPF y art. 32.2.c) RIRPF)

```catala
#[test]
declaration scope Test_Objective_Pair_Waiver_Outside:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Pair_Waiver_Outside:
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```

# Pareja de exclusiones: renuncia al método (art. 31.1.1.ª LIRPF y art. 33 RIRPF) y entidad en régimen de atribución con socio no persona física (art. 39.1 RIRPF)

```catala
#[test]
declaration scope Test_Objective_Pair_Waiver_Entity:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Pair_Waiver_Entity:
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```

# Pareja de exclusiones: renuncia o exclusión del régimen especial de IVA o IGIC (art. 36 RIRPF) y estimación directa en alguna actividad (art. 31.1.3.ª a) LIRPF y art. 35 RIRPF)

```catala
#[test]
declaration scope Test_Objective_Pair_Vat_Direct:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Pair_Vat_Direct:
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```

# Pareja de exclusiones: renuncia o exclusión del régimen especial de IVA o IGIC (art. 36 RIRPF) y límite de 250.000 euros de rendimientos íntegros no agrícolas (DT 32.ª) (art. 31.1.3.ª b) a´) LIRPF)

```catala
#[test]
declaration scope Test_Objective_Pair_Vat_NonAgricultural:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Pair_Vat_NonAgricultural:
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```

# Pareja de exclusiones: renuncia o exclusión del régimen especial de IVA o IGIC (art. 36 RIRPF) y límite de 125.000 euros de operaciones facturadas a empresarios (DT 32.ª) (art. 31.1.3.ª b) LIRPF)

```catala
#[test]
declaration scope Test_Objective_Pair_Vat_InvoicedBusiness:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Pair_Vat_InvoicedBusiness:
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```

# Pareja de exclusiones: renuncia o exclusión del régimen especial de IVA o IGIC (art. 36 RIRPF) y límite de 250.000 euros de rendimientos agrícolas, ganaderos y forestales (art. 31.1.3.ª b) b´) LIRPF)

```catala
#[test]
declaration scope Test_Objective_Pair_Vat_Agricultural:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Pair_Vat_Agricultural:
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```

# Pareja de exclusiones: renuncia o exclusión del régimen especial de IVA o IGIC (art. 36 RIRPF) y límite de 250.000 euros de compras (DT 32.ª) (art. 31.1.3.ª c) LIRPF)

```catala
#[test]
declaration scope Test_Objective_Pair_Vat_Purchases:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Pair_Vat_Purchases:
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```

# Pareja de exclusiones: renuncia o exclusión del régimen especial de IVA o IGIC (art. 36 RIRPF) y actividades fuera del ámbito del Impuesto (art. 31.1.3.ª d) LIRPF y art. 32.2.c) RIRPF)

```catala
#[test]
declaration scope Test_Objective_Pair_Vat_Outside:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Pair_Vat_Outside:
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```

# Pareja de exclusiones: renuncia o exclusión del régimen especial de IVA o IGIC (art. 36 RIRPF) y entidad en régimen de atribución con socio no persona física (art. 39.1 RIRPF)

```catala
#[test]
declaration scope Test_Objective_Pair_Vat_Entity:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Pair_Vat_Entity:
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```

# Pareja de exclusiones: estimación directa en alguna actividad (art. 31.1.3.ª a) LIRPF y art. 35 RIRPF) y límite de 250.000 euros de rendimientos íntegros no agrícolas (DT 32.ª) (art. 31.1.3.ª b) a´) LIRPF)

```catala
#[test]
declaration scope Test_Objective_Pair_Direct_NonAgricultural:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Pair_Direct_NonAgricultural:
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```

# Pareja de exclusiones: estimación directa en alguna actividad (art. 31.1.3.ª a) LIRPF y art. 35 RIRPF) y límite de 125.000 euros de operaciones facturadas a empresarios (DT 32.ª) (art. 31.1.3.ª b) LIRPF)

```catala
#[test]
declaration scope Test_Objective_Pair_Direct_InvoicedBusiness:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Pair_Direct_InvoicedBusiness:
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```

# Pareja de exclusiones: estimación directa en alguna actividad (art. 31.1.3.ª a) LIRPF y art. 35 RIRPF) y límite de 250.000 euros de rendimientos agrícolas, ganaderos y forestales (art. 31.1.3.ª b) b´) LIRPF)

```catala
#[test]
declaration scope Test_Objective_Pair_Direct_Agricultural:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Pair_Direct_Agricultural:
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```

# Pareja de exclusiones: estimación directa en alguna actividad (art. 31.1.3.ª a) LIRPF y art. 35 RIRPF) y límite de 250.000 euros de compras (DT 32.ª) (art. 31.1.3.ª c) LIRPF)

```catala
#[test]
declaration scope Test_Objective_Pair_Direct_Purchases:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Pair_Direct_Purchases:
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```

# Pareja de exclusiones: estimación directa en alguna actividad (art. 31.1.3.ª a) LIRPF y art. 35 RIRPF) y actividades fuera del ámbito del Impuesto (art. 31.1.3.ª d) LIRPF y art. 32.2.c) RIRPF)

```catala
#[test]
declaration scope Test_Objective_Pair_Direct_Outside:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Pair_Direct_Outside:
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```

# Pareja de exclusiones: estimación directa en alguna actividad (art. 31.1.3.ª a) LIRPF y art. 35 RIRPF) y entidad en régimen de atribución con socio no persona física (art. 39.1 RIRPF)

```catala
#[test]
declaration scope Test_Objective_Pair_Direct_Entity:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Pair_Direct_Entity:
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```

# Pareja de exclusiones: límite de 250.000 euros de rendimientos íntegros no agrícolas (DT 32.ª) (art. 31.1.3.ª b) a´) LIRPF) y límite de 125.000 euros de operaciones facturadas a empresarios (DT 32.ª) (art. 31.1.3.ª b) LIRPF)

```catala
#[test]
declaration scope Test_Objective_Pair_NonAgricultural_InvoicedBusiness:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Pair_NonAgricultural_InvoicedBusiness:
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```

# Pareja de exclusiones: límite de 250.000 euros de rendimientos íntegros no agrícolas (DT 32.ª) (art. 31.1.3.ª b) a´) LIRPF) y límite de 250.000 euros de rendimientos agrícolas, ganaderos y forestales (art. 31.1.3.ª b) b´) LIRPF)

```catala
#[test]
declaration scope Test_Objective_Pair_NonAgricultural_Agricultural:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Pair_NonAgricultural_Agricultural:
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```

# Pareja de exclusiones: límite de 250.000 euros de rendimientos íntegros no agrícolas (DT 32.ª) (art. 31.1.3.ª b) a´) LIRPF) y límite de 250.000 euros de compras (DT 32.ª) (art. 31.1.3.ª c) LIRPF)

```catala
#[test]
declaration scope Test_Objective_Pair_NonAgricultural_Purchases:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Pair_NonAgricultural_Purchases:
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```

# Pareja de exclusiones: límite de 250.000 euros de rendimientos íntegros no agrícolas (DT 32.ª) (art. 31.1.3.ª b) a´) LIRPF) y actividades fuera del ámbito del Impuesto (art. 31.1.3.ª d) LIRPF y art. 32.2.c) RIRPF)

```catala
#[test]
declaration scope Test_Objective_Pair_NonAgricultural_Outside:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Pair_NonAgricultural_Outside:
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```

# Pareja de exclusiones: límite de 250.000 euros de rendimientos íntegros no agrícolas (DT 32.ª) (art. 31.1.3.ª b) a´) LIRPF) y entidad en régimen de atribución con socio no persona física (art. 39.1 RIRPF)

```catala
#[test]
declaration scope Test_Objective_Pair_NonAgricultural_Entity:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Pair_NonAgricultural_Entity:
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```

# Pareja de exclusiones: límite de 125.000 euros de operaciones facturadas a empresarios (DT 32.ª) (art. 31.1.3.ª b) LIRPF) y límite de 250.000 euros de rendimientos agrícolas, ganaderos y forestales (art. 31.1.3.ª b) b´) LIRPF)

```catala
#[test]
declaration scope Test_Objective_Pair_InvoicedBusiness_Agricultural:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Pair_InvoicedBusiness_Agricultural:
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```

# Pareja de exclusiones: límite de 125.000 euros de operaciones facturadas a empresarios (DT 32.ª) (art. 31.1.3.ª b) LIRPF) y límite de 250.000 euros de compras (DT 32.ª) (art. 31.1.3.ª c) LIRPF)

```catala
#[test]
declaration scope Test_Objective_Pair_InvoicedBusiness_Purchases:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Pair_InvoicedBusiness_Purchases:
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```

# Pareja de exclusiones: límite de 125.000 euros de operaciones facturadas a empresarios (DT 32.ª) (art. 31.1.3.ª b) LIRPF) y actividades fuera del ámbito del Impuesto (art. 31.1.3.ª d) LIRPF y art. 32.2.c) RIRPF)

```catala
#[test]
declaration scope Test_Objective_Pair_InvoicedBusiness_Outside:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Pair_InvoicedBusiness_Outside:
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```

# Pareja de exclusiones: límite de 125.000 euros de operaciones facturadas a empresarios (DT 32.ª) (art. 31.1.3.ª b) LIRPF) y entidad en régimen de atribución con socio no persona física (art. 39.1 RIRPF)

```catala
#[test]
declaration scope Test_Objective_Pair_InvoicedBusiness_Entity:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Pair_InvoicedBusiness_Entity:
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```

# Pareja de exclusiones: límite de 250.000 euros de rendimientos agrícolas, ganaderos y forestales (art. 31.1.3.ª b) b´) LIRPF) y límite de 250.000 euros de compras (DT 32.ª) (art. 31.1.3.ª c) LIRPF)

```catala
#[test]
declaration scope Test_Objective_Pair_Agricultural_Purchases:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Pair_Agricultural_Purchases:
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```

# Pareja de exclusiones: límite de 250.000 euros de rendimientos agrícolas, ganaderos y forestales (art. 31.1.3.ª b) b´) LIRPF) y actividades fuera del ámbito del Impuesto (art. 31.1.3.ª d) LIRPF y art. 32.2.c) RIRPF)

```catala
#[test]
declaration scope Test_Objective_Pair_Agricultural_Outside:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Pair_Agricultural_Outside:
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```

# Pareja de exclusiones: límite de 250.000 euros de rendimientos agrícolas, ganaderos y forestales (art. 31.1.3.ª b) b´) LIRPF) y entidad en régimen de atribución con socio no persona física (art. 39.1 RIRPF)

```catala
#[test]
declaration scope Test_Objective_Pair_Agricultural_Entity:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Pair_Agricultural_Entity:
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```

# Pareja de exclusiones: límite de 250.000 euros de compras (DT 32.ª) (art. 31.1.3.ª c) LIRPF) y actividades fuera del ámbito del Impuesto (art. 31.1.3.ª d) LIRPF y art. 32.2.c) RIRPF)

```catala
#[test]
declaration scope Test_Objective_Pair_Purchases_Outside:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Pair_Purchases_Outside:
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```

# Pareja de exclusiones: límite de 250.000 euros de compras (DT 32.ª) (art. 31.1.3.ª c) LIRPF) y entidad en régimen de atribución con socio no persona física (art. 39.1 RIRPF)

```catala
#[test]
declaration scope Test_Objective_Pair_Purchases_Entity:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Pair_Purchases_Entity:
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```

# Pareja de exclusiones: actividades fuera del ámbito del Impuesto (art. 31.1.3.ª d) LIRPF y art. 32.2.c) RIRPF) y entidad en régimen de atribución con socio no persona física (art. 39.1 RIRPF)

```catala
#[test]
declaration scope Test_Objective_Pair_Outside_Entity:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Pair_Outside_Entity:
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```

# Las nueve circunstancias de exclusión concurren a la vez

```catala
#[test]
declaration scope Test_Objective_All_Exclusions_Concur:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_All_Exclusions_Concur:
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```

# Los cuatro umbrales de importe en su valor exacto no excluyen el método

```catala
#[test]
declaration scope Test_Objective_Boundary_All_Money_Limits_Exact:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Boundary_All_Money_Limits_Exact:
  definition result.prior_year_non_agricultural_gross_income equals $250,000.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.00
  definition result.prior_year_agricultural_gross_income equals $250,000.00
  definition result.prior_year_purchases_volume equals $250,000.00
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = true
```

# Los cuatro umbrales de importe un céntimo por encima excluyen a la vez

```catala
#[test]
declaration scope Test_Objective_Boundary_All_Money_Limits_Above:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Boundary_All_Money_Limits_Above:
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```

# Frontera exacta de 250.000 euros de rendimientos no agrícolas (DT 32.ª) con el límite de compras superado

```catala
#[test]
declaration scope Test_Objective_Boundary_NonAgricultural_Exact_With_Purchases_Above:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Boundary_NonAgricultural_Exact_With_Purchases_Above:
  definition result.prior_year_non_agricultural_gross_income equals $250,000.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```

# Frontera exacta de 250.000 euros agrícolas con la actividad fuera del ámbito del Impuesto

```catala
#[test]
declaration scope Test_Objective_Boundary_Agricultural_Exact_With_Outside_Scope:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Boundary_Agricultural_Exact_With_Outside_Scope:
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```

# Frontera exacta de 125.000 euros de facturación a empresarios (DT 32.ª) con entidad en atribución excluida

```catala
#[test]
declaration scope Test_Objective_Boundary_Invoiced_Exact_With_Entity:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Boundary_Invoiced_Exact_With_Entity:
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```

# Compras un céntimo por debajo del límite y renuncia expresa al método

```catala
#[test]
declaration scope Test_Objective_Boundary_Purchases_Below_With_Waiver:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_Objective_Boundary_Purchases_Below_With_Waiver:
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $249,999.99
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```

# Art. 32.1, base de la reducción del 30 % con 300.000 euros de límite: $0.00

```catala
#[test]
declaration scope Test_Reductions_Generation_Cap_Zero:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Generation_Cap_Zero:
  definition result.business_net_income equals $400,000.00
  definition result.long_generation_period_net_income equals $0.00
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals true
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $0.00
  definition result.public_benefits_income equals $0.00
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $0.00
  definition result.non_exempt_income_including_business equals $0.00
  definition result.employment_income_reduction equals $0.00
  definition result.started_economic_activity equals false
  definition result.within_first_or_next_positive_period equals false
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $0.00
  assertion result.activity_income_reduction = $2,000.00
  assertion result.startup_reduction = $0.00
  assertion result.business_net_income_after_reductions = $398,000.00
```
# Art. 32.1, base de la reducción del 30 % con 300.000 euros de límite: $299,999.99

```catala
#[test]
declaration scope Test_Reductions_Generation_Cap_Below:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Generation_Cap_Below:
  definition result.business_net_income equals $400,000.00
  definition result.long_generation_period_net_income equals $299,999.99
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals true
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $0.00
  definition result.public_benefits_income equals $0.00
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $0.00
  definition result.non_exempt_income_including_business equals $0.00
  definition result.employment_income_reduction equals $0.00
  definition result.started_economic_activity equals false
  definition result.within_first_or_next_positive_period equals false
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $90,000.00
  assertion result.activity_income_reduction = $2,000.00
  assertion result.startup_reduction = $0.00
  assertion result.business_net_income_after_reductions = $308,000.00
```
# Art. 32.1, base de la reducción del 30 % con 300.000 euros de límite: $300,000.00

```catala
#[test]
declaration scope Test_Reductions_Generation_Cap_Exact:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Generation_Cap_Exact:
  definition result.business_net_income equals $400,000.00
  definition result.long_generation_period_net_income equals $300,000.00
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals true
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $0.00
  definition result.public_benefits_income equals $0.00
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $0.00
  definition result.non_exempt_income_including_business equals $0.00
  definition result.employment_income_reduction equals $0.00
  definition result.started_economic_activity equals false
  definition result.within_first_or_next_positive_period equals false
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $90,000.00
  assertion result.activity_income_reduction = $2,000.00
  assertion result.startup_reduction = $0.00
  assertion result.business_net_income_after_reductions = $308,000.00
```
# Art. 32.1, base de la reducción del 30 % con 300.000 euros de límite: $300,000.01

```catala
#[test]
declaration scope Test_Reductions_Generation_Cap_Above:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Generation_Cap_Above:
  definition result.business_net_income equals $400,000.00
  definition result.long_generation_period_net_income equals $300,000.01
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals true
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $0.00
  definition result.public_benefits_income equals $0.00
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $0.00
  definition result.non_exempt_income_including_business equals $0.00
  definition result.employment_income_reduction equals $0.00
  definition result.started_economic_activity equals false
  definition result.within_first_or_next_positive_period equals false
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $90,000.00
  assertion result.activity_income_reduction = $2,000.00
  assertion result.startup_reduction = $0.00
  assertion result.business_net_income_after_reductions = $308,000.00
```
# Art. 32.1, base de la reducción del 30 % con 300.000 euros de límite: $500,000.00

```catala
#[test]
declaration scope Test_Reductions_Generation_Cap_Far_Above:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Generation_Cap_Far_Above:
  definition result.business_net_income equals $400,000.00
  definition result.long_generation_period_net_income equals $500,000.00
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals true
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $0.00
  definition result.public_benefits_income equals $0.00
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $0.00
  definition result.non_exempt_income_including_business equals $0.00
  definition result.employment_income_reduction equals $0.00
  definition result.started_economic_activity equals false
  definition result.within_first_or_next_positive_period equals false
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $90,000.00
  assertion result.activity_income_reduction = $2,000.00
  assertion result.startup_reduction = $0.00
  assertion result.business_net_income_after_reductions = $308,000.00
```
# Art. 32.1: no se imputa en un único período impositivo

```catala
#[test]
declaration scope Test_Reductions_Generation_Not_Single_Period:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Generation_Not_Single_Period:
  definition result.business_net_income equals $400,000.00
  definition result.long_generation_period_net_income equals $100,000.00
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals false
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals true
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $0.00
  definition result.public_benefits_income equals $0.00
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $0.00
  definition result.non_exempt_income_including_business equals $0.00
  definition result.employment_income_reduction equals $0.00
  definition result.started_economic_activity equals false
  definition result.within_first_or_next_positive_period equals false
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $0.00
  assertion result.activity_income_reduction = $2,000.00
  assertion result.startup_reduction = $0.00
  assertion result.business_net_income_after_reductions = $398,000.00
```
# Art. 32.1, último párrafo: actividad que obtiene estos rendimientos de forma habitual

```catala
#[test]
declaration scope Test_Reductions_Generation_Regular_Activity:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Generation_Regular_Activity:
  definition result.business_net_income equals $400,000.00
  definition result.long_generation_period_net_income equals $100,000.00
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals true
  definition result.business_income_determined_by_direct_estimation equals true
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $0.00
  definition result.public_benefits_income equals $0.00
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $0.00
  definition result.non_exempt_income_including_business equals $0.00
  definition result.employment_income_reduction equals $0.00
  definition result.started_economic_activity equals false
  definition result.within_first_or_next_positive_period equals false
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $0.00
  assertion result.activity_income_reduction = $2,000.00
  assertion result.startup_reduction = $0.00
  assertion result.business_net_income_after_reductions = $398,000.00
```
# Art. 32.1: rendimientos notoriamente irregulares en el tiempo

```catala
#[test]
declaration scope Test_Reductions_Generation_Irregular_Income:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Generation_Irregular_Income:
  definition result.business_net_income equals $400,000.00
  definition result.long_generation_period_net_income equals $0.00
  definition result.notoriously_irregular_net_income equals $100,000.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals true
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $0.00
  definition result.public_benefits_income equals $0.00
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $0.00
  definition result.non_exempt_income_including_business equals $0.00
  definition result.employment_income_reduction equals $0.00
  definition result.started_economic_activity equals false
  definition result.within_first_or_next_positive_period equals false
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $30,000.00
  assertion result.activity_income_reduction = $2,000.00
  assertion result.startup_reduction = $0.00
  assertion result.business_net_income_after_reductions = $368,000.00
```
# Art. 32.2.1.º a), rendimientos netos inferiores a 19.747,5 euros: $0.00

```catala
#[test]
declaration scope Test_Reductions_Low_Income_Threshold_Zero:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Low_Income_Threshold_Zero:
  definition result.business_net_income equals $0.00
  definition result.long_generation_period_net_income equals $0.00
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals true
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $0.00
  definition result.public_benefits_income equals $0.00
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $0.00
  definition result.non_exempt_income_including_business equals $0.00
  definition result.employment_income_reduction equals $0.00
  definition result.started_economic_activity equals false
  definition result.within_first_or_next_positive_period equals false
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $0.00
  assertion result.activity_income_reduction = $0.00
  assertion result.startup_reduction = $0.00
  assertion result.business_net_income_after_reductions = $0.00
```
# Art. 32.2.1.º a), rendimientos netos inferiores a 19.747,5 euros: $19,747.49

```catala
#[test]
declaration scope Test_Reductions_Low_Income_Threshold_Below:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Low_Income_Threshold_Below:
  definition result.business_net_income equals $19,747.49
  definition result.long_generation_period_net_income equals $0.00
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals true
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $0.00
  definition result.public_benefits_income equals $0.00
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $0.00
  definition result.non_exempt_income_including_business equals $0.00
  definition result.employment_income_reduction equals $0.00
  definition result.started_economic_activity equals false
  definition result.within_first_or_next_positive_period equals false
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $0.00
  assertion result.activity_income_reduction = $2,000.01
  assertion result.startup_reduction = $0.00
  assertion result.business_net_income_after_reductions = $17,747.48
```
# Art. 32.2.1.º a), rendimientos netos inferiores a 19.747,5 euros: $19,747.50

```catala
#[test]
declaration scope Test_Reductions_Low_Income_Threshold_Exact:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Low_Income_Threshold_Exact:
  definition result.business_net_income equals $19,747.50
  definition result.long_generation_period_net_income equals $0.00
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals true
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $0.00
  definition result.public_benefits_income equals $0.00
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $0.00
  definition result.non_exempt_income_including_business equals $0.00
  definition result.employment_income_reduction equals $0.00
  definition result.started_economic_activity equals false
  definition result.within_first_or_next_positive_period equals false
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $0.00
  assertion result.activity_income_reduction = $2,000.00
  assertion result.startup_reduction = $0.00
  assertion result.business_net_income_after_reductions = $17,747.50
```
# Art. 32.2.1.º a), rendimientos netos inferiores a 19.747,5 euros: $19,747.51

```catala
#[test]
declaration scope Test_Reductions_Low_Income_Threshold_Above:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Low_Income_Threshold_Above:
  definition result.business_net_income equals $19,747.51
  definition result.long_generation_period_net_income equals $0.00
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals true
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $0.00
  definition result.public_benefits_income equals $0.00
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $0.00
  definition result.non_exempt_income_including_business equals $0.00
  definition result.employment_income_reduction equals $0.00
  definition result.started_economic_activity equals false
  definition result.within_first_or_next_positive_period equals false
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $0.00
  assertion result.activity_income_reduction = $2,000.00
  assertion result.startup_reduction = $0.00
  assertion result.business_net_income_after_reductions = $17,747.51
```
# Art. 32.2.1.º a) a) y b), frontera de 14.047,5 euros: $14,047.49

```catala
#[test]
declaration scope Test_Reductions_Low_Income_Bracket_Below:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Low_Income_Bracket_Below:
  definition result.business_net_income equals $14,047.49
  definition result.long_generation_period_net_income equals $0.00
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals true
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $0.00
  definition result.public_benefits_income equals $0.00
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $0.00
  definition result.non_exempt_income_including_business equals $0.00
  definition result.employment_income_reduction equals $0.00
  definition result.started_economic_activity equals false
  definition result.within_first_or_next_positive_period equals false
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $0.00
  assertion result.activity_income_reduction = $8,498.00
  assertion result.startup_reduction = $0.00
  assertion result.business_net_income_after_reductions = $5,549.49
```
# Art. 32.2.1.º a) a) y b), frontera de 14.047,5 euros: $14,047.50

```catala
#[test]
declaration scope Test_Reductions_Low_Income_Bracket_Exact:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Low_Income_Bracket_Exact:
  definition result.business_net_income equals $14,047.50
  definition result.long_generation_period_net_income equals $0.00
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals true
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $0.00
  definition result.public_benefits_income equals $0.00
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $0.00
  definition result.non_exempt_income_including_business equals $0.00
  definition result.employment_income_reduction equals $0.00
  definition result.started_economic_activity equals false
  definition result.within_first_or_next_positive_period equals false
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $0.00
  assertion result.activity_income_reduction = $8,498.00
  assertion result.startup_reduction = $0.00
  assertion result.business_net_income_after_reductions = $5,549.50
```
# Art. 32.2.1.º a) a) y b), frontera de 14.047,5 euros: $14,047.51

```catala
#[test]
declaration scope Test_Reductions_Low_Income_Bracket_Above:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Low_Income_Bracket_Above:
  definition result.business_net_income equals $14,047.51
  definition result.long_generation_period_net_income equals $0.00
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals true
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $0.00
  definition result.public_benefits_income equals $0.00
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $0.00
  definition result.non_exempt_income_including_business equals $0.00
  definition result.employment_income_reduction equals $0.00
  definition result.started_economic_activity equals false
  definition result.within_first_or_next_positive_period equals false
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $0.00
  assertion result.activity_income_reduction = $8,497.99
  assertion result.startup_reduction = $0.00
  assertion result.business_net_income_after_reductions = $5,549.52
```
# Art. 32.2.1.º a), rentas distintas de la actividad: $0.00

```catala
#[test]
declaration scope Test_Reductions_Other_Income_Zero:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Other_Income_Zero:
  definition result.business_net_income equals $10,000.00
  definition result.long_generation_period_net_income equals $0.00
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals true
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $0.00
  definition result.public_benefits_income equals $0.00
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $0.00
  definition result.non_exempt_income_including_business equals $0.00
  definition result.employment_income_reduction equals $0.00
  definition result.started_economic_activity equals false
  definition result.within_first_or_next_positive_period equals false
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $0.00
  assertion result.activity_income_reduction = $8,498.00
  assertion result.startup_reduction = $0.00
  assertion result.business_net_income_after_reductions = $1,502.00
```
# Art. 32.2.1.º a), rentas distintas de la actividad: $6,499.99

```catala
#[test]
declaration scope Test_Reductions_Other_Income_Below:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Other_Income_Below:
  definition result.business_net_income equals $10,000.00
  definition result.long_generation_period_net_income equals $0.00
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals true
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $0.00
  definition result.public_benefits_income equals $0.00
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $6,499.99
  definition result.non_exempt_income_including_business equals $0.00
  definition result.employment_income_reduction equals $0.00
  definition result.started_economic_activity equals false
  definition result.within_first_or_next_positive_period equals false
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $0.00
  assertion result.activity_income_reduction = $8,498.00
  assertion result.startup_reduction = $0.00
  assertion result.business_net_income_after_reductions = $1,502.00
```
# Art. 32.2.1.º a), rentas distintas de la actividad: $6,500.00

```catala
#[test]
declaration scope Test_Reductions_Other_Income_Exact:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Other_Income_Exact:
  definition result.business_net_income equals $10,000.00
  definition result.long_generation_period_net_income equals $0.00
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals true
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $0.00
  definition result.public_benefits_income equals $0.00
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $6,500.00
  definition result.non_exempt_income_including_business equals $0.00
  definition result.employment_income_reduction equals $0.00
  definition result.started_economic_activity equals false
  definition result.within_first_or_next_positive_period equals false
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $0.00
  assertion result.activity_income_reduction = $8,498.00
  assertion result.startup_reduction = $0.00
  assertion result.business_net_income_after_reductions = $1,502.00
```
# Art. 32.2.1.º a), rentas distintas de la actividad: $6,500.01

```catala
#[test]
declaration scope Test_Reductions_Other_Income_Above:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Other_Income_Above:
  definition result.business_net_income equals $10,000.00
  definition result.long_generation_period_net_income equals $0.00
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals true
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $0.00
  definition result.public_benefits_income equals $0.00
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $6,500.01
  definition result.non_exempt_income_including_business equals $0.00
  definition result.employment_income_reduction equals $0.00
  definition result.started_economic_activity equals false
  definition result.within_first_or_next_positive_period equals false
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $0.00
  assertion result.activity_income_reduction = $2,000.00
  assertion result.startup_reduction = $0.00
  assertion result.business_net_income_after_reductions = $8,000.00
```
# Art. 32.2.1.º b) inaplicable sin discapacidad

```catala
#[test]
declaration scope Test_Reductions_Disability_None:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Disability_None:
  definition result.business_net_income equals $400,000.00
  definition result.long_generation_period_net_income equals $0.00
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals true
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $0.00
  definition result.public_benefits_income equals $0.00
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $6,501.00
  definition result.non_exempt_income_including_business equals $0.00
  definition result.employment_income_reduction equals $0.00
  definition result.started_economic_activity equals false
  definition result.within_first_or_next_positive_period equals false
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $0.00
  assertion result.activity_income_reduction = $2,000.00
  assertion result.startup_reduction = $0.00
  assertion result.business_net_income_after_reductions = $398,000.00
```
# Art. 32.2.1.º b): 3.500 euros

```catala
#[test]
declaration scope Test_Reductions_Disability_Between33And65:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Disability_Between33And65:
  definition result.business_net_income equals $400,000.00
  definition result.long_generation_period_net_income equals $0.00
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals true
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $0.00
  definition result.public_benefits_income equals $0.00
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals Between33And65
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $6,501.00
  definition result.non_exempt_income_including_business equals $0.00
  definition result.employment_income_reduction equals $0.00
  definition result.started_economic_activity equals false
  definition result.within_first_or_next_positive_period equals false
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $0.00
  assertion result.activity_income_reduction = $5,500.00
  assertion result.startup_reduction = $0.00
  assertion result.business_net_income_after_reductions = $394,500.00
```
# Art. 32.2.1.º b): 7.750 euros con ayuda de terceras personas

```catala
#[test]
declaration scope Test_Reductions_Disability_Assistance:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Disability_Assistance:
  definition result.business_net_income equals $400,000.00
  definition result.long_generation_period_net_income equals $0.00
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals true
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $0.00
  definition result.public_benefits_income equals $0.00
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals Between33And65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.other_non_exempt_income_excluding_business equals $6,501.00
  definition result.non_exempt_income_including_business equals $0.00
  definition result.employment_income_reduction equals $0.00
  definition result.started_economic_activity equals false
  definition result.within_first_or_next_positive_period equals false
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $0.00
  assertion result.activity_income_reduction = $9,750.00
  assertion result.startup_reduction = $0.00
  assertion result.business_net_income_after_reductions = $390,250.00
```
# Art. 32.2.1.º b): 7.750 euros con grado igual o superior al 65 por 100

```catala
#[test]
declaration scope Test_Reductions_Disability_AtLeast65:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Disability_AtLeast65:
  definition result.business_net_income equals $400,000.00
  definition result.long_generation_period_net_income equals $0.00
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals true
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $0.00
  definition result.public_benefits_income equals $0.00
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $6,501.00
  definition result.non_exempt_income_including_business equals $0.00
  definition result.employment_income_reduction equals $0.00
  definition result.started_economic_activity equals false
  definition result.within_first_or_next_positive_period equals false
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $0.00
  assertion result.activity_income_reduction = $9,750.00
  assertion result.startup_reduction = $0.00
  assertion result.business_net_income_after_reductions = $390,250.00
```
# Art. 32.2.2.º e), prestaciones por desempleo del art. 17.2.a): $0.00

```catala
#[test]
declaration scope Test_Reductions_Public_Benefits_Zero:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Public_Benefits_Zero:
  definition result.business_net_income equals $400,000.00
  definition result.long_generation_period_net_income equals $0.00
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals true
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $0.00
  definition result.public_benefits_income equals $0.00
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $6,501.00
  definition result.non_exempt_income_including_business equals $5,000.00
  definition result.employment_income_reduction equals $0.00
  definition result.started_economic_activity equals false
  definition result.within_first_or_next_positive_period equals false
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $0.00
  assertion result.activity_income_reduction = $2,000.00
  assertion result.startup_reduction = $0.00
  assertion result.business_net_income_after_reductions = $398,000.00
```
# Art. 32.2.2.º e), prestaciones por desempleo del art. 17.2.a): $3,999.99

```catala
#[test]
declaration scope Test_Reductions_Public_Benefits_Below:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Public_Benefits_Below:
  definition result.business_net_income equals $400,000.00
  definition result.long_generation_period_net_income equals $0.00
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals true
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $3,999.99
  definition result.public_benefits_income equals $3,999.99
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $6,501.00
  definition result.non_exempt_income_including_business equals $5,000.00
  definition result.employment_income_reduction equals $0.00
  definition result.started_economic_activity equals false
  definition result.within_first_or_next_positive_period equals false
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $0.00
  assertion result.activity_income_reduction = $2,000.00
  assertion result.startup_reduction = $0.00
  assertion result.business_net_income_after_reductions = $398,000.00
```
# Art. 32.2.2.º e), prestaciones por desempleo del art. 17.2.a): $4,000.00

```catala
#[test]
declaration scope Test_Reductions_Public_Benefits_Exact:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Public_Benefits_Exact:
  definition result.business_net_income equals $400,000.00
  definition result.long_generation_period_net_income equals $0.00
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals true
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $4,000.00
  definition result.public_benefits_income equals $4,000.00
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $6,501.00
  definition result.non_exempt_income_including_business equals $5,000.00
  definition result.employment_income_reduction equals $0.00
  definition result.started_economic_activity equals false
  definition result.within_first_or_next_positive_period equals false
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $0.00
  assertion result.activity_income_reduction = $2,000.00
  assertion result.startup_reduction = $0.00
  assertion result.business_net_income_after_reductions = $398,000.00
```
# Art. 32.2.2.º e), prestaciones por desempleo del art. 17.2.a): $4,000.01

```catala
#[test]
declaration scope Test_Reductions_Public_Benefits_Above:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Public_Benefits_Above:
  definition result.business_net_income equals $400,000.00
  definition result.long_generation_period_net_income equals $0.00
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals true
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $4,000.01
  definition result.public_benefits_income equals $4,000.01
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $6,501.00
  definition result.non_exempt_income_including_business equals $5,000.00
  definition result.employment_income_reduction equals $0.00
  definition result.started_economic_activity equals false
  definition result.within_first_or_next_positive_period equals false
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $0.00
  assertion result.activity_income_reduction = $1,620.00
  assertion result.startup_reduction = $0.00
  assertion result.business_net_income_after_reductions = $398,380.00
```
# Art. 32.2.2.º e): rendimientos del trabajo que no son prestaciones

```catala
#[test]
declaration scope Test_Reductions_Employment_Income_Excludes:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Employment_Income_Excludes:
  definition result.business_net_income equals $400,000.00
  definition result.long_generation_period_net_income equals $0.00
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals true
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $100.00
  definition result.public_benefits_income equals $100.00
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $6,501.00
  definition result.non_exempt_income_including_business equals $5,000.00
  definition result.employment_income_reduction equals $0.00
  definition result.started_economic_activity equals false
  definition result.within_first_or_next_positive_period equals false
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $0.00
  assertion result.activity_income_reduction = $2,000.00
  assertion result.startup_reduction = $0.00
  assertion result.business_net_income_after_reductions = $398,000.00
```
# Art. 32.2.3.º, rentas no exentas inferiores a 12.000 euros: $0.00

```catala
#[test]
declaration scope Test_Reductions_Low_Total_Income_Threshold_Zero:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Low_Total_Income_Threshold_Zero:
  definition result.business_net_income equals $400,000.00
  definition result.long_generation_period_net_income equals $0.00
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals false
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $0.00
  definition result.public_benefits_income equals $0.00
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $0.00
  definition result.non_exempt_income_including_business equals $0.00
  definition result.employment_income_reduction equals $0.00
  definition result.started_economic_activity equals false
  definition result.within_first_or_next_positive_period equals false
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $0.00
  assertion result.activity_income_reduction = $1,620.00
  assertion result.startup_reduction = $0.00
  assertion result.business_net_income_after_reductions = $398,380.00
```
# Art. 32.2.3.º, rentas no exentas inferiores a 12.000 euros: $11,999.99

```catala
#[test]
declaration scope Test_Reductions_Low_Total_Income_Threshold_Below:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Low_Total_Income_Threshold_Below:
  definition result.business_net_income equals $400,000.00
  definition result.long_generation_period_net_income equals $0.00
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals false
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $0.00
  definition result.public_benefits_income equals $0.00
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $0.00
  definition result.non_exempt_income_including_business equals $11,999.99
  definition result.employment_income_reduction equals $0.00
  definition result.started_economic_activity equals false
  definition result.within_first_or_next_positive_period equals false
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $0.00
  assertion result.activity_income_reduction = $0.00
  assertion result.startup_reduction = $0.00
  assertion result.business_net_income_after_reductions = $400,000.00
```
# Art. 32.2.3.º, rentas no exentas inferiores a 12.000 euros: $12,000.00

```catala
#[test]
declaration scope Test_Reductions_Low_Total_Income_Threshold_Exact:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Low_Total_Income_Threshold_Exact:
  definition result.business_net_income equals $400,000.00
  definition result.long_generation_period_net_income equals $0.00
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals false
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $0.00
  definition result.public_benefits_income equals $0.00
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $0.00
  definition result.non_exempt_income_including_business equals $12,000.00
  definition result.employment_income_reduction equals $0.00
  definition result.started_economic_activity equals false
  definition result.within_first_or_next_positive_period equals false
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $0.00
  assertion result.activity_income_reduction = $0.00
  assertion result.startup_reduction = $0.00
  assertion result.business_net_income_after_reductions = $400,000.00
```
# Art. 32.2.3.º, rentas no exentas inferiores a 12.000 euros: $12,000.01

```catala
#[test]
declaration scope Test_Reductions_Low_Total_Income_Threshold_Above:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Low_Total_Income_Threshold_Above:
  definition result.business_net_income equals $400,000.00
  definition result.long_generation_period_net_income equals $0.00
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals false
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $0.00
  definition result.public_benefits_income equals $0.00
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $0.00
  definition result.non_exempt_income_including_business equals $12,000.01
  definition result.employment_income_reduction equals $0.00
  definition result.started_economic_activity equals false
  definition result.within_first_or_next_positive_period equals false
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $0.00
  assertion result.activity_income_reduction = $0.00
  assertion result.startup_reduction = $0.00
  assertion result.business_net_income_after_reductions = $400,000.00
```
# Art. 32.2.3.º a) y b), frontera de 8.000 euros: $7,999.99

```catala
#[test]
declaration scope Test_Reductions_Low_Total_Income_Bracket_Below:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Low_Total_Income_Bracket_Below:
  definition result.business_net_income equals $400,000.00
  definition result.long_generation_period_net_income equals $0.00
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals false
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $0.00
  definition result.public_benefits_income equals $0.00
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $0.00
  definition result.non_exempt_income_including_business equals $7,999.99
  definition result.employment_income_reduction equals $0.00
  definition result.started_economic_activity equals false
  definition result.within_first_or_next_positive_period equals false
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $0.00
  assertion result.activity_income_reduction = $1,620.00
  assertion result.startup_reduction = $0.00
  assertion result.business_net_income_after_reductions = $398,380.00
```
# Art. 32.2.3.º a) y b), frontera de 8.000 euros: $8,000.00

```catala
#[test]
declaration scope Test_Reductions_Low_Total_Income_Bracket_Exact:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Low_Total_Income_Bracket_Exact:
  definition result.business_net_income equals $400,000.00
  definition result.long_generation_period_net_income equals $0.00
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals false
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $0.00
  definition result.public_benefits_income equals $0.00
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $0.00
  definition result.non_exempt_income_including_business equals $8,000.00
  definition result.employment_income_reduction equals $0.00
  definition result.started_economic_activity equals false
  definition result.within_first_or_next_positive_period equals false
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $0.00
  assertion result.activity_income_reduction = $1,620.00
  assertion result.startup_reduction = $0.00
  assertion result.business_net_income_after_reductions = $398,380.00
```
# Art. 32.2.3.º a) y b), frontera de 8.000 euros: $8,000.01

```catala
#[test]
declaration scope Test_Reductions_Low_Total_Income_Bracket_Above:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Low_Total_Income_Bracket_Above:
  definition result.business_net_income equals $400,000.00
  definition result.long_generation_period_net_income equals $0.00
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals false
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $0.00
  definition result.public_benefits_income equals $0.00
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $0.00
  definition result.non_exempt_income_including_business equals $8,000.01
  definition result.employment_income_reduction equals $0.00
  definition result.started_economic_activity equals false
  definition result.within_first_or_next_positive_period equals false
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $0.00
  assertion result.activity_income_reduction = $1,620.00
  assertion result.startup_reduction = $0.00
  assertion result.business_net_income_after_reductions = $398,380.00
```
# Art. 32.2.3.º, límite conjunto de 3.700 euros con el art. 20: reducción del art. 20 de $0.00

```catala
#[test]
declaration scope Test_Reductions_Art20_Combined_Limit_Zero:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Art20_Combined_Limit_Zero:
  definition result.business_net_income equals $400,000.00
  definition result.long_generation_period_net_income equals $0.00
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals false
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $0.00
  definition result.public_benefits_income equals $0.00
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $0.00
  definition result.non_exempt_income_including_business equals $5,000.00
  definition result.employment_income_reduction equals $0.00
  definition result.started_economic_activity equals false
  definition result.within_first_or_next_positive_period equals false
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $0.00
  assertion result.activity_income_reduction = $1,620.00
  assertion result.startup_reduction = $0.00
  assertion result.business_net_income_after_reductions = $398,380.00
```
# Art. 32.2.3.º, límite conjunto de 3.700 euros con el art. 20: reducción del art. 20 de $3,699.99

```catala
#[test]
declaration scope Test_Reductions_Art20_Combined_Limit_Below:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Art20_Combined_Limit_Below:
  definition result.business_net_income equals $400,000.00
  definition result.long_generation_period_net_income equals $0.00
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals false
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $0.00
  definition result.public_benefits_income equals $0.00
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $0.00
  definition result.non_exempt_income_including_business equals $5,000.00
  definition result.employment_income_reduction equals $3,699.99
  definition result.started_economic_activity equals false
  definition result.within_first_or_next_positive_period equals false
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $0.00
  assertion result.activity_income_reduction = $0.01
  assertion result.startup_reduction = $0.00
  assertion result.business_net_income_after_reductions = $399,999.99
```
# Art. 32.2.3.º, límite conjunto de 3.700 euros con el art. 20: reducción del art. 20 de $3,700.00

```catala
#[test]
declaration scope Test_Reductions_Art20_Combined_Limit_Exact:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Art20_Combined_Limit_Exact:
  definition result.business_net_income equals $400,000.00
  definition result.long_generation_period_net_income equals $0.00
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals false
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $0.00
  definition result.public_benefits_income equals $0.00
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $0.00
  definition result.non_exempt_income_including_business equals $5,000.00
  definition result.employment_income_reduction equals $3,700.00
  definition result.started_economic_activity equals false
  definition result.within_first_or_next_positive_period equals false
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $0.00
  assertion result.activity_income_reduction = $0.00
  assertion result.startup_reduction = $0.00
  assertion result.business_net_income_after_reductions = $400,000.00
```
# Art. 32.2.3.º, límite conjunto de 3.700 euros con el art. 20: reducción del art. 20 de $3,700.01

```catala
#[test]
declaration scope Test_Reductions_Art20_Combined_Limit_Above:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Art20_Combined_Limit_Above:
  definition result.business_net_income equals $400,000.00
  definition result.long_generation_period_net_income equals $0.00
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals false
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $0.00
  definition result.public_benefits_income equals $0.00
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $0.00
  definition result.non_exempt_income_including_business equals $5,000.00
  definition result.employment_income_reduction equals $3,700.01
  definition result.started_economic_activity equals false
  definition result.within_first_or_next_positive_period equals false
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $0.00
  assertion result.activity_income_reduction = $0.00
  assertion result.startup_reduction = $0.00
  assertion result.business_net_income_after_reductions = $400,000.00
```
# Art. 32.2.4.º: el saldo no puede ser negativo (rendimiento neto de 1.000 euros)

```catala
#[test]
declaration scope Test_Reductions_Balance_Not_Negative:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Balance_Not_Negative:
  definition result.business_net_income equals $1,000.00
  definition result.long_generation_period_net_income equals $0.00
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals true
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $0.00
  definition result.public_benefits_income equals $0.00
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $6,501.00
  definition result.non_exempt_income_including_business equals $0.00
  definition result.employment_income_reduction equals $0.00
  definition result.started_economic_activity equals false
  definition result.within_first_or_next_positive_period equals false
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $0.00
  assertion result.activity_income_reduction = $1,000.00
  assertion result.startup_reduction = $0.00
  assertion result.business_net_income_after_reductions = $0.00
```
# Art. 32.2.4.º: rendimiento neto nulo

```catala
#[test]
declaration scope Test_Reductions_Balance_Zero_Income:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Balance_Zero_Income:
  definition result.business_net_income equals $0.00
  definition result.long_generation_period_net_income equals $0.00
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals true
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $0.00
  definition result.public_benefits_income equals $0.00
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $0.00
  definition result.non_exempt_income_including_business equals $0.00
  definition result.employment_income_reduction equals $0.00
  definition result.started_economic_activity equals false
  definition result.within_first_or_next_positive_period equals false
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $0.00
  assertion result.activity_income_reduction = $0.00
  assertion result.startup_reduction = $0.00
  assertion result.business_net_income_after_reductions = $0.00
```
# Art. 32.3, base de la reducción del 20 % con 100.000 euros de límite: rendimiento neto de $2,000.00

```catala
#[test]
declaration scope Test_Reductions_Startup_Cap_Zero:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Startup_Cap_Zero:
  definition result.business_net_income equals $2,000.00
  definition result.long_generation_period_net_income equals $0.00
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals true
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $0.00
  definition result.public_benefits_income equals $0.00
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $0.00
  definition result.non_exempt_income_including_business equals $0.00
  definition result.employment_income_reduction equals $0.00
  definition result.started_economic_activity equals true
  definition result.within_first_or_next_positive_period equals true
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $0.00
  assertion result.activity_income_reduction = $2,000.00
  assertion result.startup_reduction = $0.00
  assertion result.business_net_income_after_reductions = $0.00
```
# Art. 32.3, base de la reducción del 20 % con 100.000 euros de límite: rendimiento neto de $101,999.99

```catala
#[test]
declaration scope Test_Reductions_Startup_Cap_Below:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Startup_Cap_Below:
  definition result.business_net_income equals $101,999.99
  definition result.long_generation_period_net_income equals $0.00
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals true
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $0.00
  definition result.public_benefits_income equals $0.00
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $0.00
  definition result.non_exempt_income_including_business equals $0.00
  definition result.employment_income_reduction equals $0.00
  definition result.started_economic_activity equals true
  definition result.within_first_or_next_positive_period equals true
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $0.00
  assertion result.activity_income_reduction = $2,000.00
  assertion result.startup_reduction_base = $99,999.99
  assertion result.startup_reduction = $20,000.00
  assertion result.business_net_income_after_reductions = $79,999.99
```
# Art. 32.3, base de la reducción del 20 % con 100.000 euros de límite: rendimiento neto de $102,000.00

```catala
#[test]
declaration scope Test_Reductions_Startup_Cap_Exact:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Startup_Cap_Exact:
  definition result.business_net_income equals $102,000.00
  definition result.long_generation_period_net_income equals $0.00
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals true
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $0.00
  definition result.public_benefits_income equals $0.00
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $0.00
  definition result.non_exempt_income_including_business equals $0.00
  definition result.employment_income_reduction equals $0.00
  definition result.started_economic_activity equals true
  definition result.within_first_or_next_positive_period equals true
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $0.00
  assertion result.activity_income_reduction = $2,000.00
  assertion result.startup_reduction_base = $100,000.00
  assertion result.startup_reduction = $20,000.00
  assertion result.business_net_income_after_reductions = $80,000.00
```
# Art. 32.3, base de la reducción del 20 % con 100.000 euros de límite: rendimiento neto de $102,000.01

```catala
#[test]
declaration scope Test_Reductions_Startup_Cap_Above:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Startup_Cap_Above:
  definition result.business_net_income equals $102,000.01
  definition result.long_generation_period_net_income equals $0.00
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals true
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $0.00
  definition result.public_benefits_income equals $0.00
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $0.00
  definition result.non_exempt_income_including_business equals $0.00
  definition result.employment_income_reduction equals $0.00
  definition result.started_economic_activity equals true
  definition result.within_first_or_next_positive_period equals true
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $0.00
  assertion result.activity_income_reduction = $2,000.00
  assertion result.startup_reduction_base = $100,000.01
  assertion result.startup_reduction = $20,000.00
  assertion result.business_net_income_after_reductions = $80,000.01
```
# Art. 32.3, base de la reducción del 20 % con 100.000 euros de límite: rendimiento neto de $500,000.00

```catala
#[test]
declaration scope Test_Reductions_Startup_Cap_Far_Above:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Startup_Cap_Far_Above:
  definition result.business_net_income equals $500,000.00
  definition result.long_generation_period_net_income equals $0.00
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals true
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $0.00
  definition result.public_benefits_income equals $0.00
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $0.00
  definition result.non_exempt_income_including_business equals $0.00
  definition result.employment_income_reduction equals $0.00
  definition result.started_economic_activity equals true
  definition result.within_first_or_next_positive_period equals true
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $0.00
  assertion result.activity_income_reduction = $2,000.00
  assertion result.startup_reduction = $20,000.00
  assertion result.business_net_income_after_reductions = $478,000.00
```
# Art. 32.3: no se inicia actividad

```catala
#[test]
declaration scope Test_Reductions_Startup_Not_Started:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Startup_Not_Started:
  definition result.business_net_income equals $102,000.00
  definition result.long_generation_period_net_income equals $0.00
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals true
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $0.00
  definition result.public_benefits_income equals $0.00
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $0.00
  definition result.non_exempt_income_including_business equals $0.00
  definition result.employment_income_reduction equals $0.00
  definition result.started_economic_activity equals false
  definition result.within_first_or_next_positive_period equals true
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $0.00
  assertion result.activity_income_reduction = $2,000.00
  assertion result.startup_reduction = $0.00
  assertion result.business_net_income_after_reductions = $100,000.00
```
# Art. 32.3: fuera del primer período positivo y el siguiente

```catala
#[test]
declaration scope Test_Reductions_Startup_Outside_Period:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Startup_Outside_Period:
  definition result.business_net_income equals $102,000.00
  definition result.long_generation_period_net_income equals $0.00
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals true
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $0.00
  definition result.public_benefits_income equals $0.00
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $0.00
  definition result.non_exempt_income_including_business equals $0.00
  definition result.employment_income_reduction equals $0.00
  definition result.started_economic_activity equals true
  definition result.within_first_or_next_positive_period equals false
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $0.00
  assertion result.activity_income_reduction = $2,000.00
  assertion result.startup_reduction = $0.00
  assertion result.business_net_income_after_reductions = $100,000.00
```
# Art. 32.3, último párrafo: más del 50 por 100 de ingresos del anterior pagador de rendimientos del trabajo

```catala
#[test]
declaration scope Test_Reductions_Startup_Prior_Employer:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_Startup_Prior_Employer:
  definition result.business_net_income equals $102,000.00
  definition result.long_generation_period_net_income equals $0.00
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals true
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $0.00
  definition result.public_benefits_income equals $0.00
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $0.00
  definition result.non_exempt_income_including_business equals $0.00
  definition result.employment_income_reduction equals $0.00
  definition result.started_economic_activity equals true
  definition result.within_first_or_next_positive_period equals true
  definition result.prior_employment_income_from_main_customer_over_50_percent equals true
  assertion result.generation_period_reduction = $0.00
  assertion result.activity_income_reduction = $2,000.00
  assertion result.startup_reduction = $0.00
  assertion result.business_net_income_after_reductions = $100,000.00
```
# Art. 32 completo: reducción del 30 %, del 20 % y del apartado 2 sobre 50.000 euros

```catala
#[test]
declaration scope Test_Reductions_All_Three_Reductions:
  output result scope Business_objective_and_reductions.BusinessIncomeReductions

scope Test_Reductions_All_Three_Reductions:
  definition result.business_net_income equals $50,000.00
  definition result.long_generation_period_net_income equals $20,000.00
  definition result.notoriously_irregular_net_income equals $0.00
  definition result.imputed_in_single_tax_period equals true
  definition result.activity_regularly_obtains_such_income equals false
  definition result.business_income_determined_by_direct_estimation equals true
  definition result.all_deliveries_to_single_non_related_customer equals true
  definition result.deductible_expenses_within_30_percent_of_gross_income equals true
  definition result.all_formal_obligations_met equals true
  definition result.employment_income equals $0.00
  definition result.public_benefits_income equals $0.00
  definition result.withheld_income_at_least_70_percent equals true
  definition result.no_income_attribution_entity_activity equals true
  definition result.disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.other_non_exempt_income_excluding_business equals $0.00
  definition result.non_exempt_income_including_business equals $0.00
  definition result.employment_income_reduction equals $0.00
  definition result.started_economic_activity equals true
  definition result.within_first_or_next_positive_period equals true
  definition result.prior_employment_income_from_main_customer_over_50_percent equals false
  assertion result.generation_period_reduction = $6,000.00
  assertion result.activity_income_reduction = $2,000.00
  assertion result.startup_reduction = $8,400.00
  assertion result.business_net_income_after_reductions = $33,600.00
```
