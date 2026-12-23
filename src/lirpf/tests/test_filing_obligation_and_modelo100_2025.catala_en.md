> Using Filing_obligation_and_modelo100_2025
> Using Fiscal_types

# Tests de frontera — `Filing_obligation_and_modelo100_2025` (W1-20, arts. 79, 96 y 97 LIRPF, art. 61 RIRPF y Modelo 100)

Cubre la obligación de declarar del artículo 96 LIRPF y del artículo 61 RIRPF y el cierre de la
Oleada 1: la cadena de bases imponibles, base liquidable, cuota íntegra estatal y cuota líquida
estatal que ya calculan los módulos de las tandas anteriores, la agregación de la cuota diferencial
del artículo 79 y el resultado de la autoliquidación del artículo 97.1.

Umbrales del texto fijado en `sources/lirpf_35_2006/2025/BOE-A-2006-20764.md` y en
`sources/lirpf_35_2006/2025/BOE-A-2007-6820.md`: `$0`, `$500.00` (art. 96.2, párrafo «En ningún caso»),
`$1,000.00` (art. 96.2.c y párrafo «En ningún caso»), `$1,500.00` (art. 96.3.a.1.º), `$1,600.00` (art. 96.2.b),
`$15,876.00` (art. 96.3) y `$22,000.00` (art. 96.2.a y 96.3 in fine). Cada umbral `u` se prueba en
`u - $0.01`, `u` y `u + $0.01`, más el caso `$0` de rentas nulas. Coinciden con los umbrales
orientativos del *backlog* salvo el de `$500.00`, que el texto legal fija y el *backlog* no recogía.

Los importes esperados de la cuota íntegra salen de las tablas de los arts. 63.1 y 66.1 del texto
fijado: escala general `escala($30,000.00) = $3,582.75` menos `escala($5,550.00) = $527.25` da
`$3,055.50`, y escala del ahorro `escala($6,000.00) = $570.00`.

## 1. Obligación de declarar — umbrales del artículo 96

Rentas exclusivamente del trabajo de un solo pagador, sin otras rentas: el límite es
`$22,000.00` (art. 96.2.a) hasta el umbral del apartado 3.

```catala
#[test]
declaration scope Test_Filing_Employment_0_00_2025:
  output result scope Filing_obligation_and_modelo100_2025.FilingObligation2025

scope Test_Filing_Employment_0_00_2025:
  definition result.gross_employment_income equals $0.00
  definition result.employment_from_more_than_one_payer equals false
  definition result.second_and_rest_payers_amount equals $0.00
  definition result.only_passive_benefits_with_special_withholding_procedure equals false
  definition result.compensatory_pension_or_food_annuities_received equals false
  definition result.employment_payer_not_obliged_to_withhold equals false
  definition result.employment_income_subject_to_fixed_withholding_rate equals false
  definition result.movable_capital_and_withheld_gains_amount equals $0.00
  definition result.imputed_real_estate_and_non_withheld_income_amount equals $0.00
  definition result.obtains_income_outside_art_96_2_letters equals false
  definition result.total_gross_income equals $0.00
  definition result.net_capital_loss_amount equals $0.00
  definition result.obtains_imputed_income equals false
  definition result.registered_in_reta_or_rem equals false
  definition result.entitled_to_international_double_taxation_deduction equals false
  definition result.base_reducing_contributions_made equals false
  definition result.requests_refund_of_payments_on_account equals false
  assertion result.filing_obligation = false
  assertion result.applicable_employment_income_limit = $22,000.00
  assertion result.must_file = false

#[test]
declaration scope Test_Filing_Employment_22000_00_minus_001_2025:
  output result scope Filing_obligation_and_modelo100_2025.FilingObligation2025

scope Test_Filing_Employment_22000_00_minus_001_2025:
  definition result.gross_employment_income equals $21,999.99
  definition result.employment_from_more_than_one_payer equals false
  definition result.second_and_rest_payers_amount equals $0.00
  definition result.only_passive_benefits_with_special_withholding_procedure equals false
  definition result.compensatory_pension_or_food_annuities_received equals false
  definition result.employment_payer_not_obliged_to_withhold equals false
  definition result.employment_income_subject_to_fixed_withholding_rate equals false
  definition result.movable_capital_and_withheld_gains_amount equals $0.00
  definition result.imputed_real_estate_and_non_withheld_income_amount equals $0.00
  definition result.obtains_income_outside_art_96_2_letters equals false
  definition result.total_gross_income equals $21,999.99
  definition result.net_capital_loss_amount equals $0.00
  definition result.obtains_imputed_income equals false
  definition result.registered_in_reta_or_rem equals false
  definition result.entitled_to_international_double_taxation_deduction equals false
  definition result.base_reducing_contributions_made equals false
  definition result.requests_refund_of_payments_on_account equals false
  assertion result.filing_obligation = false

#[test]
declaration scope Test_Filing_Employment_22000_00_2025:
  output result scope Filing_obligation_and_modelo100_2025.FilingObligation2025

scope Test_Filing_Employment_22000_00_2025:
  definition result.gross_employment_income equals $22,000.00
  definition result.employment_from_more_than_one_payer equals false
  definition result.second_and_rest_payers_amount equals $0.00
  definition result.only_passive_benefits_with_special_withholding_procedure equals false
  definition result.compensatory_pension_or_food_annuities_received equals false
  definition result.employment_payer_not_obliged_to_withhold equals false
  definition result.employment_income_subject_to_fixed_withholding_rate equals false
  definition result.movable_capital_and_withheld_gains_amount equals $0.00
  definition result.imputed_real_estate_and_non_withheld_income_amount equals $0.00
  definition result.obtains_income_outside_art_96_2_letters equals false
  definition result.total_gross_income equals $22,000.00
  definition result.net_capital_loss_amount equals $0.00
  definition result.obtains_imputed_income equals false
  definition result.registered_in_reta_or_rem equals false
  definition result.entitled_to_international_double_taxation_deduction equals false
  definition result.base_reducing_contributions_made equals false
  definition result.requests_refund_of_payments_on_account equals false
  assertion result.filing_obligation = false

#[test]
declaration scope Test_Filing_Employment_22000_00_plus_001_2025:
  output result scope Filing_obligation_and_modelo100_2025.FilingObligation2025

scope Test_Filing_Employment_22000_00_plus_001_2025:
  definition result.gross_employment_income equals $22,000.01
  definition result.employment_from_more_than_one_payer equals false
  definition result.second_and_rest_payers_amount equals $0.00
  definition result.only_passive_benefits_with_special_withholding_procedure equals false
  definition result.compensatory_pension_or_food_annuities_received equals false
  definition result.employment_payer_not_obliged_to_withhold equals false
  definition result.employment_income_subject_to_fixed_withholding_rate equals false
  definition result.movable_capital_and_withheld_gains_amount equals $0.00
  definition result.imputed_real_estate_and_non_withheld_income_amount equals $0.00
  definition result.obtains_income_outside_art_96_2_letters equals false
  definition result.total_gross_income equals $22,000.01
  definition result.net_capital_loss_amount equals $0.00
  definition result.obtains_imputed_income equals false
  definition result.registered_in_reta_or_rem equals false
  definition result.entitled_to_international_double_taxation_deduction equals false
  definition result.base_reducing_contributions_made equals false
  definition result.requests_refund_of_payments_on_account equals false
  assertion result.filing_obligation = true```

