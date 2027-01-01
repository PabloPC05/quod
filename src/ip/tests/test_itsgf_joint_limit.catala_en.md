> Using Itsgf_joint_limit

# Tests (Coder) — W5-IP-24 Límite conjunto ITSGF

```catala
#[test]
declaration scope Test_ItsgfJointLimit_60PercentBelow:
  output result scope Itsgf_joint_limit.ItsgfJointLimit
scope Test_ItsgfJointLimit_60PercentBelow:
  definition result.itsgf_gross_tax equals $50,000.00
  definition result.ip_gross_tax equals $20,000.00
  definition result.irpf_gross_tax equals $30,000.00
  definition result.irpf_general_taxable_base equals $99,999.99
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_itsgf_gross_tax equals []
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.limit_amount = $59,999.99
  assertion result.excess_amount = $40,000.01
  assertion result.reduction_amount = $40,000.00
  assertion result.net_gross_tax = $10,000.00

#[test]
declaration scope Test_ItsgfJointLimit_60PercentAt:
  output result scope Itsgf_joint_limit.ItsgfJointLimit
scope Test_ItsgfJointLimit_60PercentAt:
  definition result.itsgf_gross_tax equals $50,000.00
  definition result.ip_gross_tax equals $20,000.00
  definition result.irpf_gross_tax equals $30,000.00
  definition result.irpf_general_taxable_base equals $100,000.00
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_itsgf_gross_tax equals []
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.limit_amount = $60,000.00
  assertion result.excess_amount = $40,000.00
  assertion result.reduction_amount = $40,000.00
  assertion result.net_gross_tax = $10,000.00

#[test]
declaration scope Test_ItsgfJointLimit_60PercentAbove:
  output result scope Itsgf_joint_limit.ItsgfJointLimit
scope Test_ItsgfJointLimit_60PercentAbove:
  definition result.itsgf_gross_tax equals $50,000.00
  definition result.ip_gross_tax equals $20,000.00
  definition result.irpf_gross_tax equals $30,000.00
  definition result.irpf_general_taxable_base equals $100,000.01
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_itsgf_gross_tax equals []
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.limit_amount = $60,000.01
  assertion result.excess_amount = $39,999.99
  assertion result.reduction_amount = $39,999.99
  assertion result.net_gross_tax = $10,000.01

#[test]
declaration scope Test_ItsgfJointLimit_80PercentBelow:
  output result scope Itsgf_joint_limit.ItsgfJointLimit
scope Test_ItsgfJointLimit_80PercentBelow:
  definition result.itsgf_gross_tax equals $50,000.00
  definition result.ip_gross_tax equals $20,000.00
  definition result.irpf_gross_tax equals $30,000.00
  definition result.irpf_general_taxable_base equals $99,999.99
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_itsgf_gross_tax equals []
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.reduction_amount = $40,000.00

#[test]
declaration scope Test_ItsgfJointLimit_80PercentAtAndAbove:
  output result scope Itsgf_joint_limit.ItsgfJointLimit
scope Test_ItsgfJointLimit_80PercentAtAndAbove:
  definition result.itsgf_gross_tax equals $50,000.00
  definition result.ip_gross_tax equals $30,000.00
  definition result.irpf_gross_tax equals $30,000.00
  definition result.irpf_general_taxable_base equals $83,333.33
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_itsgf_gross_tax equals []
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.reduction_amount = $40,000.00
  assertion result.net_gross_tax = $10,000.00
#[test]
declaration scope Test_ItsgfJointLimit_80PercentMinusCent:
  output result scope Itsgf_joint_limit.ItsgfJointLimit
scope Test_ItsgfJointLimit_80PercentMinusCent:
  definition result.itsgf_gross_tax equals $50,000.00
  definition result.ip_gross_tax equals $30,000.00
  definition result.irpf_gross_tax equals $30,000.00
  definition result.irpf_general_taxable_base equals $116,666.68
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_itsgf_gross_tax equals []
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.excess_amount = $39,999.99
  assertion result.reduction_amount = $39,999.99

#[test]
declaration scope Test_ItsgfJointLimit_80PercentExact:
  output result scope Itsgf_joint_limit.ItsgfJointLimit
scope Test_ItsgfJointLimit_80PercentExact:
  definition result.itsgf_gross_tax equals $50,000.00
  definition result.ip_gross_tax equals $30,000.00
  definition result.irpf_gross_tax equals $30,000.00
  definition result.irpf_general_taxable_base equals $116,666.67
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_itsgf_gross_tax equals []
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.excess_amount = $40,000.00
  assertion result.reduction_amount = $40,000.00

#[test]
declaration scope Test_ItsgfJointLimit_80PercentPlusCent:
  output result scope Itsgf_joint_limit.ItsgfJointLimit
scope Test_ItsgfJointLimit_80PercentPlusCent:
  definition result.itsgf_gross_tax equals $50,000.00
  definition result.ip_gross_tax equals $30,000.00
  definition result.irpf_gross_tax equals $30,000.00
  definition result.irpf_general_taxable_base equals $116,666.65
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_itsgf_gross_tax equals []
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.excess_amount = $40,000.01
  assertion result.reduction_amount = $40,000.00

#[test]
declaration scope Test_ItsgfJointLimit_Zero:
  output result scope Itsgf_joint_limit.ItsgfJointLimit
scope Test_ItsgfJointLimit_Zero:
  definition result.itsgf_gross_tax equals $0.00
  definition result.ip_gross_tax equals $0.00
  definition result.irpf_gross_tax equals $0.00
  definition result.irpf_general_taxable_base equals $0.00
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_itsgf_gross_tax equals []
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.excess_amount = $0.00
  assertion result.reduction_amount = $0.00
  assertion result.net_gross_tax = $0.00

#[test]
declaration scope Test_ItsgfJointLimit_ZeroPlusCent:
  output result scope Itsgf_joint_limit.ItsgfJointLimit
scope Test_ItsgfJointLimit_ZeroPlusCent:
  definition result.itsgf_gross_tax equals $0.01
  definition result.ip_gross_tax equals $0.00
  definition result.irpf_gross_tax equals $0.00
  definition result.irpf_general_taxable_base equals $0.00
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_itsgf_gross_tax equals []
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.excess_amount = $0.01
  assertion result.reduction_amount = $0.01
  assertion result.net_gross_tax = $0.00

#[test]
declaration scope Test_ItsgfJointLimit_NegativeMoney:
  output result scope Itsgf_joint_limit.ItsgfJointLimit
scope Test_ItsgfJointLimit_NegativeMoney:
  definition result.itsgf_gross_tax equals -$10.00
  definition result.ip_gross_tax equals -$20.00
  definition result.irpf_gross_tax equals -$30.00
  definition result.irpf_general_taxable_base equals -$1.00
  definition result.irpf_savings_taxable_base equals -$1.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_itsgf_gross_tax equals []
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.limit_amount = $0.00
  assertion result.excess_amount = $0.00
  assertion result.reduction_amount = $0.00
  assertion result.net_gross_tax = $0.00

#[test]
declaration scope Test_ItsgfJointLimit_FamilyReductionProratesAfterFamilyCap:
  output result scope Itsgf_joint_limit.ItsgfJointLimit
scope Test_ItsgfJointLimit_FamilyReductionProratesAfterFamilyCap:
  definition result.itsgf_gross_tax equals $50,000.00
  definition result.ip_gross_tax equals $10,000.00
  definition result.irpf_gross_tax equals $20,000.00
  definition result.irpf_general_taxable_base equals $100,000.00
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.joint_filing_in_family_unit equals true
  definition result.family_unit_itsgf_gross_tax equals [$50,000.00; $50,000.00]
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_ip_gross_tax equals [$10,000.00; $0.00]
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.excess_amount = $70,000.00
  assertion result.reduction_amount = $35,000.00
  assertion result.net_gross_tax = $15,000.00

#[test]
declaration scope Test_ItsgfForeignTaxDeduction_ZeroDivisor:
  output result scope Itsgf_joint_limit.ItsgfForeignTaxDeduction
scope Test_ItsgfForeignTaxDeduction_ZeroDivisor:
  definition result.foreign_tax_paid equals $100.00
  definition result.gross_tax equals $1,000.00
  definition result.liquidable_base equals $0.00
  definition result.foreign_taxed_liquidable_base equals $0.00
  assertion result.effective_average_rate = 0.0
  assertion result.deduction_amount = $0.00

#[test]
declaration scope Test_ItsgfForeignTaxDeduction_Capped:
  output result scope Itsgf_joint_limit.ItsgfForeignTaxDeduction
scope Test_ItsgfForeignTaxDeduction_Capped:
  definition result.foreign_tax_paid equals $100.00
  definition result.gross_tax equals $1,000.00
  definition result.liquidable_base equals $10,000.00
  definition result.foreign_taxed_liquidable_base equals $2,000.00
  assertion result.effective_average_rate = 10.0
  assertion result.deduction_amount = $100.00

#[test]
declaration scope Test_ItsgfCeutaMelillaBonus_ZeroDivisor:
  output result scope Itsgf_joint_limit.ItsgfCeutaMelillaBonus
scope Test_ItsgfCeutaMelillaBonus_ZeroDivisor:
  definition result.ceuta_melilla_assets_value equals $1,000.00
  definition result.total_computable_assets_value equals $0.00
  definition result.gross_tax equals $1,000.00
  assertion result.asset_share = 0.0
  assertion result.bonus_amount = $0.00

#[test]
declaration scope Test_ItsgfCeutaMelillaBonus_75Percent:
  output result scope Itsgf_joint_limit.ItsgfCeutaMelillaBonus
scope Test_ItsgfCeutaMelillaBonus_75Percent:
  definition result.ceuta_melilla_assets_value equals $25,000.00
  definition result.total_computable_assets_value equals $100,000.00
  definition result.gross_tax equals $1,000.00
  assertion result.asset_share = 25%
  assertion result.bonus_amount = $187.50


#[test]
declaration scope Test_ItsgfForeignTaxDeduction_RoundsEffectiveRateBeforeApplying:
  output result scope Itsgf_joint_limit.ItsgfForeignTaxDeduction
scope Test_ItsgfForeignTaxDeduction_RoundsEffectiveRateBeforeApplying:
  definition result.foreign_tax_paid equals $200,000.00
  definition result.gross_tax equals $100,000.00
  definition result.liquidable_base equals $810,000.00
  definition result.foreign_taxed_liquidable_base equals $810,000.00
  assertion result.effective_average_rate = 12.35
  assertion result.deduction_amount = $100,035.00
```

