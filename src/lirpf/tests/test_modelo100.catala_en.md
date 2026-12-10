> Using Filing_obligation_and_modelo100
> Using Fiscal_types
> Using Joint_filing

# Tests de frontera — `Filing_obligation_and_modelo100` (W1-20, arts. 79, 96 y 97 LIRPF, art. 61 RIRPF y Modelo 100)

Cubre la obligación de declarar del artículo 96 LIRPF y del artículo 61 RIRPF y el cierre de la
Oleada 1: la cadena de bases imponibles, base liquidable, cuota íntegra estatal y cuota líquida
estatal que ya calculan los módulos de las tandas anteriores, la agregación de la cuota diferencial
del artículo 79 y el resultado de la autoliquidación del artículo 97.1.

Umbrales del texto fijado en `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` y en
`sources/lirpf_35_2006/2026/BOE-A-2007-6820.md`: `$0`, `$500.00` (art. 96.2, párrafo «En ningún caso»),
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
declaration scope Test_Filing_Employment_0_00:
  output result scope Filing_obligation_and_modelo100.FilingObligation

scope Test_Filing_Employment_0_00:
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
declaration scope Test_Filing_Employment_22000_00_minus_001:
  output result scope Filing_obligation_and_modelo100.FilingObligation

scope Test_Filing_Employment_22000_00_minus_001:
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
declaration scope Test_Filing_Employment_22000_00:
  output result scope Filing_obligation_and_modelo100.FilingObligation

scope Test_Filing_Employment_22000_00:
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
declaration scope Test_Filing_Employment_22000_00_plus_001:
  output result scope Filing_obligation_and_modelo100.FilingObligation

scope Test_Filing_Employment_22000_00_plus_001:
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
declaration scope Test_Filing_Multi_Payer_15876_00_minus_001:
  output result scope Filing_obligation_and_modelo100.FilingObligation

scope Test_Filing_Multi_Payer_15876_00_minus_001:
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
declaration scope Test_Filing_Multi_Payer_15876_00:
  output result scope Filing_obligation_and_modelo100.FilingObligation

scope Test_Filing_Multi_Payer_15876_00:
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
declaration scope Test_Filing_Multi_Payer_15876_00_plus_001:
  output result scope Filing_obligation_and_modelo100.FilingObligation

scope Test_Filing_Multi_Payer_15876_00_plus_001:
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
declaration scope Test_Filing_Second_Payers_1500_00_minus_001:
  output result scope Filing_obligation_and_modelo100.FilingObligation

scope Test_Filing_Second_Payers_1500_00_minus_001:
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
declaration scope Test_Filing_Second_Payers_1500_00:
  output result scope Filing_obligation_and_modelo100.FilingObligation

scope Test_Filing_Second_Payers_1500_00:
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
declaration scope Test_Filing_Second_Payers_1500_00_plus_001:
  output result scope Filing_obligation_and_modelo100.FilingObligation

scope Test_Filing_Second_Payers_1500_00_plus_001:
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
declaration scope Test_Filing_Passive_Benefits_Keep_22000:
  output result scope Filing_obligation_and_modelo100.FilingObligation

scope Test_Filing_Passive_Benefits_Keep_22000:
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
declaration scope Test_Filing_Passive_Benefits_Without_Special_Procedure_Reduce_Limit:
  output result scope Filing_obligation_and_modelo100.FilingObligation

scope Test_Filing_Passive_Benefits_Without_Special_Procedure_Reduce_Limit:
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
declaration scope Test_Filing_Compensatory_Pension_Reduces_Limit:
  output result scope Filing_obligation_and_modelo100.FilingObligation

scope Test_Filing_Compensatory_Pension_Reduces_Limit:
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
declaration scope Test_Filing_Payer_Not_Obliged_To_Withhold_Reduces_Limit:
  output result scope Filing_obligation_and_modelo100.FilingObligation

scope Test_Filing_Payer_Not_Obliged_To_Withhold_Reduces_Limit:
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
declaration scope Test_Filing_Fixed_Withholding_Rate_Reduces_Limit:
  output result scope Filing_obligation_and_modelo100.FilingObligation

scope Test_Filing_Fixed_Withholding_Rate_Reduces_Limit:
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
declaration scope Test_Filing_Withheld_Gains_1600_00_minus_001:
  output result scope Filing_obligation_and_modelo100.FilingObligation

scope Test_Filing_Withheld_Gains_1600_00_minus_001:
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
declaration scope Test_Filing_Withheld_Gains_1600_00:
  output result scope Filing_obligation_and_modelo100.FilingObligation

scope Test_Filing_Withheld_Gains_1600_00:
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
declaration scope Test_Filing_Withheld_Gains_1600_00_plus_001:
  output result scope Filing_obligation_and_modelo100.FilingObligation