## 2. Límite reducido de `$15,876.00` (art. 96.3)

Rendimientos del trabajo de más de un pagador en los que la suma del segundo y restantes supera
`$1,500.00` anuales.

```catala
#[test]
declaration scope Test_Filing_Multi_Payer_15876_00_minus_001_2025:
  output result scope Filing_obligation_and_modelo100_2025.FilingObligation2025

scope Test_Filing_Multi_Payer_15876_00_minus_001_2025:
  definition result.gross_employment_income equals $15,875.99
  definition result.employment_from_more_than_one_payer equals true
  definition result.second_and_rest_payers_amount equals $2,000.00
  definition result.only_passive_benefits_with_special_withholding_procedure equals false
  definition result.compensatory_pension_or_food_annuities_received equals false
  definition result.employment_payer_not_obliged_to_withhold equals false
  definition result.employment_income_subject_to_fixed_withholding_rate equals false
  definition result.movable_capital_and_withheld_gains_amount equals $0.00
  definition result.imputed_real_estate_and_non_withheld_income_amount equals $0.00
  definition result.obtains_income_outside_art_96_2_letters equals false
  definition result.total_gross_income equals $15,875.99
  definition result.net_capital_loss_amount equals $0.00
  definition result.obtains_imputed_income equals false
  definition result.registered_in_reta_or_rem equals false
  definition result.entitled_to_international_double_taxation_deduction equals false
  definition result.base_reducing_contributions_made equals false
  definition result.requests_refund_of_payments_on_account equals false
  assertion result.applicable_employment_income_limit = $15,876.00
  assertion result.filing_obligation = false

#[test]
declaration scope Test_Filing_Multi_Payer_15876_00_2025:
  output result scope Filing_obligation_and_modelo100_2025.FilingObligation2025

scope Test_Filing_Multi_Payer_15876_00_2025:
  definition result.gross_employment_income equals $15,876.00
  definition result.employment_from_more_than_one_payer equals true
  definition result.second_and_rest_payers_amount equals $2,000.00
  definition result.only_passive_benefits_with_special_withholding_procedure equals false
  definition result.compensatory_pension_or_food_annuities_received equals false
  definition result.employment_payer_not_obliged_to_withhold equals false
  definition result.employment_income_subject_to_fixed_withholding_rate equals false
  definition result.movable_capital_and_withheld_gains_amount equals $0.00
  definition result.imputed_real_estate_and_non_withheld_income_amount equals $0.00
  definition result.obtains_income_outside_art_96_2_letters equals false
  definition result.total_gross_income equals $15,876.00
  definition result.net_capital_loss_amount equals $0.00
  definition result.obtains_imputed_income equals false
  definition result.registered_in_reta_or_rem equals false
  definition result.entitled_to_international_double_taxation_deduction equals false
  definition result.base_reducing_contributions_made equals false
  definition result.requests_refund_of_payments_on_account equals false
  assertion result.filing_obligation = false

#[test]
declaration scope Test_Filing_Multi_Payer_15876_00_plus_001_2025:
  output result scope Filing_obligation_and_modelo100_2025.FilingObligation2025

scope Test_Filing_Multi_Payer_15876_00_plus_001_2025:
  definition result.gross_employment_income equals $15,876.01
  definition result.employment_from_more_than_one_payer equals true
  definition result.second_and_rest_payers_amount equals $2,000.00
  definition result.only_passive_benefits_with_special_withholding_procedure equals false
  definition result.compensatory_pension_or_food_annuities_received equals false
  definition result.employment_payer_not_obliged_to_withhold equals false
  definition result.employment_income_subject_to_fixed_withholding_rate equals false
  definition result.movable_capital_and_withheld_gains_amount equals $0.00
  definition result.imputed_real_estate_and_non_withheld_income_amount equals $0.00
  definition result.obtains_income_outside_art_96_2_letters equals false
  definition result.total_gross_income equals $15,876.01
  definition result.net_capital_loss_amount equals $0.00
  definition result.obtains_imputed_income equals false
  definition result.registered_in_reta_or_rem equals false
  definition result.entitled_to_international_double_taxation_deduction equals false
  definition result.base_reducing_contributions_made equals false
  definition result.requests_refund_of_payments_on_account equals false
  assertion result.filing_obligation = true```

## 3. Umbral de `$1,500.00` del segundo y restantes pagadores (art. 96.3.a.1.º)

Con más de un pagador el límite vuelve a `$22,000.00` mientras la suma del segundo y restantes
pagadores no supere `$1,500.00` anuales. El caso `$0` de este umbral es el de un solo pagador y se
prueba en §1, porque «más de un pagador» exige que existan rendimientos del segundo.