```catala
#[test]
declaration scope Test_Itsgf_Joint_Filing_Excludes_Family_Nonproducing_Assets:
  output result scope Itsgf_joint_limit.ItsgfJointLimit

scope Test_Itsgf_Joint_Filing_Excludes_Family_Nonproducing_Assets:
  definition result.itsgf_gross_tax equals $50000.00
  definition result.ip_gross_tax equals $10000.00
  definition result.irpf_gross_tax equals $0.00
  definition result.irpf_general_taxable_base equals $100000.00
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.joint_filing_in_family_unit equals true
  definition result.family_unit_itsgf_gross_tax equals [$50000.00; $50000.00]
  definition result.family_unit_ip_gross_tax equals [$10000.00; $10000.00]
  definition result.family_unit_itsgf_gross_tax_on_assets_not_producing_irpf_income equals $40000.00
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $5000.00
  assertion result.excess_amount = $15000.00
  assertion result.reduction_amount = $7500.00
  assertion result.net_gross_tax = $42500.00
```

```catala
#[test]
declaration scope Test_ItsgfJointLimit_FamilyExclusionProRataCents:
  output result scope Itsgf_joint_limit.ItsgfJointLimit

scope Test_ItsgfJointLimit_FamilyExclusionProRataCents:
  definition result.itsgf_gross_tax equals $0.02
  definition result.ip_gross_tax equals $0.00
  definition result.irpf_gross_tax equals $0.00
  definition result.irpf_general_taxable_base equals $0.00
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.01
  definition result.joint_filing_in_family_unit equals true
  definition result.family_unit_itsgf_gross_tax equals [$0.02; $0.01]
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_ip_gross_tax equals [$0.00; $0.00]
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.02
  assertion result.excess_amount = $0.01
  assertion result.reduction_amount = $0.01
  assertion result.net_gross_tax = $0.01
```