scope Test_Filing_Withheld_Gains_1600_00_plus_001:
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
declaration scope Test_Filing_Income_Outside_The_Letters_Breaks_Exclusivity:
  output result scope Filing_obligation_and_modelo100.FilingObligation

scope Test_Filing_Income_Outside_The_Letters_Breaks_Exclusivity:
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
declaration scope Test_Filing_Imputed_Income_1000_00_minus_001:
  output result scope Filing_obligation_and_modelo100.FilingObligation

scope Test_Filing_Imputed_Income_1000_00_minus_001:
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
declaration scope Test_Filing_Imputed_Income_1000_00:
  output result scope Filing_obligation_and_modelo100.FilingObligation

scope Test_Filing_Imputed_Income_1000_00:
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
declaration scope Test_Filing_Imputed_Income_1000_00_plus_001:
  output result scope Filing_obligation_and_modelo100.FilingObligation

scope Test_Filing_Imputed_Income_1000_00_plus_001:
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
declaration scope Test_Filing_Joint_Limits_1000_00_minus_001:
  output result scope Filing_obligation_and_modelo100.FilingObligation

scope Test_Filing_Joint_Limits_1000_00_minus_001:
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
declaration scope Test_Filing_Joint_Limits_1000_00:
  output result scope Filing_obligation_and_modelo100.FilingObligation

scope Test_Filing_Joint_Limits_1000_00:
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
declaration scope Test_Filing_Joint_Limits_1000_00_plus_001:
  output result scope Filing_obligation_and_modelo100.FilingObligation

scope Test_Filing_Joint_Limits_1000_00_plus_001:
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
declaration scope Test_Filing_Capital_Losses_500_00_minus_001:
  output result scope Filing_obligation_and_modelo100.FilingObligation

scope Test_Filing_Capital_Losses_500_00_minus_001:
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
declaration scope Test_Filing_Capital_Losses_500_00:
  output result scope Filing_obligation_and_modelo100.FilingObligation

scope Test_Filing_Capital_Losses_500_00:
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
declaration scope Test_Filing_Capital_Losses_500_00_plus_001:
  output result scope Filing_obligation_and_modelo100.FilingObligation

scope Test_Filing_Capital_Losses_500_00_plus_001:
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
declaration scope Test_Filing_Imputed_Income_Outside_Own_Rendimientos:
  output result scope Filing_obligation_and_modelo100.FilingObligation

scope Test_Filing_Imputed_Income_Outside_Own_Rendimientos:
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
declaration scope Test_Filing_Self_Employment_Registration_Override:
  output result scope Filing_obligation_and_modelo100.FilingObligation

scope Test_Filing_Self_Employment_Registration_Override:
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
declaration scope Test_Filing_International_Double_Taxation_Right_Override:
  output result scope Filing_obligation_and_modelo100.FilingObligation

scope Test_Filing_International_Double_Taxation_Right_Override:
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
declaration scope Test_Filing_Base_Reducing_Contributions_Override:
  output result scope Filing_obligation_and_modelo100.FilingObligation

scope Test_Filing_Base_Reducing_Contributions_Override:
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
declaration scope Test_Filing_Refund_Request_Requires_Filing:
  output result scope Filing_obligation_and_modelo100.FilingObligation

scope Test_Filing_Refund_Request_Requires_Filing:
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
  assertion result.must_file = true```

## 11. `Modelo100StateReturn` — cadena completa y resultado de la autoliquidación

Mínimo personal y familiar de `$5,550.00` (art. 57.1 LIRPF). En `Test_Modelo100_No_Income` la base
liquidable es `$0` y el tipo medio efectivo del art. 80.2 no existe, que es el caso que
`Differential_deductions` resuelve con tipo `0.0` y deducción `$0`.

```catala
#[test]
declaration scope Test_Modelo100_No_Income:
  output result scope Filing_obligation_and_modelo100.Modelo100StateReturn