```catala
#[test]
declaration scope Test_Filing_Second_Payers_1500_00_minus_001_2025:
  output result scope Filing_obligation_and_modelo100_2025.FilingObligation2025

scope Test_Filing_Second_Payers_1500_00_minus_001_2025:
  definition result.gross_employment_income equals $20,000.00
  definition result.employment_from_more_than_one_payer equals true
  definition result.second_and_rest_payers_amount equals $1,499.99
  definition result.only_passive_benefits_with_special_withholding_procedure equals false
  definition result.compensatory_pension_or_food_annuities_received equals false
  definition result.employment_payer_not_obliged_to_withhold equals false
  definition result.employment_income_subject_to_fixed_withholding_rate equals false
  definition result.movable_capital_and_withheld_gains_amount equals $0.00
  definition result.imputed_real_estate_and_non_withheld_income_amount equals $0.00
  definition result.obtains_income_outside_art_96_2_letters equals false
  definition result.total_gross_income equals $21,499.99
  definition result.net_capital_loss_amount equals $0.00
  definition result.obtains_imputed_income equals false
  definition result.registered_in_reta_or_rem equals false
  definition result.entitled_to_international_double_taxation_deduction equals false
  definition result.base_reducing_contributions_made equals false
  definition result.requests_refund_of_payments_on_account equals false
  assertion result.applicable_employment_income_limit = $22,000.00
  assertion result.filing_obligation = false

#[test]
declaration scope Test_Filing_Second_Payers_1500_00_2025:
  output result scope Filing_obligation_and_modelo100_2025.FilingObligation2025

scope Test_Filing_Second_Payers_1500_00_2025:
  definition result.gross_employment_income equals $20,000.00
  definition result.employment_from_more_than_one_payer equals true
  definition result.second_and_rest_payers_amount equals $1,500.00
  definition result.only_passive_benefits_with_special_withholding_procedure equals false
  definition result.compensatory_pension_or_food_annuities_received equals false
  definition result.employment_payer_not_obliged_to_withhold equals false
  definition result.employment_income_subject_to_fixed_withholding_rate equals false
  definition result.movable_capital_and_withheld_gains_amount equals $0.00
  definition result.imputed_real_estate_and_non_withheld_income_amount equals $0.00
  definition result.obtains_income_outside_art_96_2_letters equals false
  definition result.total_gross_income equals $21,500.00
  definition result.net_capital_loss_amount equals $0.00
  definition result.obtains_imputed_income equals false
  definition result.registered_in_reta_or_rem equals false
  definition result.entitled_to_international_double_taxation_deduction equals false
  definition result.base_reducing_contributions_made equals false
  definition result.requests_refund_of_payments_on_account equals false
  assertion result.applicable_employment_income_limit = $22,000.00
  assertion result.filing_obligation = false

#[test]
declaration scope Test_Filing_Second_Payers_1500_00_plus_001_2025:
  output result scope Filing_obligation_and_modelo100_2025.FilingObligation2025

scope Test_Filing_Second_Payers_1500_00_plus_001_2025:
  definition result.gross_employment_income equals $20,000.00
  definition result.employment_from_more_than_one_payer equals true
  definition result.second_and_rest_payers_amount equals $1,500.01
  definition result.only_passive_benefits_with_special_withholding_procedure equals false
  definition result.compensatory_pension_or_food_annuities_received equals false
  definition result.employment_payer_not_obliged_to_withhold equals false
  definition result.employment_income_subject_to_fixed_withholding_rate equals false
  definition result.movable_capital_and_withheld_gains_amount equals $0.00
  definition result.imputed_real_estate_and_non_withheld_income_amount equals $0.00
  definition result.obtains_income_outside_art_96_2_letters equals false
  definition result.total_gross_income equals $21,500.01
  definition result.net_capital_loss_amount equals $0.00
  definition result.obtains_imputed_income equals false
  definition result.registered_in_reta_or_rem equals false
  definition result.entitled_to_international_double_taxation_deduction equals false
  definition result.base_reducing_contributions_made equals false
  definition result.requests_refund_of_payments_on_account equals false
  assertion result.applicable_employment_income_limit = $15,876.00
  assertion result.filing_obligation = true```

## 4. Prestaciones pasivas del artículo 17.2.a) con procedimiento especial (art. 96.3.a.2.º)

El número 2.º mantiene el límite de `$22,000.00` aunque la suma del segundo y restantes pagadores
supere `$1,500.00`, siempre que los únicos rendimientos del trabajo sean prestaciones pasivas
retenidas por el procedimiento especial.

```catala
#[test]
declaration scope Test_Filing_Passive_Benefits_Keep_22000_2025:
  output result scope Filing_obligation_and_modelo100_2025.FilingObligation2025

scope Test_Filing_Passive_Benefits_Keep_22000_2025:
  definition result.gross_employment_income equals $18,000.00
  definition result.employment_from_more_than_one_payer equals true
  definition result.second_and_rest_payers_amount equals $3,000.00
  definition result.only_passive_benefits_with_special_withholding_procedure equals true
  definition result.compensatory_pension_or_food_annuities_received equals false
  definition result.employment_payer_not_obliged_to_withhold equals false
  definition result.employment_income_subject_to_fixed_withholding_rate equals false
  definition result.movable_capital_and_withheld_gains_amount equals $0.00
  definition result.imputed_real_estate_and_non_withheld_income_amount equals $0.00
  definition result.obtains_income_outside_art_96_2_letters equals false
  definition result.total_gross_income equals $18,000.00
  definition result.net_capital_loss_amount equals $0.00
  definition result.obtains_imputed_income equals false
  definition result.registered_in_reta_or_rem equals false
  definition result.entitled_to_international_double_taxation_deduction equals false
  definition result.base_reducing_contributions_made equals false
  definition result.requests_refund_of_payments_on_account equals false
  assertion result.applicable_employment_income_limit = $22,000.00
  assertion result.filing_obligation = false

#[test]
declaration scope Test_Filing_Passive_Benefits_Without_Special_Procedure_Reduce_Limit_2025:
  output result scope Filing_obligation_and_modelo100_2025.FilingObligation2025

scope Test_Filing_Passive_Benefits_Without_Special_Procedure_Reduce_Limit_2025:
  definition result.gross_employment_income equals $18,000.00
  definition result.employment_from_more_than_one_payer equals true
  definition result.second_and_rest_payers_amount equals $3,000.00
  definition result.only_passive_benefits_with_special_withholding_procedure equals false
  definition result.compensatory_pension_or_food_annuities_received equals false
  definition result.employment_payer_not_obliged_to_withhold equals false
  definition result.employment_income_subject_to_fixed_withholding_rate equals false
  definition result.movable_capital_and_withheld_gains_amount equals $0.00
  definition result.imputed_real_estate_and_non_withheld_income_amount equals $0.00
  definition result.obtains_income_outside_art_96_2_letters equals false
  definition result.total_gross_income equals $18,000.00
  definition result.net_capital_loss_amount equals $0.00
  definition result.obtains_imputed_income equals false
  definition result.registered_in_reta_or_rem equals false
  definition result.entitled_to_international_double_taxation_deduction equals false
  definition result.base_reducing_contributions_made equals false
  definition result.requests_refund_of_payments_on_account equals false
  assertion result.applicable_employment_income_limit = $15,876.00
  assertion result.filing_obligation = true```