```catala
# ADR 086: el art. 3.Doce remite a las reglas del art. 31 LIP. La exclusión de bienes
# improductivos no reduce la base del tope del 80 %.
#[test]
declaration scope Test_ItsgfJointLimit_IndividualNonproductiveCapUsesGrossTax:
  output result scope Itsgf_joint_limit.ItsgfJointLimit
scope Test_ItsgfJointLimit_IndividualNonproductiveCapUsesGrossTax:
  definition result.itsgf_gross_tax equals $1,000.00
  definition result.ip_gross_tax equals $0.00
  definition result.irpf_gross_tax equals $100.00
  definition result.irpf_general_taxable_base equals $0.00
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.itsgf_gross_tax_on_assets_not_producing_irpf_income equals $300.00
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_itsgf_gross_tax equals []
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.limit_amount = $0.00
  assertion result.excess_amount = $800.00
  assertion result.reduction_amount = $800.00
  assertion result.net_gross_tax = $200.00

#[test]
declaration scope Test_ItsgfJointLimit_FamilyNonproductiveCapUsesGrossTax:
  output result scope Itsgf_joint_limit.ItsgfJointLimit
scope Test_ItsgfJointLimit_FamilyNonproductiveCapUsesGrossTax:
  definition result.itsgf_gross_tax equals $50,000.00
  definition result.ip_gross_tax equals $10,000.00
  definition result.irpf_gross_tax equals $15,000.00
  definition result.irpf_general_taxable_base equals $0.00
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.joint_filing_in_family_unit equals true
  definition result.family_unit_itsgf_gross_tax equals [$50,000.00; $50,000.00]
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_ip_gross_tax equals [$10,000.00; $10,000.00]
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $5,000.00
  definition result.family_unit_itsgf_gross_tax_on_assets_not_producing_irpf_income equals $40,000.00
  assertion result.limit_amount = $0.00
  assertion result.excess_amount = $90,000.00
  assertion result.reduction_amount = $40,000.00
  assertion result.net_gross_tax = $10,000.00
```