scope Test_Modelo100_No_Income:
  definition result.net_employment_income equals $0.00
  definition result.net_real_estate_income equals $0.00
  definition result.net_general_movable_capital_income equals $0.00
  definition result.business_net_income_after_reductions equals $0.00
  definition result.imputed_real_estate_income equals $0.00
  definition result.cfc_imputed_income equals $0.00
  definition result.image_rights_imputed_income equals $0.00
  definition result.tax_haven_iic_imputed_income equals $0.00
  definition result.corporate_transparency_imputed_income equals $0.00
  definition result.excess_related_party_income equals $0.00
  definition result.general_capital_gain_or_loss equals $0.00
  definition result.pending_capital_losses_from_prior_years equals $0.00
  definition result.net_movable_capital_income equals $0.00
  definition result.savings_capital_gain_or_loss equals $0.00
  definition result.pending_movable_capital_income_loss_from_prior_years equals $0.00
  definition result.pending_savings_capital_loss_from_prior_years equals $0.00
  definition result.filing_mode equals Individual
  definition result.family_unit_modality equals NotInFamilyUnit
  definition result.lives_with_parent_of_a_member_child equals false
  definition result.prevision_social_reduction equals $0.00
  definition result.disability_plan_reduction equals $0.00
  definition result.protected_patrimony_reduction equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.professional_athletes_mutuality_reduction equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_1_and_68_6_deductions equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.energy_efficiency_housing_deduction equals $0.00
  definition result.electric_vehicle_and_charging_point_deduction equals $0.00
  definition result.regional_general_gross_tax equals $0.00
  definition result.regional_savings_gross_tax equals $0.00
  definition result.regional_net_tax_liability equals $0.00
  definition result.foreign_tax_paid_general equals $0.00
  definition result.foreign_tax_paid_savings equals $0.00
  definition result.foreign_income_general equals $0.00
  definition result.foreign_income_savings equals $0.00
  definition result.positive_income_components_general equals $0.00
  definition result.positive_income_components_savings equals $0.00
  definition result.article_91_and_92_deductions equals $0.00
  definition result.withholdings_art_99_11 equals $0.00
  definition result.prior_regime_payments_on_residence_change equals $0.00
  definition result.withholdings_and_payments_on_account equals $0.00
  definition result.maternity_deduction_against_final_tax_due equals $0.00
  definition result.large_family_and_disability_deduction_against_final_tax_due equals $0.00
  assertion result.general_tax_base = $0.00
  assertion result.savings_tax_base = $0.00
  assertion result.general_taxable_base = $0.00
  assertion result.savings_taxable_base = $0.00
  assertion result.state_gross_tax = $0.00
  assertion result.state_net_tax_liability = $0.00
  assertion result.total_taxable_base = $0.00
  assertion result.total_net_tax_liability = $0.00
  assertion result.payments_on_account = $0.00
  assertion result.final_tax_due = $0.00
  assertion result.self_assessment_result = $0.00

#[test]
declaration scope Test_Modelo100_Employment_Only:
  output result scope Filing_obligation_and_modelo100.Modelo100StateReturn

scope Test_Modelo100_Employment_Only:
  definition result.net_employment_income equals $30,000.00
  definition result.net_real_estate_income equals $0.00
  definition result.net_general_movable_capital_income equals $0.00
  definition result.business_net_income_after_reductions equals $0.00
  definition result.imputed_real_estate_income equals $0.00
  definition result.cfc_imputed_income equals $0.00
  definition result.image_rights_imputed_income equals $0.00
  definition result.tax_haven_iic_imputed_income equals $0.00
  definition result.corporate_transparency_imputed_income equals $0.00
  definition result.excess_related_party_income equals $0.00
  definition result.general_capital_gain_or_loss equals $0.00
  definition result.pending_capital_losses_from_prior_years equals $0.00
  definition result.net_movable_capital_income equals $0.00
  definition result.savings_capital_gain_or_loss equals $0.00
  definition result.pending_movable_capital_income_loss_from_prior_years equals $0.00
  definition result.pending_savings_capital_loss_from_prior_years equals $0.00
  definition result.filing_mode equals Individual
  definition result.family_unit_modality equals NotInFamilyUnit
  definition result.lives_with_parent_of_a_member_child equals false
  definition result.prevision_social_reduction equals $0.00
  definition result.disability_plan_reduction equals $0.00
  definition result.protected_patrimony_reduction equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.professional_athletes_mutuality_reduction equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_1_and_68_6_deductions equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.energy_efficiency_housing_deduction equals $0.00
  definition result.electric_vehicle_and_charging_point_deduction equals $0.00
  definition result.regional_general_gross_tax equals $0.00
  definition result.regional_savings_gross_tax equals $0.00
  definition result.regional_net_tax_liability equals $0.00
  definition result.foreign_tax_paid_general equals $0.00
  definition result.foreign_tax_paid_savings equals $0.00
  definition result.foreign_income_general equals $0.00
  definition result.foreign_income_savings equals $0.00
  definition result.positive_income_components_general equals $30,000.00
  definition result.positive_income_components_savings equals $0.00
  definition result.article_91_and_92_deductions equals $0.00
  definition result.withholdings_art_99_11 equals $0.00
  definition result.prior_regime_payments_on_residence_change equals $0.00
  definition result.withholdings_and_payments_on_account equals $0.00
  definition result.maternity_deduction_against_final_tax_due equals $0.00
  definition result.large_family_and_disability_deduction_against_final_tax_due equals $0.00
  assertion result.general_tax_base = $30,000.00
  assertion result.savings_tax_base = $0.00
  assertion result.general_taxable_base = $30,000.00
  assertion result.state_gross_tax = $3,055.50
  assertion result.state_net_tax_liability = $3,055.50
  assertion result.total_taxable_base = $30,000.00
  assertion result.total_net_tax_liability = $3,055.50
  assertion result.final_tax_due = $3,055.50
  assertion result.self_assessment_result = $3,055.50

