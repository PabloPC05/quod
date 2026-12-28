> Using Isd_inheritance_taxable_base

# W7-SUC-01 · Coder · ADR 079

```catala
#[test]
declaration scope Test_SUC1_Empty:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_SUC1_Empty:
  definition result.gross_estate equals $0
  definition result.household_effects_basis equals $0
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0
  definition result.deductible_charges equals $0
  definition result.deductible_debts equals $0
  definition result.deductible_expenses equals $0
  definition result.inheritance_share equals 1.0
  definition result.individual_additions equals $0
  definition result.accumulated_life_insurance equals $0
  assertion result.household_effects = $0.00
  assertion result.net_estate = $0.00
  assertion result.taxable_base = $0.00

#[test]
declaration scope Test_SUC1_DebtExceedsEstate:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_SUC1_DebtExceedsEstate:
  definition result.gross_estate equals $0
  definition result.household_effects_basis equals $0
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0
  definition result.deductible_charges equals $0
  definition result.deductible_debts equals $0.01
  definition result.deductible_expenses equals $0
  definition result.inheritance_share equals 1.0
  definition result.individual_additions equals $0
  definition result.accumulated_life_insurance equals $0
  assertion result.household_effects = $0.00
  assertion result.net_estate = -$0.01
  assertion result.taxable_base = -$0.01

#[test]
declaration scope Test_SUC1_Cent:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_SUC1_Cent:
  definition result.gross_estate equals $0.01
  definition result.household_effects_basis equals $0
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0
  definition result.deductible_charges equals $0
  definition result.deductible_debts equals $0
  definition result.deductible_expenses equals $0
  definition result.inheritance_share equals 1.0
  definition result.individual_additions equals $0
  definition result.accumulated_life_insurance equals $0
  assertion result.household_effects = $0.00
  assertion result.net_estate = $0.01
  assertion result.taxable_base = $0.01

#[test]
declaration scope Test_SUC1_DeclarationBelow:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_SUC1_DeclarationBelow:
  definition result.gross_estate equals $1,000
  definition result.household_effects_basis equals $500
  definition result.declared_household_effects equals Present content ($14.99)
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0
  definition result.deductible_charges equals $0
  definition result.deductible_debts equals $0
  definition result.deductible_expenses equals $0
  definition result.inheritance_share equals 1.0
  definition result.individual_additions equals $0
  definition result.accumulated_life_insurance equals $0
  assertion result.household_effects = $15.00
  assertion result.net_estate = $1,015.00
  assertion result.taxable_base = $1,015.00

#[test]
declaration scope Test_SUC1_DeclarationAt:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_SUC1_DeclarationAt:
  definition result.gross_estate equals $1,000
  definition result.household_effects_basis equals $500
  definition result.declared_household_effects equals Present content ($15.00)
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0
  definition result.deductible_charges equals $0
  definition result.deductible_debts equals $0
  definition result.deductible_expenses equals $0
  definition result.inheritance_share equals 1.0
  definition result.individual_additions equals $0
  definition result.accumulated_life_insurance equals $0
  assertion result.household_effects = $15.00
  assertion result.net_estate = $1,015.00
  assertion result.taxable_base = $1,015.00

#[test]
declaration scope Test_SUC1_DeclarationAbove:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_SUC1_DeclarationAbove:
  definition result.gross_estate equals $1,000
  definition result.household_effects_basis equals $500
  definition result.declared_household_effects equals Present content ($15.01)
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0
  definition result.deductible_charges equals $0
  definition result.deductible_debts equals $0
  definition result.deductible_expenses equals $0
  definition result.inheritance_share equals 1.0
  definition result.individual_additions equals $0
  definition result.accumulated_life_insurance equals $0
  assertion result.household_effects = $15.01
  assertion result.net_estate = $1,015.01
  assertion result.taxable_base = $1,015.01

#[test]
declaration scope Test_SUC1_ProofOfAbsence:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_SUC1_ProofOfAbsence:
  definition result.gross_estate equals $1,000
  definition result.household_effects_basis equals $500
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Present content ($0)
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0
  definition result.deductible_charges equals $0
  definition result.deductible_debts equals $0
  definition result.deductible_expenses equals $0
  definition result.inheritance_share equals 1.0
  definition result.individual_additions equals $0
  definition result.accumulated_life_insurance equals $0
  assertion result.household_effects = $0.00
  assertion result.net_estate = $1,000.00
  assertion result.taxable_base = $1,000.00

#[test]
declaration scope Test_SUC1_LowerProof:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_SUC1_LowerProof:
  definition result.gross_estate equals $1,000
  definition result.household_effects_basis equals $500
  definition result.declared_household_effects equals Present content ($13)
  definition result.proven_household_effects equals Present content ($9)
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0
  definition result.deductible_charges equals $0
  definition result.deductible_debts equals $0
  definition result.deductible_expenses equals $0
  definition result.inheritance_share equals 1.0
  definition result.individual_additions equals $0
  definition result.accumulated_life_insurance equals $0
  assertion result.household_effects = $9.00
  assertion result.net_estate = $1,009.00
  assertion result.taxable_base = $1,009.00

#[test]
declaration scope Test_SUC1_SpouseBelow:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_SUC1_SpouseBelow:
  definition result.gross_estate equals $1,000
  definition result.household_effects_basis equals $500
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Present content ($200)
  definition result.proven_spouse_allocation equals Present content ($5.99)
  definition result.common_additions equals $0
  definition result.deductible_charges equals $0
  definition result.deductible_debts equals $0
  definition result.deductible_expenses equals $0
  definition result.inheritance_share equals 1.0
  definition result.individual_additions equals $0
  definition result.accumulated_life_insurance equals $0
  assertion result.household_effects = $9.00
  assertion result.net_estate = $1,009.00
  assertion result.taxable_base = $1,009.00

#[test]
declaration scope Test_SUC1_SpouseAt:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_SUC1_SpouseAt:
  definition result.gross_estate equals $1,000
  definition result.household_effects_basis equals $500
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Present content ($200)
  definition result.proven_spouse_allocation equals Present content ($6.00)
  definition result.common_additions equals $0
  definition result.deductible_charges equals $0
  definition result.deductible_debts equals $0
  definition result.deductible_expenses equals $0
  definition result.inheritance_share equals 1.0
  definition result.individual_additions equals $0
  definition result.accumulated_life_insurance equals $0
  assertion result.household_effects = $9.00
  assertion result.net_estate = $1,009.00
  assertion result.taxable_base = $1,009.00

#[test]
declaration scope Test_SUC1_SpouseAbove:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_SUC1_SpouseAbove:
  definition result.gross_estate equals $1,000
  definition result.household_effects_basis equals $500
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Present content ($200)
  definition result.proven_spouse_allocation equals Present content ($6.01)
  definition result.common_additions equals $0
  definition result.deductible_charges equals $0
  definition result.deductible_debts equals $0
  definition result.deductible_expenses equals $0
  definition result.inheritance_share equals 1.0
  definition result.individual_additions equals $0
  definition result.accumulated_life_insurance equals $0
  assertion result.household_effects = $8.99
  assertion result.net_estate = $1,008.99
  assertion result.taxable_base = $1,008.99

#[test]
declaration scope Test_SUC1_SpouseFloor:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_SUC1_SpouseFloor:
  definition result.gross_estate equals $1,000
  definition result.household_effects_basis equals $500
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Present content ($600)
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0
  definition result.deductible_charges equals $0
  definition result.deductible_debts equals $0
  definition result.deductible_expenses equals $0
  definition result.inheritance_share equals 1.0
  definition result.individual_additions equals $0
  definition result.accumulated_life_insurance equals $0
  assertion result.household_effects = $0.00
  assertion result.net_estate = $1,000.00
  assertion result.taxable_base = $1,000.00

#[test]
declaration scope Test_SUC1_FractionWithoutIntermediateRounding:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_SUC1_FractionWithoutIntermediateRounding:
  definition result.gross_estate equals $0.50
  definition result.household_effects_basis equals $0.17
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0
  definition result.deductible_charges equals $0
  definition result.deductible_debts equals $0
  definition result.deductible_expenses equals $0
  definition result.inheritance_share equals 0.5
  definition result.individual_additions equals $0
  definition result.accumulated_life_insurance equals $0
  assertion result.household_effects = $0.01
  assertion result.net_estate = $0.51
  assertion result.taxable_base = $0.25

#[test]
declaration scope Test_SUC1_SeparateInsurance:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_SUC1_SeparateInsurance:
  definition result.gross_estate equals $1,000
  definition result.household_effects_basis equals $500
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0
  definition result.deductible_charges equals $0
  definition result.deductible_debts equals $0
  definition result.deductible_expenses equals $0
  definition result.inheritance_share equals 0.0
  definition result.individual_additions equals $0
  definition result.accumulated_life_insurance equals $200
  assertion result.household_effects = $15.00
  assertion result.net_estate = $1,015.00
  assertion result.taxable_base = $200.00

#[test]
declaration scope Test_SUC1_AdditionAndInsurance:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_SUC1_AdditionAndInsurance:
  definition result.gross_estate equals $1,000
  definition result.household_effects_basis equals $500
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $100
  definition result.deductible_charges equals $10
  definition result.deductible_debts equals $30
  definition result.deductible_expenses equals $10
  definition result.inheritance_share equals 25%
  definition result.individual_additions equals $93
  definition result.accumulated_life_insurance equals $400
  assertion result.household_effects = $15.00
  assertion result.net_estate = $1,065.00
  assertion result.taxable_base = $759.25

#[test]
declaration scope Test_SUC1_Art11Window1At0:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_SUC1_Art11Window1At0:
  definition result.gross_estate equals $1,000
  definition result.household_effects_basis equals $500
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $10.00
  definition result.deductible_charges equals $0
  definition result.deductible_debts equals $0
  definition result.deductible_expenses equals $0
  definition result.inheritance_share equals 1.0
  definition result.individual_additions equals $0
  definition result.accumulated_life_insurance equals $0
  assertion result.household_effects = $15.00
  assertion result.net_estate = $1,025.00
  assertion result.taxable_base = $1,025.00

#[test]
declaration scope Test_SUC1_Art11Window1At1:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_SUC1_Art11Window1At1:
  definition result.gross_estate equals $1,000
  definition result.household_effects_basis equals $500
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $10.00
  definition result.deductible_charges equals $0
  definition result.deductible_debts equals $0
  definition result.deductible_expenses equals $0
  definition result.inheritance_share equals 1.0
  definition result.individual_additions equals $0
  definition result.accumulated_life_insurance equals $0
  assertion result.household_effects = $15.00
  assertion result.net_estate = $1,025.00
  assertion result.taxable_base = $1,025.00

#[test]
declaration scope Test_SUC1_Art11Window1At2:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_SUC1_Art11Window1At2:
  definition result.gross_estate equals $1,000
  definition result.household_effects_basis equals $500
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0.00
  definition result.deductible_charges equals $0
  definition result.deductible_debts equals $0
  definition result.deductible_expenses equals $0
  definition result.inheritance_share equals 1.0
  definition result.individual_additions equals $0
  definition result.accumulated_life_insurance equals $0
  assertion result.household_effects = $15.00
  assertion result.net_estate = $1,015.00
  assertion result.taxable_base = $1,015.00

#[test]
declaration scope Test_SUC1_Art11Window3At2:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_SUC1_Art11Window3At2:
  definition result.gross_estate equals $1,000
  definition result.household_effects_basis equals $500
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $10.00
  definition result.deductible_charges equals $0
  definition result.deductible_debts equals $0
  definition result.deductible_expenses equals $0
  definition result.inheritance_share equals 1.0
  definition result.individual_additions equals $0
  definition result.accumulated_life_insurance equals $0
  assertion result.household_effects = $15.00
  assertion result.net_estate = $1,025.00
  assertion result.taxable_base = $1,025.00

#[test]
declaration scope Test_SUC1_Art11Window3At3:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_SUC1_Art11Window3At3:
  definition result.gross_estate equals $1,000
  definition result.household_effects_basis equals $500
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $10.00
  definition result.deductible_charges equals $0
  definition result.deductible_debts equals $0
  definition result.deductible_expenses equals $0
  definition result.inheritance_share equals 1.0
  definition result.individual_additions equals $0
  definition result.accumulated_life_insurance equals $0
  assertion result.household_effects = $15.00
  assertion result.net_estate = $1,025.00
  assertion result.taxable_base = $1,025.00

#[test]
declaration scope Test_SUC1_Art11Window3At4:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_SUC1_Art11Window3At4:
  definition result.gross_estate equals $1,000
  definition result.household_effects_basis equals $500
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0.00
  definition result.deductible_charges equals $0
  definition result.deductible_debts equals $0
  definition result.deductible_expenses equals $0
  definition result.inheritance_share equals 1.0
  definition result.individual_additions equals $0
  definition result.accumulated_life_insurance equals $0
  assertion result.household_effects = $15.00
  assertion result.net_estate = $1,015.00
  assertion result.taxable_base = $1,015.00

#[test]
declaration scope Test_SUC1_Art11Window4At3:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_SUC1_Art11Window4At3:
  definition result.gross_estate equals $1,000
  definition result.household_effects_basis equals $500
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $10.00
  definition result.deductible_charges equals $0
  definition result.deductible_debts equals $0
  definition result.deductible_expenses equals $0
  definition result.inheritance_share equals 1.0
  definition result.individual_additions equals $0
  definition result.accumulated_life_insurance equals $0
  assertion result.household_effects = $15.00
  assertion result.net_estate = $1,025.00
  assertion result.taxable_base = $1,025.00

#[test]
declaration scope Test_SUC1_Art11Window4At4:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_SUC1_Art11Window4At4:
  definition result.gross_estate equals $1,000
  definition result.household_effects_basis equals $500
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $10.00
  definition result.deductible_charges equals $0
  definition result.deductible_debts equals $0
  definition result.deductible_expenses equals $0
  definition result.inheritance_share equals 1.0
  definition result.individual_additions equals $0
  definition result.accumulated_life_insurance equals $0
  assertion result.household_effects = $15.00
  assertion result.net_estate = $1,025.00
  assertion result.taxable_base = $1,025.00

#[test]
declaration scope Test_SUC1_Art11Window4At5:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_SUC1_Art11Window4At5:
  definition result.gross_estate equals $1,000
  definition result.household_effects_basis equals $500
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0.00
  definition result.deductible_charges equals $0
  definition result.deductible_debts equals $0
  definition result.deductible_expenses equals $0
  definition result.inheritance_share equals 1.0
  definition result.individual_additions equals $0
  definition result.accumulated_life_insurance equals $0
  assertion result.household_effects = $15.00
  assertion result.net_estate = $1,015.00
  assertion result.taxable_base = $1,015.00

#[test]
declaration scope Test_SUC1_PendingOpposition:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_SUC1_PendingOpposition:
  definition result.gross_estate equals $1,000
  definition result.household_effects_basis equals $500
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0
  definition result.deductible_charges equals $0
  definition result.deductible_debts equals $0
  definition result.deductible_expenses equals $0
  definition result.inheritance_share equals 1.0
  definition result.individual_additions equals $30
  definition result.accumulated_life_insurance equals $0
  assertion result.household_effects = $15.00
  assertion result.net_estate = $1,015.00
  assertion result.taxable_base = $1,045.00

#[test]
declaration scope Test_SUC1_SubstitutionProven:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_SUC1_SubstitutionProven:
  definition result.gross_estate equals $1,000
  definition result.household_effects_basis equals $500
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $20
  definition result.deductible_charges equals $0
  definition result.deductible_debts equals $0
  definition result.deductible_expenses equals $0
  definition result.inheritance_share equals 1.0
  definition result.individual_additions equals $0
  definition result.accumulated_life_insurance equals $0
  assertion result.household_effects = $15.00
  assertion result.net_estate = $1,035.00
  assertion result.taxable_base = $1,035.00

#[test]
declaration scope Test_SUC1_MortgageWithoutDebt:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_SUC1_MortgageWithoutDebt:
  definition result.gross_estate equals $1,000
  definition result.household_effects_basis equals $500
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0
  definition result.deductible_charges equals $5
  definition result.deductible_debts equals $0
  definition result.deductible_expenses equals $0
  definition result.inheritance_share equals 1.0
  definition result.individual_additions equals $0
  definition result.accumulated_life_insurance equals $0
  assertion result.household_effects = $15.00
  assertion result.net_estate = $1,010.00
  assertion result.taxable_base = $1,010.00

#[test]
declaration scope Test_SUC1_ExcludedCreditor:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_SUC1_ExcludedCreditor:
  definition result.gross_estate equals $1,000
  definition result.household_effects_basis equals $500
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0
  definition result.deductible_charges equals $0
  definition result.deductible_debts equals $0
  definition result.deductible_expenses equals $20
  definition result.inheritance_share equals 1.0
  definition result.individual_additions equals $0
  definition result.accumulated_life_insurance equals $0
  assertion result.household_effects = $15.00
  assertion result.net_estate = $995.00
  assertion result.taxable_base = $995.00

#[test]
declaration scope Test_SUC1_DisproportionateFuneral:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_SUC1_DisproportionateFuneral:
  definition result.gross_estate equals $1,000
  definition result.household_effects_basis equals $500
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0
  definition result.deductible_charges equals $0
  definition result.deductible_debts equals $24
  definition result.deductible_expenses equals $0
  definition result.inheritance_share equals 1.0
  definition result.individual_additions equals $0
  definition result.accumulated_life_insurance equals $0
  assertion result.household_effects = $15.00
  assertion result.net_estate = $991.00
  assertion result.taxable_base = $991.00

#[test]
declaration scope Test_SUC1_BelowWholeShare:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_SUC1_BelowWholeShare:
  definition result.gross_estate equals $1,000
  definition result.household_effects_basis equals $500
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0
  definition result.deductible_charges equals $0
  definition result.deductible_debts equals $0
  definition result.deductible_expenses equals $0
  definition result.inheritance_share equals 0.99
  definition result.individual_additions equals $0
  definition result.accumulated_life_insurance equals $0
  assertion result.household_effects = $15.00
  assertion result.net_estate = $1,015.00
  assertion result.taxable_base = $1,004.85

#[test]
declaration scope Test_SUC1_GuaranteedDebt:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_SUC1_GuaranteedDebt:
  definition result.gross_estate equals $1,000
  definition result.household_effects_basis equals $500
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0
  definition result.deductible_charges equals $0
  definition result.deductible_debts equals $200
  definition result.deductible_expenses equals $0
  definition result.inheritance_share equals 1.0
  definition result.individual_additions equals $0
  definition result.accumulated_life_insurance equals $0
  assertion result.household_effects = $15.00
  assertion result.net_estate = $815.00
  assertion result.taxable_base = $815.00
```