## 5. Resto de supuestos del límite reducido (art. 96.3.b, c y d)

Pensiones compensatorias o anualidades por alimentos distintas de las del art. 7, pagador no
obligado a retener y rendimientos sujetos a tipo fijo de retención: los tres bajan el límite a
`$15,876.00` aunque haya un solo pagador.

```catala
#[test]
declaration scope Test_Filing_Compensatory_Pension_Reduces_Limit_2025:
  output result scope Filing_obligation_and_modelo100_2025.FilingObligation2025

scope Test_Filing_Compensatory_Pension_Reduces_Limit_2025:
  definition result.gross_employment_income equals $18,000.00
  definition result.employment_from_more_than_one_payer equals false
  definition result.second_and_rest_payers_amount equals $0.00
  definition result.only_passive_benefits_with_special_withholding_procedure equals false
  definition result.compensatory_pension_or_food_annuities_received equals true
  definition result.employment_payer_not_obliged_to_withhold equals false
  definition result.employment_income_subject_to_fixed_withholding_rate equals false
  definition result.movable_capital_and_withheld_gains_amount equals $0.00
  definition result.imputed_real_estate_and_non_withheld_income_amount equals $0.00
  definition result.obtains_income_outside_art_96_2_letters equals false
  definition result.total_gross_income equals $18,000.00
  definition result.net_capital_loss_amount equals $0.00
  definition result.obtains_imputed_income equals false
  definition result.registered_in_reta_or_rem equals false
  definition result.entitled_to_international_double_taxation_deduction equals false
  definition result.base_reducing_contributions_made equals false
  definition result.requests_refund_of_payments_on_account equals false
  assertion result.applicable_employment_income_limit = $15,876.00
  assertion result.filing_obligation = true

#[test]
declaration scope Test_Filing_Payer_Not_Obliged_To_Withhold_Reduces_Limit_2025:
  output result scope Filing_obligation_and_modelo100_2025.FilingObligation2025

scope Test_Filing_Payer_Not_Obliged_To_Withhold_Reduces_Limit_2025:
  definition result.gross_employment_income equals $18,000.00
  definition result.employment_from_more_than_one_payer equals false
  definition result.second_and_rest_payers_amount equals $0.00
  definition result.only_passive_benefits_with_special_withholding_procedure equals false
  definition result.compensatory_pension_or_food_annuities_received equals false
  definition result.employment_payer_not_obliged_to_withhold equals true
  definition result.employment_income_subject_to_fixed_withholding_rate equals false
  definition result.movable_capital_and_withheld_gains_amount equals $0.00
  definition result.imputed_real_estate_and_non_withheld_income_amount equals $0.00
  definition result.obtains_income_outside_art_96_2_letters equals false
  definition result.total_gross_income equals $18,000.00
  definition result.net_capital_loss_amount equals $0.00
  definition result.obtains_imputed_income equals false
  definition result.registered_in_reta_or_rem equals false
  definition result.entitled_to_international_double_taxation_deduction equals false
  definition result.base_reducing_contributions_made equals false
  definition result.requests_refund_of_payments_on_account equals false
  assertion result.applicable_employment_income_limit = $15,876.00
  assertion result.filing_obligation = true

#[test]
declaration scope Test_Filing_Fixed_Withholding_Rate_Reduces_Limit_2025:
  output result scope Filing_obligation_and_modelo100_2025.FilingObligation2025

scope Test_Filing_Fixed_Withholding_Rate_Reduces_Limit_2025:
  definition result.gross_employment_income equals $18,000.00
  definition result.employment_from_more_than_one_payer equals false
  definition result.second_and_rest_payers_amount equals $0.00
  definition result.only_passive_benefits_with_special_withholding_procedure equals false
  definition result.compensatory_pension_or_food_annuities_received equals false
  definition result.employment_payer_not_obliged_to_withhold equals false
  definition result.employment_income_subject_to_fixed_withholding_rate equals true
  definition result.movable_capital_and_withheld_gains_amount equals $0.00
  definition result.imputed_real_estate_and_non_withheld_income_amount equals $0.00
  definition result.obtains_income_outside_art_96_2_letters equals false
  definition result.total_gross_income equals $18,000.00
  definition result.net_capital_loss_amount equals $0.00
  definition result.obtains_imputed_income equals false
  definition result.registered_in_reta_or_rem equals false
  definition result.entitled_to_international_double_taxation_deduction equals false
  definition result.base_reducing_contributions_made equals false
  definition result.requests_refund_of_payments_on_account equals false
  assertion result.applicable_employment_income_limit = $15,876.00
  assertion result.filing_obligation = true```

## 6. Umbral de `$1,600.00` del capital mobiliario y las ganancias con retención (art. 96.2.b)