#[test]
declaration scope Test_Modelo100_Savings_Income:
  output result scope Filing_obligation_and_modelo100.Modelo100StateReturn

scope Test_Modelo100_Savings_Income:
  definition result.net_employment_income equals $30,000.00
  definition result.net_real_estate_income equals $0.00
  definition result.net_general_movable_capital_income equals $0.00
  definition result.business_net_income_after_reductions equals $0.00
  definition result.imputed_real_estate_income equals $0.00
  definition result.cfc_imputed_income equals $0.00
  definition result.image_rights_imputed_income equals $0.00
  definition result.tax_haven_iic_imputed_income equals $0.00
  definition result.corporate_transparency_imputed_income equals $0.00
  definition result.excess_related_party_income equals $0.00
  definition result.general_capital_gain_or_loss equals $0.00
  definition result.pending_capital_losses_from_prior_years equals $0.00
  definition result.net_movable_capital_income equals $6,000.00
  definition result.savings_capital_gain_or_loss equals $0.00
  definition result.pending_movable_capital_income_loss_from_prior_years equals $0.00
  definition result.pending_savings_capital_loss_from_prior_years equals $0.00
  definition result.filing_mode equals Individual
  definition result.family_unit_modality equals NotInFamilyUnit
  definition result.lives_with_parent_of_a_member_child equals false
  definition result.prevision_social_reduction equals $0.00
  definition result.disability_plan_reduction equals $0.00
  definition result.protected_patrimony_reduction equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.professional_athletes_mutuality_reduction equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_1_and_68_6_deductions equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.energy_efficiency_housing_deduction equals $0.00
  definition result.electric_vehicle_and_charging_point_deduction equals $0.00
  definition result.regional_general_gross_tax equals $0.00
  definition result.regional_savings_gross_tax equals $0.00
  definition result.regional_net_tax_liability equals $0.00
  definition result.foreign_tax_paid_general equals $0.00
  definition result.foreign_tax_paid_savings equals $0.00
  definition result.foreign_income_general equals $0.00
  definition result.foreign_income_savings equals $0.00
  definition result.positive_income_components_general equals $30,000.00
  definition result.positive_income_components_savings equals $6,000.00
  definition result.article_91_and_92_deductions equals $0.00
  definition result.withholdings_art_99_11 equals $0.00
  definition result.prior_regime_payments_on_residence_change equals $0.00
  definition result.withholdings_and_payments_on_account equals $0.00
  definition result.maternity_deduction_against_final_tax_due equals $0.00
  definition result.large_family_and_disability_deduction_against_final_tax_due equals $0.00
  assertion result.general_tax_base = $30,000.00
  assertion result.savings_tax_base = $6,000.00
  assertion result.savings_taxable_base = $6,000.00
  assertion result.state_gross_tax = $3,625.50
  assertion result.total_taxable_base = $36,000.00
  assertion result.total_net_tax_liability = $3,625.50

#[test]
declaration scope Test_Modelo100_Final_Tax_Due_With_Foreign_Income:
  output result scope Filing_obligation_and_modelo100.Modelo100StateReturn

