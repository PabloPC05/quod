> Using Isd_cataluna_inheritance_tax
> Using Isd_state_tariff_and_tax

# W8-CT-20 · ISD 2026 · Cataluña · Sucesiones · bonificación · Oracle

Se suman marginales, sin reutilizar las medias de la tabla. En el grupo II, 717.500 / 2.000.000 da el 35,875 % y se conserva el 35,87 % (art. 633-4.5). Entre 100.000 y 200.000 la media en puntos es 55 + 500.000 / base. Con cuota de 10.000 cada centésima de punto representa un euro.

```catala

#[test]
declaration scope Test_W8CT20_GroupI_100000_below_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupI_100000_below_Oracle:
  definition result.taxable_base equals $99,999.99
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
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
  assertion (result.bonus_rate = 0.99)
  assertion (result.regional_bonus_amount = $9,900.00)
  assertion (result.net_tax = $100.00)
  assertion (result.tax_payable = $100.00)

#[test]
declaration scope Test_W8CT20_GroupI_100000_at_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupI_100000_at_Oracle:
  definition result.taxable_base equals $100,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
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
  assertion (result.bonus_rate = 0.99)
  assertion (result.regional_bonus_amount = $9,900.00)
  assertion (result.net_tax = $100.00)
  assertion (result.tax_payable = $100.00)

#[test]
declaration scope Test_W8CT20_GroupI_100000_above_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupI_100000_above_Oracle:
  definition result.taxable_base equals $100,000.01
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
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
  assertion (result.bonus_rate = 0.99)
  assertion (result.regional_bonus_amount = $9,900.00)
  assertion (result.net_tax = $100.00)
  assertion (result.tax_payable = $100.00)

#[test]
declaration scope Test_W8CT20_GroupI_200000_below_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupI_200000_below_Oracle:
  definition result.taxable_base equals $199,999.99
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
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
  assertion (result.bonus_rate = 0.98)
  assertion (result.regional_bonus_amount = $9,800.00)
  assertion (result.net_tax = $200.00)
  assertion (result.tax_payable = $200.00)

#[test]
declaration scope Test_W8CT20_GroupI_200000_at_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupI_200000_at_Oracle:
  definition result.taxable_base equals $200,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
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
  assertion (result.bonus_rate = 0.98)
  assertion (result.regional_bonus_amount = $9,800.00)
  assertion (result.net_tax = $200.00)
  assertion (result.tax_payable = $200.00)

#[test]
declaration scope Test_W8CT20_GroupI_200000_above_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupI_200000_above_Oracle:
  definition result.taxable_base equals $200,000.01
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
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
  assertion (result.bonus_rate = 0.98)
  assertion (result.regional_bonus_amount = $9,800.00)
  assertion (result.net_tax = $200.00)
  assertion (result.tax_payable = $200.00)

#[test]
declaration scope Test_W8CT20_GroupI_300000_below_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupI_300000_below_Oracle:
  definition result.taxable_base equals $299,999.99
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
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
  assertion (result.bonus_rate = 0.97)
  assertion (result.regional_bonus_amount = $9,700.00)
  assertion (result.net_tax = $300.00)
  assertion (result.tax_payable = $300.00)

#[test]
declaration scope Test_W8CT20_GroupI_300000_at_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupI_300000_at_Oracle:
  definition result.taxable_base equals $300,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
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
  assertion (result.bonus_rate = 0.97)
  assertion (result.regional_bonus_amount = $9,700.00)
  assertion (result.net_tax = $300.00)
  assertion (result.tax_payable = $300.00)

#[test]
declaration scope Test_W8CT20_GroupI_300000_above_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupI_300000_above_Oracle:
  definition result.taxable_base equals $300,000.01
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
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
  assertion (result.bonus_rate = 0.97)
  assertion (result.regional_bonus_amount = $9,700.00)
  assertion (result.net_tax = $300.00)
  assertion (result.tax_payable = $300.00)

#[test]
declaration scope Test_W8CT20_GroupI_500000_below_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupI_500000_below_Oracle:
  definition result.taxable_base equals $499,999.99
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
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
  assertion (result.bonus_rate = 0.942)
  assertion (result.regional_bonus_amount = $9,420.00)
  assertion (result.net_tax = $580.00)
  assertion (result.tax_payable = $580.00)

#[test]
declaration scope Test_W8CT20_GroupI_500000_at_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupI_500000_at_Oracle:
  definition result.taxable_base equals $500,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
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
  assertion (result.bonus_rate = 0.942)
  assertion (result.regional_bonus_amount = $9,420.00)
  assertion (result.net_tax = $580.00)
  assertion (result.tax_payable = $580.00)

#[test]
declaration scope Test_W8CT20_GroupI_500000_above_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupI_500000_above_Oracle:
  definition result.taxable_base equals $500,000.01
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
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
  assertion (result.bonus_rate = 0.942)
  assertion (result.regional_bonus_amount = $9,420.00)
  assertion (result.net_tax = $580.00)
  assertion (result.tax_payable = $580.00)

#[test]
declaration scope Test_W8CT20_GroupI_750000_below_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupI_750000_below_Oracle:
  definition result.taxable_base equals $749,999.99
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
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
  assertion (result.bonus_rate = 0.8947)
  assertion (result.regional_bonus_amount = $8,947.00)
  assertion (result.net_tax = $1,053.00)
  assertion (result.tax_payable = $1,053.00)

#[test]
declaration scope Test_W8CT20_GroupI_750000_at_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupI_750000_at_Oracle:
  definition result.taxable_base equals $750,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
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
  assertion (result.bonus_rate = 0.8947)
  assertion (result.regional_bonus_amount = $8,947.00)
  assertion (result.net_tax = $1,053.00)
  assertion (result.tax_payable = $1,053.00)

#[test]
declaration scope Test_W8CT20_GroupI_750000_above_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupI_750000_above_Oracle:
  definition result.taxable_base equals $750,000.01
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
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
  assertion (result.bonus_rate = 0.8947)
  assertion (result.regional_bonus_amount = $8,947.00)
  assertion (result.net_tax = $1,053.00)
  assertion (result.tax_payable = $1,053.00)

#[test]
declaration scope Test_W8CT20_GroupI_1000000_below_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupI_1000000_below_Oracle:
  definition result.taxable_base equals $999,999.99
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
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
  assertion (result.bonus_rate = 0.846)
  assertion (result.regional_bonus_amount = $8,460.00)
  assertion (result.net_tax = $1,540.00)
  assertion (result.tax_payable = $1,540.00)

#[test]
declaration scope Test_W8CT20_GroupI_1000000_at_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupI_1000000_at_Oracle:
  definition result.taxable_base equals $1,000,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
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
  assertion (result.bonus_rate = 0.846)
  assertion (result.regional_bonus_amount = $8,460.00)
  assertion (result.net_tax = $1,540.00)
  assertion (result.tax_payable = $1,540.00)

#[test]
declaration scope Test_W8CT20_GroupI_1000000_above_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupI_1000000_above_Oracle:
  definition result.taxable_base equals $1,000,000.01
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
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
  assertion (result.bonus_rate = 0.846)
  assertion (result.regional_bonus_amount = $8,460.00)
  assertion (result.net_tax = $1,540.00)
  assertion (result.tax_payable = $1,540.00)

#[test]
declaration scope Test_W8CT20_GroupI_1500000_below_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupI_1500000_below_Oracle:
  definition result.taxable_base equals $1,499,999.99
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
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
  assertion (result.bonus_rate = 0.764)
  assertion (result.regional_bonus_amount = $7,640.00)
  assertion (result.net_tax = $2,360.00)
  assertion (result.tax_payable = $2,360.00)

#[test]
declaration scope Test_W8CT20_GroupI_1500000_at_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupI_1500000_at_Oracle:
  definition result.taxable_base equals $1,500,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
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
  assertion (result.bonus_rate = 0.764)
  assertion (result.regional_bonus_amount = $7,640.00)
  assertion (result.net_tax = $2,360.00)
  assertion (result.tax_payable = $2,360.00)

#[test]
declaration scope Test_W8CT20_GroupI_1500000_above_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupI_1500000_above_Oracle:
  definition result.taxable_base equals $1,500,000.01
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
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
  assertion (result.bonus_rate = 0.764)
  assertion (result.regional_bonus_amount = $7,640.00)
  assertion (result.net_tax = $2,360.00)
  assertion (result.tax_payable = $2,360.00)

#[test]
declaration scope Test_W8CT20_GroupI_2000000_below_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupI_2000000_below_Oracle:
  definition result.taxable_base equals $1,999,999.99
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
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
  assertion (result.bonus_rate = 0.698)
  assertion (result.regional_bonus_amount = $6,980.00)
  assertion (result.net_tax = $3,020.00)
  assertion (result.tax_payable = $3,020.00)

#[test]
declaration scope Test_W8CT20_GroupI_2000000_at_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupI_2000000_at_Oracle:
  definition result.taxable_base equals $2,000,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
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
  assertion (result.bonus_rate = 0.698)
  assertion (result.regional_bonus_amount = $6,980.00)
  assertion (result.net_tax = $3,020.00)
  assertion (result.tax_payable = $3,020.00)

#[test]
declaration scope Test_W8CT20_GroupI_2000000_above_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupI_2000000_above_Oracle:
  definition result.taxable_base equals $2,000,000.01
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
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
  assertion (result.bonus_rate = 0.698)
  assertion (result.regional_bonus_amount = $6,980.00)
  assertion (result.net_tax = $3,020.00)
  assertion (result.tax_payable = $3,020.00)

#[test]
declaration scope Test_W8CT20_GroupI_2500000_below_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupI_2500000_below_Oracle:
  definition result.taxable_base equals $2,499,999.99
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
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
  assertion (result.bonus_rate = 0.6384)
  assertion (result.regional_bonus_amount = $6,384.00)
  assertion (result.net_tax = $3,616.00)
  assertion (result.tax_payable = $3,616.00)

#[test]
declaration scope Test_W8CT20_GroupI_2500000_at_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupI_2500000_at_Oracle:
  definition result.taxable_base equals $2,500,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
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
  assertion (result.bonus_rate = 0.6384)
  assertion (result.regional_bonus_amount = $6,384.00)
  assertion (result.net_tax = $3,616.00)
  assertion (result.tax_payable = $3,616.00)

#[test]
declaration scope Test_W8CT20_GroupI_2500000_above_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupI_2500000_above_Oracle:
  definition result.taxable_base equals $2,500,000.01
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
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
  assertion (result.bonus_rate = 0.6384)
  assertion (result.regional_bonus_amount = $6,384.00)
  assertion (result.net_tax = $3,616.00)
  assertion (result.tax_payable = $3,616.00)

#[test]
declaration scope Test_W8CT20_GroupI_3000000_below_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupI_3000000_below_Oracle:
  definition result.taxable_base equals $2,999,999.99
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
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
  assertion (result.bonus_rate = 0.5737)
  assertion (result.regional_bonus_amount = $5,737.00)
  assertion (result.net_tax = $4,263.00)
  assertion (result.tax_payable = $4,263.00)

#[test]
declaration scope Test_W8CT20_GroupI_3000000_at_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupI_3000000_at_Oracle:
  definition result.taxable_base equals $3,000,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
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
  assertion (result.bonus_rate = 0.5737)
  assertion (result.regional_bonus_amount = $5,737.00)
  assertion (result.net_tax = $4,263.00)
  assertion (result.tax_payable = $4,263.00)

#[test]
declaration scope Test_W8CT20_GroupI_3000000_above_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupI_3000000_above_Oracle:
  definition result.taxable_base equals $3,000,000.01
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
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
  assertion (result.bonus_rate = 0.5737)
  assertion (result.regional_bonus_amount = $5,737.00)
  assertion (result.net_tax = $4,263.00)
  assertion (result.tax_payable = $4,263.00)

#[test]
declaration scope Test_W8CT20_GroupII_100000_below_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupII_100000_below_Oracle:
  definition result.taxable_base equals $99,999.99
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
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
  assertion (result.bonus_rate = 0.6)
  assertion (result.regional_bonus_amount = $6,000.00)
  assertion (result.net_tax = $4,000.00)
  assertion (result.tax_payable = $4,000.00)

#[test]
declaration scope Test_W8CT20_GroupII_100000_at_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupII_100000_at_Oracle:
  definition result.taxable_base equals $100,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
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
  assertion (result.bonus_rate = 0.6)
  assertion (result.regional_bonus_amount = $6,000.00)
  assertion (result.net_tax = $4,000.00)
  assertion (result.tax_payable = $4,000.00)

#[test]
declaration scope Test_W8CT20_GroupII_100000_above_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupII_100000_above_Oracle:
  definition result.taxable_base equals $100,000.01
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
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
  assertion (result.bonus_rate = 0.6)
  assertion (result.regional_bonus_amount = $6,000.00)
  assertion (result.net_tax = $4,000.00)
  assertion (result.tax_payable = $4,000.00)

#[test]
declaration scope Test_W8CT20_GroupII_200000_below_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupII_200000_below_Oracle:
  definition result.taxable_base equals $199,999.99
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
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
  assertion (result.bonus_rate = 0.575)
  assertion (result.regional_bonus_amount = $5,750.00)
  assertion (result.net_tax = $4,250.00)
  assertion (result.tax_payable = $4,250.00)

#[test]
declaration scope Test_W8CT20_GroupII_200000_at_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupII_200000_at_Oracle:
  definition result.taxable_base equals $200,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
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
  assertion (result.bonus_rate = 0.575)
  assertion (result.regional_bonus_amount = $5,750.00)
  assertion (result.net_tax = $4,250.00)
  assertion (result.tax_payable = $4,250.00)

#[test]
declaration scope Test_W8CT20_GroupII_200000_above_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupII_200000_above_Oracle:
  definition result.taxable_base equals $200,000.01
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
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
  assertion (result.bonus_rate = 0.575)
  assertion (result.regional_bonus_amount = $5,750.00)
  assertion (result.net_tax = $4,250.00)
  assertion (result.tax_payable = $4,250.00)

#[test]
declaration scope Test_W8CT20_GroupII_300000_below_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupII_300000_below_Oracle:
  definition result.taxable_base equals $299,999.99
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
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
  assertion (result.bonus_rate = 0.55)
  assertion (result.regional_bonus_amount = $5,500.00)
  assertion (result.net_tax = $4,500.00)
  assertion (result.tax_payable = $4,500.00)

#[test]
declaration scope Test_W8CT20_GroupII_300000_at_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupII_300000_at_Oracle:
  definition result.taxable_base equals $300,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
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
  assertion (result.bonus_rate = 0.55)
  assertion (result.regional_bonus_amount = $5,500.00)
  assertion (result.net_tax = $4,500.00)
  assertion (result.tax_payable = $4,500.00)

#[test]
declaration scope Test_W8CT20_GroupII_300000_above_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupII_300000_above_Oracle:
  definition result.taxable_base equals $300,000.01
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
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
  assertion (result.bonus_rate = 0.55)
  assertion (result.regional_bonus_amount = $5,500.00)
  assertion (result.net_tax = $4,500.00)
  assertion (result.tax_payable = $4,500.00)

#[test]
declaration scope Test_W8CT20_GroupII_500000_below_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupII_500000_below_Oracle:
  definition result.taxable_base equals $499,999.99
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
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
  assertion (result.bonus_rate = 0.51)
  assertion (result.regional_bonus_amount = $5,100.00)
  assertion (result.net_tax = $4,900.00)
  assertion (result.tax_payable = $4,900.00)

#[test]
declaration scope Test_W8CT20_GroupII_500000_at_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupII_500000_at_Oracle:
  definition result.taxable_base equals $500,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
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
  assertion (result.bonus_rate = 0.51)
  assertion (result.regional_bonus_amount = $5,100.00)
  assertion (result.net_tax = $4,900.00)
  assertion (result.tax_payable = $4,900.00)

#[test]
declaration scope Test_W8CT20_GroupII_500000_above_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupII_500000_above_Oracle:
  definition result.taxable_base equals $500,000.01
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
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
  assertion (result.bonus_rate = 0.51)
  assertion (result.regional_bonus_amount = $5,100.00)
  assertion (result.net_tax = $4,900.00)
  assertion (result.tax_payable = $4,900.00)

#[test]
declaration scope Test_W8CT20_GroupII_750000_below_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupII_750000_below_Oracle:
  definition result.taxable_base equals $749,999.99
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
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
  assertion (result.bonus_rate = 0.4733)
  assertion (result.regional_bonus_amount = $4,733.00)
  assertion (result.net_tax = $5,267.00)
  assertion (result.tax_payable = $5,267.00)

#[test]
declaration scope Test_W8CT20_GroupII_750000_at_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupII_750000_at_Oracle:
  definition result.taxable_base equals $750,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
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
  assertion (result.bonus_rate = 0.4733)
  assertion (result.regional_bonus_amount = $4,733.00)
  assertion (result.net_tax = $5,267.00)
  assertion (result.tax_payable = $5,267.00)

#[test]
declaration scope Test_W8CT20_GroupII_750000_above_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupII_750000_above_Oracle:
  definition result.taxable_base equals $750,000.01
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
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
  assertion (result.bonus_rate = 0.4733)
  assertion (result.regional_bonus_amount = $4,733.00)
  assertion (result.net_tax = $5,267.00)
  assertion (result.tax_payable = $5,267.00)

#[test]
declaration scope Test_W8CT20_GroupII_1000000_below_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupII_1000000_below_Oracle:
  definition result.taxable_base equals $999,999.99
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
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
  assertion (result.bonus_rate = 0.4425)
  assertion (result.regional_bonus_amount = $4,425.00)
  assertion (result.net_tax = $5,575.00)
  assertion (result.tax_payable = $5,575.00)

#[test]
declaration scope Test_W8CT20_GroupII_1000000_at_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupII_1000000_at_Oracle:
  definition result.taxable_base equals $1,000,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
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
  assertion (result.bonus_rate = 0.4425)
  assertion (result.regional_bonus_amount = $4,425.00)
  assertion (result.net_tax = $5,575.00)
  assertion (result.tax_payable = $5,575.00)

#[test]
declaration scope Test_W8CT20_GroupII_1000000_above_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupII_1000000_above_Oracle:
  definition result.taxable_base equals $1,000,000.01
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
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
  assertion (result.bonus_rate = 0.4425)
  assertion (result.regional_bonus_amount = $4,425.00)
  assertion (result.net_tax = $5,575.00)
  assertion (result.tax_payable = $5,575.00)

#[test]
declaration scope Test_W8CT20_GroupII_1500000_below_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupII_1500000_below_Oracle:
  definition result.taxable_base equals $1,499,999.99
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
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
  assertion (result.bonus_rate = 0.395)
  assertion (result.regional_bonus_amount = $3,950.00)
  assertion (result.net_tax = $6,050.00)
  assertion (result.tax_payable = $6,050.00)

#[test]
declaration scope Test_W8CT20_GroupII_1500000_at_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupII_1500000_at_Oracle:
  definition result.taxable_base equals $1,500,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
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
  assertion (result.bonus_rate = 0.395)
  assertion (result.regional_bonus_amount = $3,950.00)
  assertion (result.net_tax = $6,050.00)
  assertion (result.tax_payable = $6,050.00)

#[test]
declaration scope Test_W8CT20_GroupII_1500000_above_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupII_1500000_above_Oracle:
  definition result.taxable_base equals $1,500,000.01
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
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
  assertion (result.bonus_rate = 0.395)
  assertion (result.regional_bonus_amount = $3,950.00)
  assertion (result.net_tax = $6,050.00)
  assertion (result.tax_payable = $6,050.00)

#[test]
declaration scope Test_W8CT20_GroupII_2000000_below_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupII_2000000_below_Oracle:
  definition result.taxable_base equals $1,999,999.99
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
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
  assertion (result.bonus_rate = 0.3587)
  assertion (result.regional_bonus_amount = $3,587.00)
  assertion (result.net_tax = $6,413.00)
  assertion (result.tax_payable = $6,413.00)

#[test]
declaration scope Test_W8CT20_GroupII_2000000_at_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupII_2000000_at_Oracle:
  definition result.taxable_base equals $2,000,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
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
  assertion (result.bonus_rate = 0.3587)
  assertion (result.regional_bonus_amount = $3,587.00)
  assertion (result.net_tax = $6,413.00)
  assertion (result.tax_payable = $6,413.00)

#[test]
declaration scope Test_W8CT20_GroupII_2000000_above_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupII_2000000_above_Oracle:
  definition result.taxable_base equals $2,000,000.01
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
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
  assertion (result.bonus_rate = 0.3587)
  assertion (result.regional_bonus_amount = $3,587.00)
  assertion (result.net_tax = $6,413.00)
  assertion (result.tax_payable = $6,413.00)

#[test]
declaration scope Test_W8CT20_GroupII_2500000_below_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupII_2500000_below_Oracle:
  definition result.taxable_base equals $2,499,999.99
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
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
  assertion (result.bonus_rate = 0.327)
  assertion (result.regional_bonus_amount = $3,270.00)
  assertion (result.net_tax = $6,730.00)
  assertion (result.tax_payable = $6,730.00)

#[test]
declaration scope Test_W8CT20_GroupII_2500000_at_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupII_2500000_at_Oracle:
  definition result.taxable_base equals $2,500,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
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
  assertion (result.bonus_rate = 0.327)
  assertion (result.regional_bonus_amount = $3,270.00)
  assertion (result.net_tax = $6,730.00)
  assertion (result.tax_payable = $6,730.00)

#[test]
declaration scope Test_W8CT20_GroupII_2500000_above_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupII_2500000_above_Oracle:
  definition result.taxable_base equals $2,500,000.01
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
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
  assertion (result.bonus_rate = 0.327)
  assertion (result.regional_bonus_amount = $3,270.00)
  assertion (result.net_tax = $6,730.00)
  assertion (result.tax_payable = $6,730.00)

#[test]
declaration scope Test_W8CT20_GroupII_3000000_below_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupII_3000000_below_Oracle:
  definition result.taxable_base equals $2,999,999.99
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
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
  assertion (result.bonus_rate = 0.2892)
  assertion (result.regional_bonus_amount = $2,892.00)
  assertion (result.net_tax = $7,108.00)
  assertion (result.tax_payable = $7,108.00)

#[test]
declaration scope Test_W8CT20_GroupII_3000000_at_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupII_3000000_at_Oracle:
  definition result.taxable_base equals $3,000,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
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
  assertion (result.bonus_rate = 0.2892)
  assertion (result.regional_bonus_amount = $2,892.00)
  assertion (result.net_tax = $7,108.00)
  assertion (result.tax_payable = $7,108.00)

#[test]
declaration scope Test_W8CT20_GroupII_3000000_above_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_GroupII_3000000_above_Oracle:
  definition result.taxable_base equals $3,000,000.01
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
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
  assertion (result.bonus_rate = 0.2892)
  assertion (result.regional_bonus_amount = $2,892.00)
  assertion (result.net_tax = $7,108.00)
  assertion (result.tax_payable = $7,108.00)

#[test]
declaration scope Test_W8CT20_group_one_zero_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_group_one_zero_Oracle:
  definition result.taxable_base equals $0.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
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
  assertion (result.bonus_rate = 0.0)
  assertion (result.regional_bonus_amount = $0.00)
  assertion (result.net_tax = $10,000.00)
  assertion (result.tax_payable = $10,000.00)

#[test]
declaration scope Test_W8CT20_negative_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_negative_Oracle:
  definition result.taxable_base equals -$0.01
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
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
  assertion (result.bonus_rate = 0.0)
  assertion (result.regional_bonus_amount = $0.00)
  assertion (result.net_tax = $10,000.00)
  assertion (result.tax_payable = $10,000.00)

#[test]
declaration scope Test_W8CT20_zero_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_zero_Oracle:
  definition result.taxable_base equals $0.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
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
  assertion (result.bonus_rate = 0.0)
  assertion (result.regional_bonus_amount = $0.00)
  assertion (result.net_tax = $10,000.00)
  assertion (result.tax_payable = $10,000.00)

#[test]
declaration scope Test_W8CT20_cent_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_cent_Oracle:
  definition result.taxable_base equals $0.01
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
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
  assertion (result.bonus_rate = 0.6)
  assertion (result.regional_bonus_amount = $6,000.00)
  assertion (result.net_tax = $4,000.00)
  assertion (result.tax_payable = $4,000.00)

#[test]
declaration scope Test_W8CT20_split_zero_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_split_zero_Oracle:
  definition result.taxable_base equals $100,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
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
  assertion (result.bonus_rate = 0.0)
  assertion (result.regional_bonus_amount = $0.00)
  assertion (result.net_tax = $10,000.00)
  assertion (result.tax_payable = $10,000.00)

#[test]
declaration scope Test_W8CT20_split_theoretical_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_split_theoretical_Oracle:
  definition result.taxable_base equals $100,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals true
  definition result.theoretical_gross_base equals $1,000,000.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion (result.bonus_rate = 0.4425)
  assertion (result.regional_bonus_amount = $4,425.00)
  assertion (result.net_tax = $5,575.00)
  assertion (result.tax_payable = $5,575.00)

#[test]
declaration scope Test_W8CT20_tail_group_one_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_tail_group_one_Oracle:
  definition result.taxable_base equals $4,000,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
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
  assertion (result.bonus_rate = 0.4802)
  assertion (result.regional_bonus_amount = $4,802.00)
  assertion (result.net_tax = $5,198.00)
  assertion (result.tax_payable = $5,198.00)

#[test]
declaration scope Test_W8CT20_tail_group_two_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_tail_group_two_Oracle:
  definition result.taxable_base equals $4,000,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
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
  assertion (result.bonus_rate = 0.2169)
  assertion (result.regional_bonus_amount = $2,169.00)
  assertion (result.net_tax = $7,831.00)
  assertion (result.tax_payable = $7,831.00)

#[test]
declaration scope Test_W8CT20_thousandths_0_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_thousandths_0_Oracle:
  definition result.taxable_base equals $125,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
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
  assertion (result.bonus_rate = 0.59)
  assertion (result.regional_bonus_amount = $5,900.00)
  assertion (result.net_tax = $4,100.00)
  assertion (result.tax_payable = $4,100.00)

#[test]
declaration scope Test_W8CT20_thousandths_4_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_thousandths_4_Oracle:
  definition result.taxable_base equals $160,050.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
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
  assertion (result.bonus_rate = 0.5812)
  assertion (result.regional_bonus_amount = $5,812.00)
  assertion (result.net_tax = $4,188.00)
  assertion (result.tax_payable = $4,188.00)

#[test]
declaration scope Test_W8CT20_thousandths_5_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_thousandths_5_Oracle:
  definition result.taxable_base equals $160,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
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
  assertion (result.bonus_rate = 0.5812)
  assertion (result.regional_bonus_amount = $5,812.00)
  assertion (result.net_tax = $4,188.00)
  assertion (result.tax_payable = $4,188.00)

#[test]
declaration scope Test_W8CT20_thousandths_6_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_thousandths_6_Oracle:
  definition result.taxable_base equals $159,940.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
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
  assertion (result.bonus_rate = 0.5813)
  assertion (result.regional_bonus_amount = $5,813.00)
  assertion (result.net_tax = $4,187.00)
  assertion (result.tax_payable = $4,187.00)

#[test]
declaration scope Test_W8CT20_thousandths_7_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_thousandths_7_Oracle:
  definition result.taxable_base equals $159,860.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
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
  assertion (result.bonus_rate = 0.5813)
  assertion (result.regional_bonus_amount = $5,813.00)
  assertion (result.net_tax = $4,187.00)
  assertion (result.tax_payable = $4,187.00)

#[test]
declaration scope Test_W8CT20_just_under_six_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_just_under_six_Oracle:
  definition result.taxable_base equals $159,950.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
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
  assertion (result.bonus_rate = 0.5812)
  assertion (result.regional_bonus_amount = $5,812.00)
  assertion (result.net_tax = $4,188.00)
  assertion (result.tax_payable = $4,188.00)

#[test]
declaration scope Test_W8CT20_fixed_spouse_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_fixed_spouse_Oracle:
  definition result.taxable_base equals $100,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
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
  assertion (result.bonus_rate = 0.99)
  assertion (result.regional_bonus_amount = $9,900.00)
  assertion (result.net_tax = $100.00)
  assertion (result.tax_payable = $100.00)

#[test]
declaration scope Test_W8CT20_equivalent_spouse_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_equivalent_spouse_Oracle:
  definition result.taxable_base equals $100,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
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
  assertion (result.bonus_rate = 0.99)
  assertion (result.regional_bonus_amount = $9,900.00)
  assertion (result.net_tax = $100.00)
  assertion (result.tax_payable = $100.00)

#[test]
declaration scope Test_W8CT20_proven_death_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_proven_death_Oracle:
  definition result.taxable_base equals $100,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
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
  assertion (result.bonus_rate = 0.99)
  assertion (result.regional_bonus_amount = $9,900.00)
  assertion (result.net_tax = $100.00)
  assertion (result.tax_payable = $100.00)

#[test]
declaration scope Test_W8CT20_no_proof_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_no_proof_Oracle:
  definition result.taxable_base equals $100,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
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
  assertion (result.bonus_rate = 0.6)
  assertion (result.regional_bonus_amount = $6,000.00)
  assertion (result.net_tax = $4,000.00)
  assertion (result.tax_payable = $4,000.00)

#[test]
declaration scope Test_W8CT20_no_blood_tie_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_no_blood_tie_Oracle:
  definition result.taxable_base equals $100,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals true
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.bonus_claimed equals true
  assertion (result.bonus_rate = 0.6)
  assertion (result.regional_bonus_amount = $6,000.00)
  assertion (result.net_tax = $4,000.00)
  assertion (result.tax_payable = $4,000.00)

#[test]
declaration scope Test_W8CT20_last_election_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_last_election_Oracle:
  definition result.taxable_base equals $100,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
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
  assertion (result.bonus_rate = 0.0)
  assertion (result.regional_bonus_amount = $0.00)
  assertion (result.net_tax = $10,000.00)
  assertion (result.tax_payable = $10,000.00)

#[test]
declaration scope Test_W8CT20_not_claimed_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_not_claimed_Oracle:
  definition result.taxable_base equals $100,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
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
  definition result.bonus_claimed equals false
  assertion (result.bonus_rate = 0.0)
  assertion (result.regional_bonus_amount = $0.00)
  assertion (result.net_tax = $10,000.00)
  assertion (result.tax_payable = $10,000.00)

#[test]
declaration scope Test_W8CT20_outside_groups_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_outside_groups_Oracle:
  definition result.taxable_base equals $100,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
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
  assertion (result.bonus_rate = 0.0)
  assertion (result.regional_bonus_amount = $0.00)
  assertion (result.net_tax = $10,000.00)
  assertion (result.tax_payable = $10,000.00)

#[test]
declaration scope Test_W8CT20_state_and_advance_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_state_and_advance_Oracle:
  definition result.taxable_base equals $100,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $1,000.00
  definition result.state_deductions equals $500.00
  definition result.payments_on_account equals $3,000.00
  definition result.bonus_claimed equals true
  assertion (result.bonus_rate = 0.6)
  assertion (result.regional_bonus_amount = $6,000.00)
  assertion (result.net_tax = $2,500.00)
  assertion (result.tax_payable = -$500.00)

#[test]
declaration scope Test_W8CT20_limited_to_balance_Oracle:
  result scope Isd_cataluna_inheritance_tax.CataloniaIsdInheritanceTax

scope Test_W8CT20_limited_to_balance_Oracle:
  definition result.taxable_base equals $100,000.00
  definition result.tax_liability equals $10,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.spouse equals true
  definition result.equivalent_spouse equals false
  definition result.blood_direct_relative equals false
  definition result.fatal_gender_violence_proven equals false
  definition result.split_ownership equals false
  definition result.theoretical_gross_base equals $0.00
  definition result.incompatible_last_election equals false
  definition result.state_bonuses equals $1,000.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $10.00
  definition result.bonus_claimed equals true
  assertion (result.bonus_rate = 0.99)
  assertion (result.regional_bonus_amount = $9,000.00)
  assertion (result.net_tax = $0.00)
  assertion (result.tax_payable = -$10.00)
```