```catala
#[test]
declaration scope Test_Filing_Withheld_Gains_1600_00_minus_001_2025:
  output result scope Filing_obligation_and_modelo100_2025.FilingObligation2025

scope Test_Filing_Withheld_Gains_1600_00_minus_001_2025:
  definition result.gross_employment_income equals $10,000.00
  definition result.employment_from_more_than_one_payer equals false
  definition result.second_and_rest_payers_amount equals $0.00
  definition result.only_passive_benefits_with_special_withholding_procedure equals false
  definition result.compensatory_pension_or_food_annuities_received equals false
  definition result.employment_payer_not_obliged_to_withhold equals false
  definition result.employment_income_subject_to_fixed_withholding_rate equals false
  definition result.movable_capital_and_withheld_gains_amount equals $1,599.99
  definition result.imputed_real_estate_and_non_withheld_income_amount equals $0.00
  definition result.obtains_income_outside_art_96_2_letters equals false
  definition result.total_gross_income equals $11,599.99
  definition result.net_capital_loss_amount equals $0.00
  definition result.obtains_imputed_income equals false
  definition result.registered_in_reta_or_rem equals false
  definition result.entitled_to_international_double_taxation_deduction equals false
  definition result.base_reducing_contributions_made equals false
  definition result.requests_refund_of_payments_on_account equals false
  assertion result.filing_obligation = false

#[test]
declaration scope Test_Filing_Withheld_Gains_1600_00_2025:
  output result scope Filing_obligation_and_modelo100_2025.FilingObligation2025

scope Test_Filing_Withheld_Gains_1600_00_2025:
  definition result.gross_employment_income equals $10,000.00
  definition result.employment_from_more_than_one_payer equals false
  definition result.second_and_rest_payers_amount equals $0.00
  definition result.only_passive_benefits_with_special_withholding_procedure equals false
  definition result.compensatory_pension_or_food_annuities_received equals false
  definition result.employment_payer_not_obliged_to_withhold equals false
  definition result.employment_income_subject_to_fixed_withholding_rate equals false
  definition result.movable_capital_and_withheld_gains_amount equals $1,600.00
  definition result.imputed_real_estate_and_non_withheld_income_amount equals $0.00
  definition result.obtains_income_outside_art_96_2_letters equals false
  definition result.total_gross_income equals $11,600.00
  definition result.net_capital_loss_amount equals $0.00
  definition result.obtains_imputed_income equals false
  definition result.registered_in_reta_or_rem equals false
  definition result.entitled_to_international_double_taxation_deduction equals false
  definition result.base_reducing_contributions_made equals false
  definition result.requests_refund_of_payments_on_account equals false
  assertion result.filing_obligation = false

#[test]
declaration scope Test_Filing_Withheld_Gains_1600_00_plus_001_2025:
  output result scope Filing_obligation_and_modelo100_2025.FilingObligation2025

scope Test_Filing_Withheld_Gains_1600_00_plus_001_2025:
  definition result.gross_employment_income equals $10,000.00
  definition result.employment_from_more_than_one_payer equals false
  definition result.second_and_rest_payers_amount equals $0.00
  definition result.only_passive_benefits_with_special_withholding_procedure equals false
  definition result.compensatory_pension_or_food_annuities_received equals false
  definition result.employment_payer_not_obliged_to_withhold equals false
  definition result.employment_income_subject_to_fixed_withholding_rate equals false
  definition result.movable_capital_and_withheld_gains_amount equals $1,600.01
  definition result.imputed_real_estate_and_non_withheld_income_amount equals $0.00
  definition result.obtains_income_outside_art_96_2_letters equals false
  definition result.total_gross_income equals $11,600.01
  definition result.net_capital_loss_amount equals $0.00
  definition result.obtains_imputed_income equals false
  definition result.registered_in_reta_or_rem equals false
  definition result.entitled_to_international_double_taxation_deduction equals false
  definition result.base_reducing_contributions_made equals false
  definition result.requests_refund_of_payments_on_account equals false
  assertion result.filing_obligation = true

#[test]
declaration scope Test_Filing_Income_Outside_The_Letters_Breaks_Exclusivity_2025:
  output result scope Filing_obligation_and_modelo100_2025.FilingObligation2025

scope Test_Filing_Income_Outside_The_Letters_Breaks_Exclusivity_2025:
  definition result.gross_employment_income equals $1,000.00
  definition result.employment_from_more_than_one_payer equals false
  definition result.second_and_rest_payers_amount equals $0.00
  definition result.only_passive_benefits_with_special_withholding_procedure equals false
  definition result.compensatory_pension_or_food_annuities_received equals false
  definition result.employment_payer_not_obliged_to_withhold equals false
  definition result.employment_income_subject_to_fixed_withholding_rate equals false
  definition result.movable_capital_and_withheld_gains_amount equals $0.00
  definition result.imputed_real_estate_and_non_withheld_income_amount equals $0.00
  definition result.obtains_income_outside_art_96_2_letters equals true
  definition result.total_gross_income equals $1,000.00
  definition result.net_capital_loss_amount equals $0.00
  definition result.obtains_imputed_income equals false
  definition result.registered_in_reta_or_rem equals false
  definition result.entitled_to_international_double_taxation_deduction equals false
  definition result.base_reducing_contributions_made equals false
  definition result.requests_refund_of_payments_on_account equals false
  assertion result.filing_obligation = false```

## 7. Umbral de `$1,000.00` de las rentas imputadas y el capital sin retención (art. 96.2.c)

```catala
#[test]
declaration scope Test_Filing_Imputed_Income_1000_00_minus_001_2025:
  output result scope Filing_obligation_and_modelo100_2025.FilingObligation2025

scope Test_Filing_Imputed_Income_1000_00_minus_001_2025:
  definition result.gross_employment_income equals $5,000.00
  definition result.employment_from_more_than_one_payer equals false
  definition result.second_and_rest_payers_amount equals $0.00
  definition result.only_passive_benefits_with_special_withholding_procedure equals false
  definition result.compensatory_pension_or_food_annuities_received equals false
  definition result.employment_payer_not_obliged_to_withhold equals false
  definition result.employment_income_subject_to_fixed_withholding_rate equals false
  definition result.movable_capital_and_withheld_gains_amount equals $0.00
  definition result.imputed_real_estate_and_non_withheld_income_amount equals $999.99
  definition result.obtains_income_outside_art_96_2_letters equals false
  definition result.total_gross_income equals $5,999.99
  definition result.net_capital_loss_amount equals $0.00
  definition result.obtains_imputed_income equals false
  definition result.registered_in_reta_or_rem equals false
  definition result.entitled_to_international_double_taxation_deduction equals false
  definition result.base_reducing_contributions_made equals false
  definition result.requests_refund_of_payments_on_account equals false
  assertion result.filing_obligation = false

#[test]
declaration scope Test_Filing_Imputed_Income_1000_00_2025:
  output result scope Filing_obligation_and_modelo100_2025.FilingObligation2025

scope Test_Filing_Imputed_Income_1000_00_2025:
  definition result.gross_employment_income equals $5,000.00
  definition result.employment_from_more_than_one_payer equals false
  definition result.second_and_rest_payers_amount equals $0.00
  definition result.only_passive_benefits_with_special_withholding_procedure equals false
  definition result.compensatory_pension_or_food_annuities_received equals false
  definition result.employment_payer_not_obliged_to_withhold equals false
  definition result.employment_income_subject_to_fixed_withholding_rate equals false
  definition result.movable_capital_and_withheld_gains_amount equals $0.00
  definition result.imputed_real_estate_and_non_withheld_income_amount equals $1,000.00
  definition result.obtains_income_outside_art_96_2_letters equals false
  definition result.total_gross_income equals $6,000.00
  definition result.net_capital_loss_amount equals $0.00
  definition result.obtains_imputed_income equals false
  definition result.registered_in_reta_or_rem equals false
  definition result.entitled_to_international_double_taxation_deduction equals false
  definition result.base_reducing_contributions_made equals false
  definition result.requests_refund_of_payments_on_account equals false
  assertion result.filing_obligation = false

#[test]
declaration scope Test_Filing_Imputed_Income_1000_00_plus_001_2025:
  output result scope Filing_obligation_and_modelo100_2025.FilingObligation2025

scope Test_Filing_Imputed_Income_1000_00_plus_001_2025:
  definition result.gross_employment_income equals $5,000.00
  definition result.employment_from_more_than_one_payer equals false
  definition result.second_and_rest_payers_amount equals $0.00
  definition result.only_passive_benefits_with_special_withholding_procedure equals false
  definition result.compensatory_pension_or_food_annuities_received equals false
  definition result.employment_payer_not_obliged_to_withhold equals false
  definition result.employment_income_subject_to_fixed_withholding_rate equals false
  definition result.movable_capital_and_withheld_gains_amount equals $0.00
  definition result.imputed_real_estate_and_non_withheld_income_amount equals $1,000.01
  definition result.obtains_income_outside_art_96_2_letters equals false
  definition result.total_gross_income equals $6,000.01
  definition result.net_capital_loss_amount equals $0.00
  definition result.obtains_imputed_income equals false
  definition result.registered_in_reta_or_rem equals false
  definition result.entitled_to_international_double_taxation_deduction equals false
  definition result.base_reducing_contributions_made equals false
  definition result.requests_refund_of_payments_on_account equals false
  assertion result.filing_obligation = true```