scope Test_Modelo100_Final_Tax_Due_With_Foreign_Income:
  definition result.net_employment_income equals $30,000.00
  definition result.net_real_estate_income equals $0.00
  definition result.net_general_movable_capital_income equals $0.00
  definition result.business_net_income_after_reductions equals $0.00
  definition result.imputed_real_estate_income equals $0.00
  definition result.cfc_imputed_income equals $0.00
  definition result.image_rights_imputed_income equals $0.00
  definition result.tax_haven_iic_imputed_income equals $0.00
  definition result.corporate_transparency_imputed_income equals $0.00
  definition result.excess_related_party_income equals $0.00
  definition result.general_capital_gain_or_loss equals $0.00
  definition result.pending_capital_losses_from_prior_years equals $0.00
  definition result.net_movable_capital_income equals $6,000.00
  definition result.savings_capital_gain_or_loss equals $0.00
  definition result.pending_movable_capital_income_loss_from_prior_years equals $0.00
  definition result.pending_savings_capital_loss_from_prior_years equals $0.00
  definition result.filing_mode equals Individual
  definition result.family_unit_modality equals NotInFamilyUnit
  definition result.lives_with_parent_of_a_member_child equals false
  definition result.prevision_social_reduction equals $0.00
  definition result.disability_plan_reduction equals $0.00
  definition result.protected_patrimony_reduction equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.professional_athletes_mutuality_reduction equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_1_and_68_6_deductions equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.energy_efficiency_housing_deduction equals $0.00
  definition result.electric_vehicle_and_charging_point_deduction equals $0.00
  definition result.regional_general_gross_tax equals $0.00
  definition result.regional_savings_gross_tax equals $0.00
  definition result.regional_net_tax_liability equals $0.00
  definition result.foreign_tax_paid_general equals $900.00
  definition result.foreign_tax_paid_savings equals $0.00
  definition result.foreign_income_general equals $10,000.00
  definition result.foreign_income_savings equals $0.00
  definition result.positive_income_components_general equals $30,000.00
  definition result.positive_income_components_savings equals $6,000.00
  definition result.article_91_and_92_deductions equals $0.00
  definition result.withholdings_art_99_11 equals $0.00
  definition result.prior_regime_payments_on_residence_change equals $0.00
  definition result.withholdings_and_payments_on_account equals $1,500.00
  definition result.maternity_deduction_against_final_tax_due equals $200.00
  definition result.large_family_and_disability_deduction_against_final_tax_due equals $100.00
  assertion result.total_net_tax_liability = $3,625.50
  assertion result.payments_on_account = $2,400.00
  assertion result.final_tax_due = $1,225.50
  assertion result.self_assessment_result = $925.50

#[test]
declaration scope Test_Modelo100_Regional_Net_Tax_Liability_Sums:
  output result scope Filing_obligation_and_modelo100.Modelo100StateReturn

scope Test_Modelo100_Regional_Net_Tax_Liability_Sums:
  definition result.net_employment_income equals $30,000.00
  definition result.net_real_estate_income equals $0.00
  definition result.net_general_movable_capital_income equals $0.00
  definition result.business_net_income_after_reductions equals $0.00
  definition result.imputed_real_estate_income equals $0.00
  definition result.cfc_imputed_income equals $0.00
  definition result.image_rights_imputed_income equals $0.00
  definition result.tax_haven_iic_imputed_income equals $0.00
  definition result.corporate_transparency_imputed_income equals $0.00
  definition result.excess_related_party_income equals $0.00
  definition result.general_capital_gain_or_loss equals $0.00
  definition result.pending_capital_losses_from_prior_years equals $0.00
  definition result.net_movable_capital_income equals $0.00
  definition result.savings_capital_gain_or_loss equals $0.00
  definition result.pending_movable_capital_income_loss_from_prior_years equals $0.00
  definition result.pending_savings_capital_loss_from_prior_years equals $0.00
  definition result.filing_mode equals Individual
  definition result.family_unit_modality equals NotInFamilyUnit
  definition result.lives_with_parent_of_a_member_child equals false
  definition result.prevision_social_reduction equals $0.00
  definition result.disability_plan_reduction equals $0.00
  definition result.protected_patrimony_reduction equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.professional_athletes_mutuality_reduction equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_1_and_68_6_deductions equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.energy_efficiency_housing_deduction equals $0.00
  definition result.electric_vehicle_and_charging_point_deduction equals $0.00
  definition result.regional_general_gross_tax equals $2,000.00
  definition result.regional_savings_gross_tax equals $0.00
  definition result.regional_net_tax_liability equals $2,000.00
  definition result.foreign_tax_paid_general equals $0.00
  definition result.foreign_tax_paid_savings equals $0.00
  definition result.foreign_income_general equals $0.00
  definition result.foreign_income_savings equals $0.00
  definition result.positive_income_components_general equals $30,000.00
  definition result.positive_income_components_savings equals $0.00
  definition result.article_91_and_92_deductions equals $0.00
  definition result.withholdings_art_99_11 equals $0.00
  definition result.prior_regime_payments_on_residence_change equals $0.00
  definition result.withholdings_and_payments_on_account equals $0.00
  definition result.maternity_deduction_against_final_tax_due equals $0.00
  definition result.large_family_and_disability_deduction_against_final_tax_due equals $0.00
  assertion result.total_net_tax_liability = $5,055.50
  assertion result.final_tax_due = $5,055.50

#[test]
declaration scope Test_Modelo100_Prevision_Social_Reduction:
  output result scope Filing_obligation_and_modelo100.Modelo100StateReturn