## Precondiciones · ADR 079 §1

Cada caso de rechazo se ejecuta por separado con `clerk run -s Reject_…` y debe fallar por aserción.

```catala
declaration scope Reject_SUC1_ContradictoryEvidence:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Reject_SUC1_ContradictoryEvidence:
  definition result.gross_estate equals $1,000
  definition result.household_effects_basis equals $500
  definition result.declared_household_effects equals Present content ($16)
  definition result.proven_household_effects equals Present content ($0)
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0
  definition result.deductible_charges equals $0
  definition result.deductible_debts equals $0
  definition result.deductible_expenses equals $0
  definition result.inheritance_share equals 1.0
  definition result.individual_additions equals $0
  definition result.accumulated_life_insurance equals $0

declaration scope Reject_SUC1_ExcessBasis:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Reject_SUC1_ExcessBasis:
  definition result.gross_estate equals $1,000
  definition result.household_effects_basis equals $1,000.01
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0
  definition result.deductible_charges equals $0
  definition result.deductible_debts equals $0
  definition result.deductible_expenses equals $0
  definition result.inheritance_share equals 1.0
  definition result.individual_additions equals $0
  definition result.accumulated_life_insurance equals $0

declaration scope Reject_SUC1_ExcessShare:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Reject_SUC1_ExcessShare:
  definition result.gross_estate equals $1,000
  definition result.household_effects_basis equals $500
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0
  definition result.deductible_charges equals $0
  definition result.deductible_debts equals $0
  definition result.deductible_expenses equals $0
  definition result.inheritance_share equals 1.01
  definition result.individual_additions equals $0
  definition result.accumulated_life_insurance equals $0

declaration scope Reject_SUC1_NegativeInventory:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Reject_SUC1_NegativeInventory:
  definition result.gross_estate equals -$0.01
  definition result.household_effects_basis equals $0
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0
  definition result.deductible_charges equals $0
  definition result.deductible_debts equals $0
  definition result.deductible_expenses equals $0
  definition result.inheritance_share equals 1.0
  definition result.individual_additions equals $0
  definition result.accumulated_life_insurance equals $0
```