## 8. Umbral conjunto de `$1,000.00` del párrafo «En ningún caso» del artículo 96.2

Con rentas que no caben en las letras a), b) y c) —aquí, rentas de actividades económicas— la
obligación desaparece solo si el importe conjunto no supera `$1,000.00` y las pérdidas patrimoniales
son inferiores a `$500.00`.

```catala
#[test]
declaration scope Test_Filing_Joint_Limits_1000_00_minus_001_2025:
  output result scope Filing_obligation_and_modelo100_2025.FilingObligation2025

scope Test_Filing_Joint_Limits_1000_00_minus_001_2025:
  definition result.gross_employment_income equals $999.99
  definition result.employment_from_more_than_one_payer equals false
  definition result.second_and_rest_payers_amount equals $0.00
  definition result.only_passive_benefits_with_special_withholding_procedure equals false
  definition result.compensatory_pension_or_food_annuities_received equals false
  definition result.employment_payer_not_obliged_to_withhold equals false
  definition result.employment_income_subject_to_fixed_withholding_rate equals false
  definition result.movable_capital_and_withheld_gains_amount equals $0.00
  definition result.imputed_real_estate_and_non_withheld_income_amount equals $0.00
  definition result.obtains_income_outside_art_96_2_letters equals true
  definition result.total_gross_income equals $999.99
  definition result.net_capital_loss_amount equals $0.00
  definition result.obtains_imputed_income equals false
  definition result.registered_in_reta_or_rem equals false
  definition result.entitled_to_international_double_taxation_deduction equals false
  definition result.base_reducing_contributions_made equals false
  definition result.requests_refund_of_payments_on_account equals false
  assertion result.filing_obligation = false

#[test]
declaration scope Test_Filing_Joint_Limits_1000_00_2025:
  output result scope Filing_obligation_and_modelo100_2025.FilingObligation2025

scope Test_Filing_Joint_Limits_1000_00_2025:
  definition result.gross_employment_income equals $1,000.00
  definition result.employment_from_more_than_one_payer equals false
  definition result.second_and_rest_payers_amount equals $0.00
  definition result.only_passive_benefits_with_special_withholding_procedure equals false
  definition result.compensatory_pension_or_food_annuities_received equals false
  definition result.employment_payer_not_obliged_to_withhold equals false
  definition result.employment_income_subject_to_fixed_withholding_rate equals false
  definition result.movable_capital_and_withheld_gains_amount equals $0.00
  definition result.imputed_real_estate_and_non_withheld_income_amount equals $0.00
  definition result.obtains_income_outside_art_96_2_letters equals true
  definition result.total_gross_income equals $1,000.00
  definition result.net_capital_loss_amount equals $0.00
  definition result.obtains_imputed_income equals false
  definition result.registered_in_reta_or_rem equals false
  definition result.entitled_to_international_double_taxation_deduction equals false
  definition result.base_reducing_contributions_made equals false
  definition result.requests_refund_of_payments_on_account equals false
  assertion result.filing_obligation = false

#[test]
declaration scope Test_Filing_Joint_Limits_1000_00_plus_001_2025:
  output result scope Filing_obligation_and_modelo100_2025.FilingObligation2025

scope Test_Filing_Joint_Limits_1000_00_plus_001_2025:
  definition result.gross_employment_income equals $1,000.01
  definition result.employment_from_more_than_one_payer equals false
  definition result.second_and_rest_payers_amount equals $0.00
  definition result.only_passive_benefits_with_special_withholding_procedure equals false
  definition result.compensatory_pension_or_food_annuities_received equals false
  definition result.employment_payer_not_obliged_to_withhold equals false
  definition result.employment_income_subject_to_fixed_withholding_rate equals false
  definition result.movable_capital_and_withheld_gains_amount equals $0.00
  definition result.imputed_real_estate_and_non_withheld_income_amount equals $0.00
  definition result.obtains_income_outside_art_96_2_letters equals true
  definition result.total_gross_income equals $1,000.01
  definition result.net_capital_loss_amount equals $0.00
  definition result.obtains_imputed_income equals false
  definition result.registered_in_reta_or_rem equals false
  definition result.entitled_to_international_double_taxation_deduction equals false
  definition result.base_reducing_contributions_made equals false
  definition result.requests_refund_of_payments_on_account equals false
  assertion result.filing_obligation = true```

## 9. Pérdidas patrimoniales de cuantía inferior a `$500.00` (art. 96.2, párrafo «En ningún caso»)