scope Test_Modelo100_Prevision_Social_Reduction:
  definition result.net_employment_income equals $30,000.00
  definition result.net_real_estate_income equals $0.00
  definition result.net_general_movable_capital_income equals $0.00
  definition result.business_net_income_after_reductions equals $0.00
  definition result.imputed_real_estate_income equals $0.00
  definition result.cfc_imputed_income equals $0.00
  definition result.image_rights_imputed_income equals $0.00
  definition result.tax_haven_iic_imputed_income equals $0.00
  definition result.corporate_transparency_imputed_income equals $0.00
  definition result.excess_related_party_income equals $0.00
  definition result.general_capital_gain_or_loss equals $0.00
  definition result.pending_capital_losses_from_prior_years equals $0.00
  definition result.net_movable_capital_income equals $0.00
  definition result.savings_capital_gain_or_loss equals $0.00
  definition result.pending_movable_capital_income_loss_from_prior_years equals $0.00
  definition result.pending_savings_capital_loss_from_prior_years equals $0.00
  definition result.filing_mode equals Individual
  definition result.family_unit_modality equals NotInFamilyUnit
  definition result.lives_with_parent_of_a_member_child equals false
  definition result.prevision_social_reduction equals $1,000.00
  definition result.disability_plan_reduction equals $0.00
  definition result.protected_patrimony_reduction equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.professional_athletes_mutuality_reduction equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_1_and_68_6_deductions equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.energy_efficiency_housing_deduction equals $0.00
  definition result.electric_vehicle_and_charging_point_deduction equals $0.00
  definition result.regional_general_gross_tax equals $0.00
  definition result.regional_savings_gross_tax equals $0.00
  definition result.regional_net_tax_liability equals $0.00
  definition result.foreign_tax_paid_general equals $0.00
  definition result.foreign_tax_paid_savings equals $0.00
  definition result.foreign_income_general equals $0.00
  definition result.foreign_income_savings equals $0.00
  definition result.positive_income_components_general equals $30,000.00
  definition result.positive_income_components_savings equals $0.00
  definition result.article_91_and_92_deductions equals $0.00
  definition result.withholdings_art_99_11 equals $0.00
  definition result.prior_regime_payments_on_residence_change equals $0.00
  definition result.withholdings_and_payments_on_account equals $0.00
  definition result.maternity_deduction_against_final_tax_due equals $0.00
  definition result.large_family_and_disability_deduction_against_final_tax_due equals $0.00
  assertion result.general_tax_base = $30,000.00
  assertion result.general_taxable_base = $29,000.00
  assertion result.state_gross_tax = $2,905.50

#[test]
declaration scope Test_Modelo100_Article_68_And_DA_50_Deductions:
  output result scope Filing_obligation_and_modelo100.Modelo100StateReturn

scope Test_Modelo100_Article_68_And_DA_50_Deductions:
  definition result.net_employment_income equals $30,000.00
  definition result.net_real_estate_income equals $0.00
  definition result.net_general_movable_capital_income equals $0.00
  definition result.business_net_income_after_reductions equals $0.00
  definition result.imputed_real_estate_income equals $0.00
  definition result.cfc_imputed_income equals $0.00
  definition result.image_rights_imputed_income equals $0.00
  definition result.tax_haven_iic_imputed_income equals $0.00
  definition result.corporate_transparency_imputed_income equals $0.00
  definition result.excess_related_party_income equals $0.00
  definition result.general_capital_gain_or_loss equals $0.00
  definition result.pending_capital_losses_from_prior_years equals $0.00
  definition result.net_movable_capital_income equals $0.00
  definition result.savings_capital_gain_or_loss equals $0.00
  definition result.pending_movable_capital_income_loss_from_prior_years equals $0.00
  definition result.pending_savings_capital_loss_from_prior_years equals $0.00
  definition result.filing_mode equals Individual
  definition result.family_unit_modality equals NotInFamilyUnit
  definition result.lives_with_parent_of_a_member_child equals false
  definition result.prevision_social_reduction equals $0.00
  definition result.disability_plan_reduction equals $0.00
  definition result.protected_patrimony_reduction equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.professional_athletes_mutuality_reduction equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_1_and_68_6_deductions equals $500.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.energy_efficiency_housing_deduction equals $100.00
  definition result.electric_vehicle_and_charging_point_deduction equals $0.00
  definition result.regional_general_gross_tax equals $0.00
  definition result.regional_savings_gross_tax equals $0.00
  definition result.regional_net_tax_liability equals $0.00
  definition result.foreign_tax_paid_general equals $0.00
  definition result.foreign_tax_paid_savings equals $0.00
  definition result.foreign_income_general equals $0.00
  definition result.foreign_income_savings equals $0.00
  definition result.positive_income_components_general equals $30,000.00
  definition result.positive_income_components_savings equals $0.00
  definition result.article_91_and_92_deductions equals $0.00
  definition result.withholdings_art_99_11 equals $0.00
  definition result.prior_regime_payments_on_residence_change equals $0.00
  definition result.withholdings_and_payments_on_account equals $0.00
  definition result.maternity_deduction_against_final_tax_due equals $0.00
  definition result.large_family_and_disability_deduction_against_final_tax_due equals $0.00
  assertion result.state_gross_tax = $3,055.50
  # Art. 67.1 y DA 50.ª.6: la cuota líquida estatal del art. 67 baja de 3.055,50 a
  # 2.555,50 con la deducción del art. 68.1 y a 2.455,50 con la de la DA 50.ª, que es
  # la que el art. 79 suma a la autonómica.
  assertion result.state_net_tax_liability_art_67 = $2,555.50
  assertion result.state_net_tax_liability = $2,455.50
  assertion result.total_net_tax_liability = $2,455.50
  assertion result.final_tax_due = $2,455.50

