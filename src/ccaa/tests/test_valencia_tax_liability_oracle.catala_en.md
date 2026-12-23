> Using Valencia_tax_liability

# Oracle independiente — W2-CV-24

Los importes esperados se calculan desde el texto fijado: art. 73 suma las cuotas general y del ahorro; art. 77 resta el 50 % de las deducciones estatales de los apartados 2 a 5 y las deducciones autonómicas, con suelo en cero (apartado 2); art. 4.Uno.t aplica el 10 % a la cuota íntegra autonómica después de esas minoraciones, si hay dos o más descendientes con derecho y la suma de bases imponibles no supera $30,000.00. La DA 48.ª, según ADR 005 §15, reduce la base de esa deducción pero no vuelve a restarse en la cuota líquida del art. 77.

```catala
#[test]
declaration scope Test_Valencia_Tax_Liability_Oracle_Basic_Art73_77:
  output result scope Valencia_tax_liability.ValenciaTaxLiability

scope Test_Valencia_Tax_Liability_Oracle_Basic_Art73_77:
  # Art. 73: 120 + 30 = 150. Art. 77: 150 - (20 / 2) - 10 = 130.
  definition result.general_base_regional_gross_tax equals $120.00
  definition result.savings_base_regional_gross_tax equals $30.00
  definition result.regional_personal_and_family_allowance equals $7,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $20.00
  definition result.regional_deductions equals [$10.00]
  definition result.two_or_more_allowance_generating_descendants equals false
  definition result.family_unit_tax_bases_sum equals $0.00
  definition result.additional_provision_48_deduction_imputed_to_regional_quota equals $0.00
  assertion result.regional_general_gross_tax = $120.00
  assertion result.regional_savings_gross_tax = $30.00
  assertion result.regional_gross_tax = $150.00
  assertion result.regional_allowance_adjustment = $1,450.00
  assertion result.regional_multi_descendant_deduction = $0.00
  assertion result.regional_net_tax_liability = $130.00

#[test]
declaration scope Test_Valencia_Tax_Liability_Oracle_Ten_Percent:
  output result scope Valencia_tax_liability.ValenciaTaxLiability

scope Test_Valencia_Tax_Liability_Oracle_Ten_Percent:
  # Cuota íntegra 100; descendientes elegibles; suma de bases 0 <= 30.000:
  # el 10 % literal del art. 4.Uno.t es 10.
  definition result.general_base_regional_gross_tax equals $100.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  definition result.two_or_more_allowance_generating_descendants equals true
  definition result.family_unit_tax_bases_sum equals $0.00
  definition result.additional_provision_48_deduction_imputed_to_regional_quota equals $0.00
  assertion result.regional_multi_descendant_deduction = $10.00
  assertion result.regional_net_tax_liability = $90.00

#[test]
declaration scope Test_Valencia_Tax_Liability_Oracle_Ten_Percent_Result_Minus_Cent:
  output result scope Valencia_tax_liability.ValenciaTaxLiability

scope Test_Valencia_Tax_Liability_Oracle_Ten_Percent_Result_Minus_Cent:
  # 10 % de $99.90 = $9.99, el céntimo inferior al resultado de 10 % de $100.00.
  definition result.general_base_regional_gross_tax equals $99.90
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  definition result.two_or_more_allowance_generating_descendants equals true
  definition result.family_unit_tax_bases_sum equals $30,000.00
  definition result.additional_provision_48_deduction_imputed_to_regional_quota equals $0.00
  assertion result.regional_multi_descendant_deduction = $9.99

#[test]
declaration scope Test_Valencia_Tax_Liability_Oracle_Ten_Percent_Result_Plus_Cent:
  output result scope Valencia_tax_liability.ValenciaTaxLiability

scope Test_Valencia_Tax_Liability_Oracle_Ten_Percent_Result_Plus_Cent:
  # 10 % de $100.10 = $10.01, el céntimo superior al resultado de 10 % de $100.00.
  definition result.general_base_regional_gross_tax equals $100.10
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  definition result.two_or_more_allowance_generating_descendants equals true
  definition result.family_unit_tax_bases_sum equals $30,000.00
  definition result.additional_provision_48_deduction_imputed_to_regional_quota equals $0.00
  assertion result.regional_multi_descendant_deduction = $10.01

#[test]
declaration scope Test_Valencia_Tax_Liability_Oracle_Family_Base_Threshold_Minus_Cent:
  output result scope Valencia_tax_liability.ValenciaTaxLiability

scope Test_Valencia_Tax_Liability_Oracle_Family_Base_Threshold_Minus_Cent:
  # $30,000.00 - $0.01 cumple el «no sea superior»; 10 % de 100 = 10.
  definition result.general_base_regional_gross_tax equals $100.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  definition result.two_or_more_allowance_generating_descendants equals true
  definition result.family_unit_tax_bases_sum equals $29,999.99
  definition result.additional_provision_48_deduction_imputed_to_regional_quota equals $0.00
  assertion result.regional_multi_descendant_deduction = $10.00

#[test]
declaration scope Test_Valencia_Tax_Liability_Oracle_Family_Base_Threshold_Exact:
  output result scope Valencia_tax_liability.ValenciaTaxLiability

scope Test_Valencia_Tax_Liability_Oracle_Family_Base_Threshold_Exact:
  # $30,000.00 cumple el límite inclusivo; 10 % de 100 = 10.
  definition result.general_base_regional_gross_tax equals $100.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  definition result.two_or_more_allowance_generating_descendants equals true
  definition result.family_unit_tax_bases_sum equals $30,000.00
  definition result.additional_provision_48_deduction_imputed_to_regional_quota equals $0.00
  assertion result.regional_multi_descendant_deduction = $10.00

#[test]
declaration scope Test_Valencia_Tax_Liability_Oracle_Family_Base_Threshold_Plus_Cent:
  output result scope Valencia_tax_liability.ValenciaTaxLiability

scope Test_Valencia_Tax_Liability_Oracle_Family_Base_Threshold_Plus_Cent:
  # $30,000.00 + $0.01 excede «no sea superior»: no procede la deducción t).
  definition result.general_base_regional_gross_tax equals $100.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  definition result.two_or_more_allowance_generating_descendants equals true
  definition result.family_unit_tax_bases_sum equals $30,000.01
  definition result.additional_provision_48_deduction_imputed_to_regional_quota equals $0.00
  assertion result.regional_multi_descendant_deduction = $0.00

#[test]
declaration scope Test_Valencia_Tax_Liability_Oracle_DA48_Base_And_Art77_Separation:
  output result scope Valencia_tax_liability.ValenciaTaxLiability

scope Test_Valencia_Tax_Liability_Oracle_DA48_Base_And_Art77_Separation:
  # Base de t): 200 - 20/2 - 30 - 10 (DA 48) = 150; 10 % = 15.
  # Art. 77.1.b también resta la deducción t): 200 - 10 - 30 - 15 = 145.
  # La DA 48 se aplica después del art. 77 y no se vuelve a restar en esta cuota líquida.
  definition result.general_base_regional_gross_tax equals $180.00
  definition result.savings_base_regional_gross_tax equals $20.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $20.00
  definition result.regional_deductions equals [$30.00]
  definition result.two_or_more_allowance_generating_descendants equals true
  definition result.family_unit_tax_bases_sum equals $30,000.00
  definition result.additional_provision_48_deduction_imputed_to_regional_quota equals $10.00
  assertion result.regional_gross_tax = $200.00
  assertion result.regional_multi_descendant_deduction = $15.00
  assertion result.regional_net_tax_liability = $145.00

#[test]
declaration scope Test_Valencia_Tax_Liability_Oracle_No_Descendant_Eligibility:
  output result scope Valencia_tax_liability.ValenciaTaxLiability

scope Test_Valencia_Tax_Liability_Oracle_No_Descendant_Eligibility:
  # Falta el requisito de que dos o más descendientes generen el derecho al mínimo:
  # la deducción t) no procede aunque el resto de datos cumpla.
  definition result.general_base_regional_gross_tax equals $100.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  definition result.two_or_more_allowance_generating_descendants equals false
  definition result.family_unit_tax_bases_sum equals $0.00
  definition result.additional_provision_48_deduction_imputed_to_regional_quota equals $0.00
  assertion result.regional_multi_descendant_deduction = $0.00

#[test]
declaration scope Test_Valencia_Tax_Liability_Oracle_Empty_Deductions_List:
  output result scope Valencia_tax_liability.ValenciaTaxLiability

scope Test_Valencia_Tax_Liability_Oracle_Empty_Deductions_List:
  # Una lista vacía de otras deducciones suma cero. Base t) = 100 - 0 - 0 = 100; 10 % = 10.
  definition result.general_base_regional_gross_tax equals $100.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  definition result.two_or_more_allowance_generating_descendants equals true
  definition result.family_unit_tax_bases_sum equals $30,000.00
  definition result.additional_provision_48_deduction_imputed_to_regional_quota equals $0.00
  assertion result.regional_multi_descendant_deduction = $10.00
  assertion result.regional_net_tax_liability = $90.00

#[test]
declaration scope Test_Valencia_Tax_Liability_Oracle_Singleton_Deductions_List:
  output result scope Valencia_tax_liability.ValenciaTaxLiability

scope Test_Valencia_Tax_Liability_Oracle_Singleton_Deductions_List:
  # Una sola deducción autonómica de 25: base t) = 100 - 25 = 75, 10 % = 7.50.
  # Art. 77.1.b resta ambas deducciones autonómicas: 100 - 25 - 7.50 = 67.50.
  definition result.general_base_regional_gross_tax equals $100.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$25.00]
  definition result.two_or_more_allowance_generating_descendants equals true
  definition result.family_unit_tax_bases_sum equals $30,000.00
  definition result.additional_provision_48_deduction_imputed_to_regional_quota equals $0.00
  assertion result.regional_multi_descendant_deduction = $7.50
  assertion result.regional_net_tax_liability = $67.50

#[test]
declaration scope Test_Valencia_Tax_Liability_Oracle_Negative_Deduction_Inputs:
  output result scope Valencia_tax_liability.ValenciaTaxLiability

scope Test_Valencia_Tax_Liability_Oracle_Negative_Deduction_Inputs:
  # Entradas negativas literales. Según la convención ADR 003 §4.1, cada sumando que sea deducción
  # conserva suelo $0: las entradas -20, -5 y -10 no aumentan la cuota ni la base de t).
  definition result.general_base_regional_gross_tax equals $100.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals -$20.00
  definition result.regional_deductions equals [-$5.00]
  definition result.two_or_more_allowance_generating_descendants equals true
  definition result.family_unit_tax_bases_sum equals $30,000.00
  definition result.additional_provision_48_deduction_imputed_to_regional_quota equals -$10.00
  assertion result.regional_multi_descendant_deduction = $10.00
  assertion result.regional_net_tax_liability = $90.00

#[test]
declaration scope Test_Valencia_Tax_Liability_Oracle_Art77_Zero_Floor:
  output result scope Valencia_tax_liability.ValenciaTaxLiability

scope Test_Valencia_Tax_Liability_Oracle_Art77_Zero_Floor:
  # Las minoraciones 10 + 50 exceden la cuota íntegra 50; art. 77.2 impide una cuota negativa.
  definition result.general_base_regional_gross_tax equals $40.00
  definition result.savings_base_regional_gross_tax equals $10.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $20.00
  definition result.regional_deductions equals [$50.00]
  definition result.two_or_more_allowance_generating_descendants equals false
  definition result.family_unit_tax_bases_sum equals $30,000.00
  definition result.additional_provision_48_deduction_imputed_to_regional_quota equals $0.00
  assertion result.regional_net_tax_liability = $0.00
```