«Pérdidas patrimoniales de cuantía inferior a 500 euros» excluye la obligación solo por debajo del
umbral: en `$500.00` exactos la obligación existe.

```catala
#[test]
declaration scope Test_Filing_Capital_Losses_500_00_minus_001_2025:
  output result scope Filing_obligation_and_modelo100_2025.FilingObligation2025

scope Test_Filing_Capital_Losses_500_00_minus_001_2025:
  definition result.gross_employment_income equals $800.00
  definition result.employment_from_more_than_one_payer equals false
  definition result.second_and_rest_payers_amount equals $0.00
  definition result.only_passive_benefits_with_special_withholding_procedure equals false
  definition result.compensatory_pension_or_food_annuities_received equals false
  definition result.employment_payer_not_obliged_to_withhold equals false
  definition result.employment_income_subject_to_fixed_withholding_rate equals false
  definition result.movable_capital_and_withheld_gains_amount equals $0.00
  definition result.imputed_real_estate_and_non_withheld_income_amount equals $0.00
  definition result.obtains_income_outside_art_96_2_letters equals true
  definition result.total_gross_income equals $800.00
  definition result.net_capital_loss_amount equals $499.99
  definition result.obtains_imputed_income equals false
  definition result.registered_in_reta_or_rem equals false
  definition result.entitled_to_international_double_taxation_deduction equals false
  definition result.base_reducing_contributions_made equals false
  definition result.requests_refund_of_payments_on_account equals false
  assertion result.filing_obligation = false

#[test]
declaration scope Test_Filing_Capital_Losses_500_00_2025:
  output result scope Filing_obligation_and_modelo100_2025.FilingObligation2025

scope Test_Filing_Capital_Losses_500_00_2025:
  definition result.gross_employment_income equals $800.00
  definition result.employment_from_more_than_one_payer equals false
  definition result.second_and_rest_payers_amount equals $0.00
  definition result.only_passive_benefits_with_special_withholding_procedure equals false
  definition result.compensatory_pension_or_food_annuities_received equals false
  definition result.employment_payer_not_obliged_to_withhold equals false
  definition result.employment_income_subject_to_fixed_withholding_rate equals false
  definition result.movable_capital_and_withheld_gains_amount equals $0.00
  definition result.imputed_real_estate_and_non_withheld_income_amount equals $0.00
  definition result.obtains_income_outside_art_96_2_letters equals true
  definition result.total_gross_income equals $800.00
  definition result.net_capital_loss_amount equals $500.00
  definition result.obtains_imputed_income equals false
  definition result.registered_in_reta_or_rem equals false
  definition result.entitled_to_international_double_taxation_deduction equals false
  definition result.base_reducing_contributions_made equals false
  definition result.requests_refund_of_payments_on_account equals false
  assertion result.filing_obligation = true

#[test]
declaration scope Test_Filing_Capital_Losses_500_00_plus_001_2025:
  output result scope Filing_obligation_and_modelo100_2025.FilingObligation2025

scope Test_Filing_Capital_Losses_500_00_plus_001_2025:
  definition result.gross_employment_income equals $800.00
  definition result.employment_from_more_than_one_payer equals false
  definition result.second_and_rest_payers_amount equals $0.00
  definition result.only_passive_benefits_with_special_withholding_procedure equals false
  definition result.compensatory_pension_or_food_annuities_received equals false
  definition result.employment_payer_not_obliged_to_withhold equals false
  definition result.employment_income_subject_to_fixed_withholding_rate equals false
  definition result.movable_capital_and_withheld_gains_amount equals $0.00
  definition result.imputed_real_estate_and_non_withheld_income_amount equals $0.00
  definition result.obtains_income_outside_art_96_2_letters equals true
  definition result.total_gross_income equals $800.00
  definition result.net_capital_loss_amount equals $500.01
  definition result.obtains_imputed_income equals false
  definition result.registered_in_reta_or_rem equals false
  definition result.entitled_to_international_double_taxation_deduction equals false
  definition result.base_reducing_contributions_made equals false
  definition result.requests_refund_of_payments_on_account equals false
  assertion result.filing_obligation = true```

## 10. Excepciones a la excepción (art. 96.2, párrafo «No obstante lo anterior», y art. 96.4) y art. 61.4 RIRPF

El alta en el RETA o el REM y el derecho a la deducción por doble imposición internacional o las
aportaciones que reducen la base imponible vuelven a obligar aunque las rentas queden por debajo de
todos los umbrales. La solicitud de devolución de los pagos a cuenta obliga a presentar sin que
nazca la obligación del artículo 96.