#[test]
declaration scope Test_Modelo100_Result_To_Be_Refunded:
  output result scope Filing_obligation_and_modelo100.Modelo100StateReturn

scope Test_Modelo100_Result_To_Be_Refunded:
  definition result.net_employment_income equals $30,000.00
  definition result.net_real_estate_income equals $0.00
  definition result.net_general_movable_capital_income equals $0.00
  definition result.business_net_income_after_reductions equals $0.00
  definition result.imputed_real_estate_income equals $0.00
  definition result.cfc_imputed_income equals $0.00
  definition result.image_rights_imputed_income equals $0.00
  definition result.tax_haven_iic_imputed_income equals $0.00
  definition result.corporate_transparency_imputed_income equals $0.00
  definition result.excess_related_party_income equals $0.00
  definition result.general_capital_gain_or_loss equals $0.00
  definition result.pending_capital_losses_from_prior_years equals $0.00
  definition result.net_movable_capital_income equals $0.00
  definition result.savings_capital_gain_or_loss equals $0.00
  definition result.pending_movable_capital_income_loss_from_prior_years equals $0.00
  definition result.pending_savings_capital_loss_from_prior_years equals $0.00
  definition result.filing_mode equals Individual
  definition result.family_unit_modality equals NotInFamilyUnit
  definition result.lives_with_parent_of_a_member_child equals false
  definition result.prevision_social_reduction equals $0.00
  definition result.disability_plan_reduction equals $0.00
  definition result.protected_patrimony_reduction equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.professional_athletes_mutuality_reduction equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_1_and_68_6_deductions equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.energy_efficiency_housing_deduction equals $0.00
  definition result.electric_vehicle_and_charging_point_deduction equals $0.00
  definition result.regional_general_gross_tax equals $0.00
  definition result.regional_savings_gross_tax equals $0.00
  definition result.regional_net_tax_liability equals $0.00
  definition result.foreign_tax_paid_general equals $0.00
  definition result.foreign_tax_paid_savings equals $0.00
  definition result.foreign_income_general equals $0.00
  definition result.foreign_income_savings equals $0.00
  definition result.positive_income_components_general equals $30,000.00
  definition result.positive_income_components_savings equals $0.00
  definition result.article_91_and_92_deductions equals $0.00
  definition result.withholdings_art_99_11 equals $0.00
  definition result.prior_regime_payments_on_residence_change equals $0.00
  definition result.withholdings_and_payments_on_account equals $4,000.00
  definition result.maternity_deduction_against_final_tax_due equals $0.00
  definition result.large_family_and_disability_deduction_against_final_tax_due equals $0.00
  assertion result.final_tax_due = -$944.50
  assertion result.self_assessment_result = -$944.50```


## 12. `Modelo100StateReturn` — la cuota líquida total y sus dos sumandos (arts. 67, 79, DA 58.ª)

El art. 79 define la cuota líquida total como «la suma de las cuotas líquidas, estatal y autonómica». La
estatal es la del art. 67 una vez restadas las deducciones de la DA 50.ª y de la DA 58.ª, que el art. 67 no
incluye, y la autonómica entra como `input` de la Oleada 2. Este caso fija que `state_net_tax_liability` es
la cuota de después de esas dos disposiciones adicionales y que la suma se cumple siempre, con una
deducción de la DA 58.ª distinta de cero:
`energy_efficiency_housing_deduction` y las deducciones del art. 68 valen `$0` y
`electric_vehicle_and_charging_point_deduction` vale `$1,000.00`.

Cadena (arts. 62 y 63.1 con base liquidable general de `$30,000.00` y mínimo personal de `$5,550.00`):
escala sobre la base 3.582,75 menos escala sobre el mínimo 527,25 = cuota íntegra estatal 3.055,50, que es
también la cuota líquida estatal del art. 67 porque no hay deducciones suyas; después de la DA 58.ª,
2.055,50. Con una cuota líquida autonómica de `$1,200.00`, la cuota líquida total es 3.255,50.

```catala
#[test]
declaration scope Test_Modelo100_Total_Net_Tax_Liability_Sums_After_DA_58:
  output result scope Filing_obligation_and_modelo100.Modelo100StateReturn

