> Using Isd_cataluna_inheritance_tax
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# W8-CT-20 — Pruebas del Coder

```catala
#[test]
declaration scope Ct20GroupI0Below:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupI0Below:
  definition result.taxable_base equals -$0.01
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupI
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.0
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $10,000.00
  assertion result.tax_payable = $10,000.00

#[test]
declaration scope Ct20GroupI0At:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupI0At:
  definition result.taxable_base equals $0.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupI
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.0
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $10,000.00
  assertion result.tax_payable = $10,000.00

#[test]
declaration scope Ct20GroupI0Above:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupI0Above:
  definition result.taxable_base equals $0.01
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupI
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.99
  assertion result.regional_bonus_amount = $9,900.00
  assertion result.net_tax = $100.00
  assertion result.tax_payable = $100.00

#[test]
declaration scope Ct20GroupI100000Below:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupI100000Below:
  definition result.taxable_base equals $99,999.99
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupI
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.99
  assertion result.regional_bonus_amount = $9,900.00
  assertion result.net_tax = $100.00
  assertion result.tax_payable = $100.00

#[test]
declaration scope Ct20GroupI100000At:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupI100000At:
  definition result.taxable_base equals $100,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupI
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.99
  assertion result.regional_bonus_amount = $9,900.00
  assertion result.net_tax = $100.00
  assertion result.tax_payable = $100.00

#[test]
declaration scope Ct20GroupI100000Above:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupI100000Above:
  definition result.taxable_base equals $100,000.01
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupI
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.99
  assertion result.regional_bonus_amount = $9,900.00
  assertion result.net_tax = $100.00
  assertion result.tax_payable = $100.00

#[test]
declaration scope Ct20GroupI200000Below:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupI200000Below:
  definition result.taxable_base equals $199,999.99
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupI
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.98
  assertion result.regional_bonus_amount = $9,800.00
  assertion result.net_tax = $200.00
  assertion result.tax_payable = $200.00

#[test]
declaration scope Ct20GroupI200000At:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupI200000At:
  definition result.taxable_base equals $200,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupI
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.98
  assertion result.regional_bonus_amount = $9,800.00
  assertion result.net_tax = $200.00
  assertion result.tax_payable = $200.00

#[test]
declaration scope Ct20GroupI200000Above:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupI200000Above:
  definition result.taxable_base equals $200,000.01
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupI
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.98
  assertion result.regional_bonus_amount = $9,800.00
  assertion result.net_tax = $200.00
  assertion result.tax_payable = $200.00

#[test]
declaration scope Ct20GroupI300000Below:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupI300000Below:
  definition result.taxable_base equals $299,999.99
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupI
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.97
  assertion result.regional_bonus_amount = $9,700.00
  assertion result.net_tax = $300.00
  assertion result.tax_payable = $300.00

#[test]
declaration scope Ct20GroupI300000At:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupI300000At:
  definition result.taxable_base equals $300,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupI
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.97
  assertion result.regional_bonus_amount = $9,700.00
  assertion result.net_tax = $300.00
  assertion result.tax_payable = $300.00

#[test]
declaration scope Ct20GroupI300000Above:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupI300000Above:
  definition result.taxable_base equals $300,000.01
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupI
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.97
  assertion result.regional_bonus_amount = $9,700.00
  assertion result.net_tax = $300.00
  assertion result.tax_payable = $300.00

#[test]
declaration scope Ct20GroupI500000Below:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupI500000Below:
  definition result.taxable_base equals $499,999.99
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupI
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.942
  assertion result.regional_bonus_amount = $9,420.00
  assertion result.net_tax = $580.00
  assertion result.tax_payable = $580.00

#[test]
declaration scope Ct20GroupI500000At:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupI500000At:
  definition result.taxable_base equals $500,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupI
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.942
  assertion result.regional_bonus_amount = $9,420.00
  assertion result.net_tax = $580.00
  assertion result.tax_payable = $580.00

#[test]
declaration scope Ct20GroupI500000Above:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupI500000Above:
  definition result.taxable_base equals $500,000.01
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupI
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.942
  assertion result.regional_bonus_amount = $9,420.00
  assertion result.net_tax = $580.00
  assertion result.tax_payable = $580.00

#[test]
declaration scope Ct20GroupI750000Below:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupI750000Below:
  definition result.taxable_base equals $749,999.99
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupI
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.8947
  assertion result.regional_bonus_amount = $8,947.00
  assertion result.net_tax = $1,053.00
  assertion result.tax_payable = $1,053.00

#[test]
declaration scope Ct20GroupI750000At:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupI750000At:
  definition result.taxable_base equals $750,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupI
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.8947
  assertion result.regional_bonus_amount = $8,947.00
  assertion result.net_tax = $1,053.00
  assertion result.tax_payable = $1,053.00

#[test]
declaration scope Ct20GroupI750000Above:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupI750000Above:
  definition result.taxable_base equals $750,000.01
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupI
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.8947
  assertion result.regional_bonus_amount = $8,947.00
  assertion result.net_tax = $1,053.00
  assertion result.tax_payable = $1,053.00

#[test]
declaration scope Ct20GroupI1000000Below:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupI1000000Below:
  definition result.taxable_base equals $999,999.99
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupI
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.846
  assertion result.regional_bonus_amount = $8,460.00
  assertion result.net_tax = $1,540.00
  assertion result.tax_payable = $1,540.00

#[test]
declaration scope Ct20GroupI1000000At:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupI1000000At:
  definition result.taxable_base equals $1,000,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupI
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.846
  assertion result.regional_bonus_amount = $8,460.00
  assertion result.net_tax = $1,540.00
  assertion result.tax_payable = $1,540.00

#[test]
declaration scope Ct20GroupI1000000Above:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupI1000000Above:
  definition result.taxable_base equals $1,000,000.01
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupI
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.846
  assertion result.regional_bonus_amount = $8,460.00
  assertion result.net_tax = $1,540.00
  assertion result.tax_payable = $1,540.00

#[test]
declaration scope Ct20GroupI1500000Below:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupI1500000Below:
  definition result.taxable_base equals $1,499,999.99
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupI
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.764
  assertion result.regional_bonus_amount = $7,640.00
  assertion result.net_tax = $2,360.00
  assertion result.tax_payable = $2,360.00

#[test]
declaration scope Ct20GroupI1500000At:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupI1500000At:
  definition result.taxable_base equals $1,500,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupI
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.764
  assertion result.regional_bonus_amount = $7,640.00
  assertion result.net_tax = $2,360.00
  assertion result.tax_payable = $2,360.00

#[test]
declaration scope Ct20GroupI1500000Above:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupI1500000Above:
  definition result.taxable_base equals $1,500,000.01
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupI
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.764
  assertion result.regional_bonus_amount = $7,640.00
  assertion result.net_tax = $2,360.00
  assertion result.tax_payable = $2,360.00

#[test]
declaration scope Ct20GroupI2000000Below:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupI2000000Below:
  definition result.taxable_base equals $1,999,999.99
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupI
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.698
  assertion result.regional_bonus_amount = $6,980.00
  assertion result.net_tax = $3,020.00
  assertion result.tax_payable = $3,020.00

#[test]
declaration scope Ct20GroupI2000000At:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupI2000000At:
  definition result.taxable_base equals $2,000,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupI
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.698
  assertion result.regional_bonus_amount = $6,980.00
  assertion result.net_tax = $3,020.00
  assertion result.tax_payable = $3,020.00

#[test]
declaration scope Ct20GroupI2000000Above:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupI2000000Above:
  definition result.taxable_base equals $2,000,000.01
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupI
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.698
  assertion result.regional_bonus_amount = $6,980.00
  assertion result.net_tax = $3,020.00
  assertion result.tax_payable = $3,020.00

#[test]
declaration scope Ct20GroupI2500000Below:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupI2500000Below:
  definition result.taxable_base equals $2,499,999.99
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupI
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.6384
  assertion result.regional_bonus_amount = $6,384.00
  assertion result.net_tax = $3,616.00
  assertion result.tax_payable = $3,616.00

#[test]
declaration scope Ct20GroupI2500000At:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupI2500000At:
  definition result.taxable_base equals $2,500,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupI
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.6384
  assertion result.regional_bonus_amount = $6,384.00
  assertion result.net_tax = $3,616.00
  assertion result.tax_payable = $3,616.00

#[test]
declaration scope Ct20GroupI2500000Above:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupI2500000Above:
  definition result.taxable_base equals $2,500,000.01
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupI
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.6384
  assertion result.regional_bonus_amount = $6,384.00
  assertion result.net_tax = $3,616.00
  assertion result.tax_payable = $3,616.00

#[test]
declaration scope Ct20GroupI3000000Below:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupI3000000Below:
  definition result.taxable_base equals $2,999,999.99
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupI
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.5737
  assertion result.regional_bonus_amount = $5,737.00
  assertion result.net_tax = $4,263.00
  assertion result.tax_payable = $4,263.00

#[test]
declaration scope Ct20GroupI3000000At:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupI3000000At:
  definition result.taxable_base equals $3,000,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupI
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.5737
  assertion result.regional_bonus_amount = $5,737.00
  assertion result.net_tax = $4,263.00
  assertion result.tax_payable = $4,263.00

#[test]
declaration scope Ct20GroupI3000000Above:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupI3000000Above:
  definition result.taxable_base equals $3,000,000.01
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupI
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.5737
  assertion result.regional_bonus_amount = $5,737.00
  assertion result.net_tax = $4,263.00
  assertion result.tax_payable = $4,263.00

#[test]
declaration scope Ct20GroupII0Below:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupII0Below:
  definition result.taxable_base equals -$0.01
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupII
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.0
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $10,000.00
  assertion result.tax_payable = $10,000.00

#[test]
declaration scope Ct20GroupII0At:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupII0At:
  definition result.taxable_base equals $0.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupII
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.0
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $10,000.00
  assertion result.tax_payable = $10,000.00

#[test]
declaration scope Ct20GroupII0Above:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupII0Above:
  definition result.taxable_base equals $0.01
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupII
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.6
  assertion result.regional_bonus_amount = $6,000.00
  assertion result.net_tax = $4,000.00
  assertion result.tax_payable = $4,000.00

#[test]
declaration scope Ct20GroupII100000Below:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupII100000Below:
  definition result.taxable_base equals $99,999.99
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupII
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.6
  assertion result.regional_bonus_amount = $6,000.00
  assertion result.net_tax = $4,000.00
  assertion result.tax_payable = $4,000.00

#[test]
declaration scope Ct20GroupII100000At:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupII100000At:
  definition result.taxable_base equals $100,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupII
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.6
  assertion result.regional_bonus_amount = $6,000.00
  assertion result.net_tax = $4,000.00
  assertion result.tax_payable = $4,000.00

#[test]
declaration scope Ct20GroupII100000Above:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupII100000Above:
  definition result.taxable_base equals $100,000.01
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupII
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.6
  assertion result.regional_bonus_amount = $6,000.00
  assertion result.net_tax = $4,000.00
  assertion result.tax_payable = $4,000.00

#[test]
declaration scope Ct20GroupII200000Below:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupII200000Below:
  definition result.taxable_base equals $199,999.99
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupII
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.575
  assertion result.regional_bonus_amount = $5,750.00
  assertion result.net_tax = $4,250.00
  assertion result.tax_payable = $4,250.00

#[test]
declaration scope Ct20GroupII200000At:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupII200000At:
  definition result.taxable_base equals $200,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupII
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.575
  assertion result.regional_bonus_amount = $5,750.00
  assertion result.net_tax = $4,250.00
  assertion result.tax_payable = $4,250.00

#[test]
declaration scope Ct20GroupII200000Above:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupII200000Above:
  definition result.taxable_base equals $200,000.01
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupII
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.575
  assertion result.regional_bonus_amount = $5,750.00
  assertion result.net_tax = $4,250.00
  assertion result.tax_payable = $4,250.00

#[test]
declaration scope Ct20GroupII300000Below:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupII300000Below:
  definition result.taxable_base equals $299,999.99
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupII
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.55
  assertion result.regional_bonus_amount = $5,500.00
  assertion result.net_tax = $4,500.00
  assertion result.tax_payable = $4,500.00

#[test]
declaration scope Ct20GroupII300000At:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupII300000At:
  definition result.taxable_base equals $300,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupII
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.55
  assertion result.regional_bonus_amount = $5,500.00
  assertion result.net_tax = $4,500.00
  assertion result.tax_payable = $4,500.00

#[test]
declaration scope Ct20GroupII300000Above:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupII300000Above:
  definition result.taxable_base equals $300,000.01
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupII
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.55
  assertion result.regional_bonus_amount = $5,500.00
  assertion result.net_tax = $4,500.00
  assertion result.tax_payable = $4,500.00

#[test]
declaration scope Ct20GroupII500000Below:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupII500000Below:
  definition result.taxable_base equals $499,999.99
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupII
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.51
  assertion result.regional_bonus_amount = $5,100.00
  assertion result.net_tax = $4,900.00
  assertion result.tax_payable = $4,900.00

#[test]
declaration scope Ct20GroupII500000At:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupII500000At:
  definition result.taxable_base equals $500,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupII
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.51
  assertion result.regional_bonus_amount = $5,100.00
  assertion result.net_tax = $4,900.00
  assertion result.tax_payable = $4,900.00

#[test]
declaration scope Ct20GroupII500000Above:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupII500000Above:
  definition result.taxable_base equals $500,000.01
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupII
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.51
  assertion result.regional_bonus_amount = $5,100.00
  assertion result.net_tax = $4,900.00
  assertion result.tax_payable = $4,900.00

#[test]
declaration scope Ct20GroupII750000Below:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupII750000Below:
  definition result.taxable_base equals $749,999.99
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupII
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.4733
  assertion result.regional_bonus_amount = $4,733.00
  assertion result.net_tax = $5,267.00
  assertion result.tax_payable = $5,267.00

#[test]
declaration scope Ct20GroupII750000At:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupII750000At:
  definition result.taxable_base equals $750,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupII
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.4733
  assertion result.regional_bonus_amount = $4,733.00
  assertion result.net_tax = $5,267.00
  assertion result.tax_payable = $5,267.00

#[test]
declaration scope Ct20GroupII750000Above:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupII750000Above:
  definition result.taxable_base equals $750,000.01
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupII
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.4733
  assertion result.regional_bonus_amount = $4,733.00
  assertion result.net_tax = $5,267.00
  assertion result.tax_payable = $5,267.00

#[test]
declaration scope Ct20GroupII1000000Below:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupII1000000Below:
  definition result.taxable_base equals $999,999.99
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupII
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.4425
  assertion result.regional_bonus_amount = $4,425.00
  assertion result.net_tax = $5,575.00
  assertion result.tax_payable = $5,575.00

#[test]
declaration scope Ct20GroupII1000000At:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupII1000000At:
  definition result.taxable_base equals $1,000,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupII
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.4425
  assertion result.regional_bonus_amount = $4,425.00
  assertion result.net_tax = $5,575.00
  assertion result.tax_payable = $5,575.00

#[test]
declaration scope Ct20GroupII1000000Above:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupII1000000Above:
  definition result.taxable_base equals $1,000,000.01
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupII
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.4425
  assertion result.regional_bonus_amount = $4,425.00
  assertion result.net_tax = $5,575.00
  assertion result.tax_payable = $5,575.00

#[test]
declaration scope Ct20GroupII1500000Below:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupII1500000Below:
  definition result.taxable_base equals $1,499,999.99
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupII
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.395
  assertion result.regional_bonus_amount = $3,950.00
  assertion result.net_tax = $6,050.00
  assertion result.tax_payable = $6,050.00

#[test]
declaration scope Ct20GroupII1500000At:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupII1500000At:
  definition result.taxable_base equals $1,500,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupII
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.395
  assertion result.regional_bonus_amount = $3,950.00
  assertion result.net_tax = $6,050.00
  assertion result.tax_payable = $6,050.00

#[test]
declaration scope Ct20GroupII1500000Above:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupII1500000Above:
  definition result.taxable_base equals $1,500,000.01
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupII
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.395
  assertion result.regional_bonus_amount = $3,950.00
  assertion result.net_tax = $6,050.00
  assertion result.tax_payable = $6,050.00

#[test]
declaration scope Ct20GroupII2000000Below:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupII2000000Below:
  definition result.taxable_base equals $1,999,999.99
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupII
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.3587
  assertion result.regional_bonus_amount = $3,587.00
  assertion result.net_tax = $6,413.00
  assertion result.tax_payable = $6,413.00

#[test]
declaration scope Ct20GroupII2000000At:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupII2000000At:
  definition result.taxable_base equals $2,000,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupII
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.3587
  assertion result.regional_bonus_amount = $3,587.00
  assertion result.net_tax = $6,413.00
  assertion result.tax_payable = $6,413.00

#[test]
declaration scope Ct20GroupII2000000Above:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupII2000000Above:
  definition result.taxable_base equals $2,000,000.01
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupII
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.3587
  assertion result.regional_bonus_amount = $3,587.00
  assertion result.net_tax = $6,413.00
  assertion result.tax_payable = $6,413.00

#[test]
declaration scope Ct20GroupII2500000Below:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupII2500000Below:
  definition result.taxable_base equals $2,499,999.99
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupII
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.327
  assertion result.regional_bonus_amount = $3,270.00
  assertion result.net_tax = $6,730.00
  assertion result.tax_payable = $6,730.00

#[test]
declaration scope Ct20GroupII2500000At:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupII2500000At:
  definition result.taxable_base equals $2,500,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupII
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.327
  assertion result.regional_bonus_amount = $3,270.00
  assertion result.net_tax = $6,730.00
  assertion result.tax_payable = $6,730.00

#[test]
declaration scope Ct20GroupII2500000Above:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupII2500000Above:
  definition result.taxable_base equals $2,500,000.01
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupII
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.327
  assertion result.regional_bonus_amount = $3,270.00
  assertion result.net_tax = $6,730.00
  assertion result.tax_payable = $6,730.00

#[test]
declaration scope Ct20GroupII3000000Below:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupII3000000Below:
  definition result.taxable_base equals $2,999,999.99
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupII
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.2892
  assertion result.regional_bonus_amount = $2,892.00
  assertion result.net_tax = $7,108.00
  assertion result.tax_payable = $7,108.00

#[test]
declaration scope Ct20GroupII3000000At:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupII3000000At:
  definition result.taxable_base equals $3,000,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupII
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.2892
  assertion result.regional_bonus_amount = $2,892.00
  assertion result.net_tax = $7,108.00
  assertion result.tax_payable = $7,108.00

#[test]
declaration scope Ct20GroupII3000000Above:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupII3000000Above:
  definition result.taxable_base equals $3,000,000.01
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupII
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.2892
  assertion result.regional_bonus_amount = $2,892.00
  assertion result.net_tax = $7,108.00
  assertion result.tax_payable = $7,108.00

#[test]
declaration scope Ct20ThirdDigitFive:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20ThirdDigitFive:
  definition result.taxable_base equals $2,000,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupII
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.3587
  assertion result.regional_bonus_amount = $3,587.00
  assertion result.net_tax = $6,413.00
  assertion result.tax_payable = $6,413.00

#[test]
declaration scope Ct20ThirdDigitSix:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20ThirdDigitSix:
  definition result.taxable_base equals $1,999,800.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupII
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.3588
  assertion result.regional_bonus_amount = $3,588.00
  assertion result.net_tax = $6,412.00
  assertion result.tax_payable = $6,412.00

#[test]
declaration scope Ct20Split:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20Split:
  definition result.taxable_base equals $100,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupII
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals true
  definition result.theoretical_gross_base equals $200,000.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.575
  assertion result.regional_bonus_amount = $5,750.00
  assertion result.net_tax = $4,250.00
  assertion result.tax_payable = $4,250.00

#[test]
declaration scope Ct20SplitZero:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20SplitZero:
  definition result.taxable_base equals $100,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupII
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals true
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.0
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $10,000.00
  assertion result.tax_payable = $10,000.00

#[test]
declaration scope Ct20Election:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20Election:
  definition result.taxable_base equals $100,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupII
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals true
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.0
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $10,000.00
  assertion result.tax_payable = $10,000.00

#[test]
declaration scope Ct20Spouse:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20Spouse:
  definition result.taxable_base equals $100,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupII
  definition result.spouse equals true
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals true
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.99
  assertion result.regional_bonus_amount = $9,900.00
  assertion result.net_tax = $100.00
  assertion result.tax_payable = $100.00

#[test]
declaration scope Ct20Partner:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20Partner:
  definition result.taxable_base equals $100,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupII
  definition result.spouse equals false
  definition result.equivalent_spouse equals true
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.99
  assertion result.regional_bonus_amount = $9,900.00
  assertion result.net_tax = $100.00
  assertion result.tax_payable = $100.00

#[test]
declaration scope Ct20Direct:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20Direct:
  definition result.taxable_base equals $100,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupII
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals true
  definition result.fatal_gender_violence_proven equals true
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals true
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.99
  assertion result.regional_bonus_amount = $9,900.00
  assertion result.net_tax = $100.00
  assertion result.tax_payable = $100.00

#[test]
declaration scope Ct20NoProof:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20NoProof:
  definition result.taxable_base equals $100,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupII
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals true
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.6
  assertion result.regional_bonus_amount = $6,000.00
  assertion result.net_tax = $4,000.00
  assertion result.tax_payable = $4,000.00

#[test]
declaration scope Ct20ThirdGroup:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20ThirdGroup:
  definition result.taxable_base equals $100,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupIII
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.0
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $10,000.00
  assertion result.tax_payable = $10,000.00

#[test]
declaration scope Ct20Waived:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20Waived:
  definition result.taxable_base equals $100,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupII
  definition result.spouse equals true
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals false
  assertion result.bonus_rate = 0.0
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $10,000.00
  assertion result.tax_payable = $10,000.00

#[test]
declaration scope Ct20Balance:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20Balance:
  definition result.taxable_base equals $100,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupII
  definition result.spouse equals true
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $9,950.00
  definition result.state_deductions equals $100.00
  definition result.payments_on_account equals $20.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.99
  assertion result.regional_bonus_amount = $50.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = -$20.00

#[test]
declaration scope Ct20Deduction:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20Deduction:
  definition result.taxable_base equals $100,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupII
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $1,000.00
  definition result.state_deductions equals $500.00
  definition result.payments_on_account equals $500.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.6
  assertion result.regional_bonus_amount = $6,000.00
  assertion result.net_tax = $2,500.00
  assertion result.tax_payable = $2,000.00
```

```catala
#[test]
declaration scope Ct20GroupIOpenBracket:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupIOpenBracket:
  definition result.taxable_base equals $4,000,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupI
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  # Art. 633-4.2.a y 5. Miles de euros ponderados hasta cuatro millones.
  assertion 99 + 97 + 95 + 180 + 200 + 175 + 300 + 250 + 200 + 125 + 200 = 1921
  assertion 1921.0 / 4000.0 = 48.025%
  assertion result.bonus_rate = 48.02%
  assertion result.regional_bonus_amount = $4,802.00
  assertion result.net_tax = $5,198.00
  assertion result.tax_payable = $5,198.00
```

```catala
#[test]
declaration scope Ct20GroupIIOpenBracket:
  output result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Ct20GroupIIOpenBracket:
  definition result.taxable_base equals $4,000,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals GroupII
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion result.bonus_rate = 0.2169
  assertion result.regional_bonus_amount = $2,169.00
  assertion result.net_tax = $7,831.00
  assertion result.tax_payable = $7,831.00
```