```catala
#[test]
declaration scope Test_Filing_Imputed_Income_Outside_Own_Rendimientos_2025:
  output result scope Filing_obligation_and_modelo100_2025.FilingObligation2025

scope Test_Filing_Imputed_Income_Outside_Own_Rendimientos_2025:
  definition result.gross_employment_income equals $900.00
  definition result.employment_from_more_than_one_payer equals false
  definition result.second_and_rest_payers_amount equals $0.00
  definition result.only_passive_benefits_with_special_withholding_procedure equals false
  definition result.compensatory_pension_or_food_annuities_received equals false
  definition result.employment_payer_not_obliged_to_withhold equals false
  definition result.employment_income_subject_to_fixed_withholding_rate equals false
  definition result.movable_capital_and_withheld_gains_amount equals $0.00
  definition result.imputed_real_estate_and_non_withheld_income_amount equals $0.00
  definition result.obtains_income_outside_art_96_2_letters equals true
  definition result.total_gross_income equals $900.00
  definition result.net_capital_loss_amount equals $0.00
  definition result.obtains_imputed_income equals true
  definition result.registered_in_reta_or_rem equals false
  definition result.entitled_to_international_double_taxation_deduction equals false
  definition result.base_reducing_contributions_made equals false
  definition result.requests_refund_of_payments_on_account equals false
  assertion result.filing_obligation = true

#[test]
declaration scope Test_Filing_Self_Employment_Registration_Override_2025:
  output result scope Filing_obligation_and_modelo100_2025.FilingObligation2025

scope Test_Filing_Self_Employment_Registration_Override_2025:
  definition result.gross_employment_income equals $900.00
  definition result.employment_from_more_than_one_payer equals false
  definition result.second_and_rest_payers_amount equals $0.00
  definition result.only_passive_benefits_with_special_withholding_procedure equals false
  definition result.compensatory_pension_or_food_annuities_received equals false
  definition result.employment_payer_not_obliged_to_withhold equals false
  definition result.employment_income_subject_to_fixed_withholding_rate equals false
  definition result.movable_capital_and_withheld_gains_amount equals $0.00
  definition result.imputed_real_estate_and_non_withheld_income_amount equals $0.00
  definition result.obtains_income_outside_art_96_2_letters equals true
  definition result.total_gross_income equals $900.00
  definition result.net_capital_loss_amount equals $0.00
  definition result.obtains_imputed_income equals false
  definition result.registered_in_reta_or_rem equals true
  definition result.entitled_to_international_double_taxation_deduction equals false
  definition result.base_reducing_contributions_made equals false
  definition result.requests_refund_of_payments_on_account equals false
  assertion result.filing_obligation = true

#[test]
declaration scope Test_Filing_International_Double_Taxation_Right_Override_2025:
  output result scope Filing_obligation_and_modelo100_2025.FilingObligation2025

scope Test_Filing_International_Double_Taxation_Right_Override_2025:
  definition result.gross_employment_income equals $900.00
  definition result.employment_from_more_than_one_payer equals false
  definition result.second_and_rest_payers_amount equals $0.00
  definition result.only_passive_benefits_with_special_withholding_procedure equals false
  definition result.compensatory_pension_or_food_annuities_received equals false
  definition result.employment_payer_not_obliged_to_withhold equals false
  definition result.employment_income_subject_to_fixed_withholding_rate equals false
  definition result.movable_capital_and_withheld_gains_amount equals $0.00
  definition result.imputed_real_estate_and_non_withheld_income_amount equals $0.00
  definition result.obtains_income_outside_art_96_2_letters equals true
  definition result.total_gross_income equals $900.00
  definition result.net_capital_loss_amount equals $0.00
  definition result.obtains_imputed_income equals false
  definition result.registered_in_reta_or_rem equals false
  definition result.entitled_to_international_double_taxation_deduction equals true
  definition result.base_reducing_contributions_made equals false
  definition result.requests_refund_of_payments_on_account equals false
  assertion result.filing_obligation = true

#[test]
declaration scope Test_Filing_Base_Reducing_Contributions_Override_2025:
  output result scope Filing_obligation_and_modelo100_2025.FilingObligation2025

scope Test_Filing_Base_Reducing_Contributions_Override_2025:
  definition result.gross_employment_income equals $900.00
  definition result.employment_from_more_than_one_payer equals false
  definition result.second_and_rest_payers_amount equals $0.00
  definition result.only_passive_benefits_with_special_withholding_procedure equals false
  definition result.compensatory_pension_or_food_annuities_received equals false
  definition result.employment_payer_not_obliged_to_withhold equals false
  definition result.employment_income_subject_to_fixed_withholding_rate equals false
  definition result.movable_capital_and_withheld_gains_amount equals $0.00
  definition result.imputed_real_estate_and_non_withheld_income_amount equals $0.00
  definition result.obtains_income_outside_art_96_2_letters equals true
  definition result.total_gross_income equals $900.00
  definition result.net_capital_loss_amount equals $0.00
  definition result.obtains_imputed_income equals false
  definition result.registered_in_reta_or_rem equals false
  definition result.entitled_to_international_double_taxation_deduction equals false
  definition result.base_reducing_contributions_made equals true
  definition result.requests_refund_of_payments_on_account equals false
  assertion result.filing_obligation = true

#[test]
declaration scope Test_Filing_Refund_Request_Requires_Filing_2025:
  output result scope Filing_obligation_and_modelo100_2025.FilingObligation2025

scope Test_Filing_Refund_Request_Requires_Filing_2025:
  definition result.gross_employment_income equals $900.00
  definition result.employment_from_more_than_one_payer equals false
  definition result.second_and_rest_payers_amount equals $0.00
  definition result.only_passive_benefits_with_special_withholding_procedure equals false
  definition result.compensatory_pension_or_food_annuities_received equals false
  definition result.employment_payer_not_obliged_to_withhold equals false
  definition result.employment_income_subject_to_fixed_withholding_rate equals false
  definition result.movable_capital_and_withheld_gains_amount equals $0.00
  definition result.imputed_real_estate_and_non_withheld_income_amount equals $0.00
  definition result.obtains_income_outside_art_96_2_letters equals true
  definition result.total_gross_income equals $900.00
  definition result.net_capital_loss_amount equals $0.00
  definition result.obtains_imputed_income equals false
  definition result.registered_in_reta_or_rem equals false
  definition result.entitled_to_international_double_taxation_deduction equals false
  definition result.base_reducing_contributions_made equals false
  definition result.requests_refund_of_payments_on_account equals true
  assertion result.filing_obligation = false
  assertion result.filing_required_to_request_refund = true
  assertion result.must_file = true
```

## 11. Agregación del resultado del Modelo 100

```catala
#[test]
declaration scope Test_Modelo100_Importe_A_Ingresar_2025:
  output result scope Filing_obligation_and_modelo100_2025.Modelo100StateReturn2025

scope Test_Modelo100_Importe_A_Ingresar_2025:
  definition result.state_net_tax_liability equals $4,000.00
  definition result.regional_net_tax_liability equals $2,000.00
  definition result.international_double_taxation_deduction equals $300.00
  definition result.other_differential_deductions equals $100.00
  definition result.withholdings equals $1,200.00
  definition result.payments_on_account equals $400.00
  assertion result.total_liquid_tax = $5,600.00
  assertion result.differential_tax = $4,000.00
  assertion result.amount_due = $4,000.00
  assertion result.refund_amount = $0.00

#[test]
declaration scope Test_Modelo100_Solicitud_Devolucion_2025:
  output result scope Filing_obligation_and_modelo100_2025.Modelo100StateReturn2025

scope Test_Modelo100_Solicitud_Devolucion_2025:
  definition result.state_net_tax_liability equals $2,000.00
  definition result.regional_net_tax_liability equals $1,000.00
  definition result.international_double_taxation_deduction equals $0.00
  definition result.other_differential_deductions equals $0.00
  definition result.withholdings equals $3,500.00
  definition result.payments_on_account equals $0.00
  assertion result.total_liquid_tax = $3,000.00
  assertion result.differential_tax = $0.00 - $500.00
  assertion result.amount_due = $0.00
  assertion result.refund_amount = $500.00
```