scope Test_Modelo100_Total_Net_Tax_Liability_Sums_After_DA_58:
  definition result.net_employment_income equals $30,000.00
  definition result.net_real_estate_income equals $0.00
  definition result.net_general_movable_capital_income equals $0.00
  definition result.business_net_income_after_reductions equals $0.00
  definition result.imputed_real_estate_income equals $0.00
  definition result.cfc_imputed_income equals $0.00
  definition result.image_rights_imputed_income equals $0.00
  definition result.tax_haven_iic_imputed_income equals $0.00
  definition result.corporate_transparency_imputed_income equals $0.00
  definition result.excess_related_party_income equals $0.00
  definition result.general_capital_gain_or_loss equals $0.00
  definition result.pending_capital_losses_from_prior_years equals $0.00
  definition result.net_movable_capital_income equals $0.00
  definition result.savings_capital_gain_or_loss equals $0.00
  definition result.pending_movable_capital_income_loss_from_prior_years equals $0.00
  definition result.pending_savings_capital_loss_from_prior_years equals $0.00
  definition result.filing_mode equals Individual
  definition result.family_unit_modality equals NotInFamilyUnit
  definition result.lives_with_parent_of_a_member_child equals false
  definition result.prevision_social_reduction equals $0.00
  definition result.disability_plan_reduction equals $0.00
  definition result.protected_patrimony_reduction equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.professional_athletes_mutuality_reduction equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  # Art. 67.1: sin deducciones propias del art. 67.
  definition result.article_68_1_and_68_6_deductions equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.energy_efficiency_housing_deduction equals $0.00
  # DA 58.ª.5: deducción por vehículos eléctricos y puntos de recarga, que resta de la
  # cuota íntegra estatal después de las deducciones del art. 67.
  definition result.electric_vehicle_and_charging_point_deduction equals $1,000.00
  # Parte autonómica (Oleada 2): la cuota líquida es menor que la íntegra por las
  # deducciones autonómicas, que no son de este *scope*.
  definition result.regional_general_gross_tax equals $1,500.00
  definition result.regional_savings_gross_tax equals $0.00
  definition result.regional_net_tax_liability equals $1,200.00
  definition result.foreign_tax_paid_general equals $0.00
  definition result.foreign_tax_paid_savings equals $0.00
  definition result.foreign_income_general equals $0.00
  definition result.foreign_income_savings equals $0.00
  definition result.positive_income_components_general equals $30,000.00
  definition result.positive_income_components_savings equals $0.00
  definition result.article_91_and_92_deductions equals $0.00
  definition result.withholdings_art_99_11 equals $0.00
  definition result.prior_regime_payments_on_residence_change equals $0.00
  definition result.withholdings_and_payments_on_account equals $0.00
  definition result.maternity_deduction_against_final_tax_due equals $0.00
  definition result.large_family_and_disability_deduction_against_final_tax_due equals $0.00

  # Art. 62 y 63.1: cuota íntegra estatal de la base general, 3.582,75 - 527,25.
  assertion result.general_taxable_base = $30,000.00
  assertion result.general_gross_tax = $4,555.50
  assertion result.total_gross_tax = $4,555.50
  assertion result.state_gross_tax = $3,055.50

  # Art. 67.1 y DA 58.ª.5: la cuota líquida estatal baja de 3.055,50 a 2.055,50.
  assertion result.state_net_tax_liability_art_67 = $3,055.50
  assertion result.state_net_tax_liability = $2,055.50

  # Art. 79: la cuota líquida total es la suma de sus dos sumandos, también cuando la
  # cuota líquida estatal ha bajado por la DA 58.ª.
  assertion result.total_net_tax_liability = $3,255.50
  # El sumando autonómico es el que entra como `input`: 2.055,50 + 1.200,00.
  assertion result.total_net_tax_liability
    = result.state_net_tax_liability + $1,200.00

  # Art. 79: sin deducciones ni retenciones, la cuota diferencial es la cuota líquida
  # total, y no la que había antes de la DA 58.ª.
  assertion result.international_double_taxation_deduction = $0.00
  assertion result.payments_on_account = $0.00
  assertion result.final_tax_due = $3,255.50
```
