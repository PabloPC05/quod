> Using Alava_taxable_base

# W2-VI-07 · Reducciones y compensación de bases liquidables

ADR 081 · CCAA_ALAVA 67 · CCAA_ALAVA 68 · CCAA_ALAVA 69

```catala
#[test]
declaration scope Test_Alava_07_GeneralBelow_Oracle:
  result scope Alava_taxable_base.AlavaTaxableBase

scope Test_Alava_07_GeneralBelow_Oracle:
  definition result.general_tax_base equals -$0.01
  definition result.savings_tax_base equals $0.00
  definition result.judicial_spousal_pension_paid equals $0.00
  definition result.judicial_non_child_alimony_paid equals $0.00
  definition result.social_security_reduction equals $0.00
  definition result.disabled_person_reduction equals $0.00
  definition result.prior_years_negative_general_taxable_base equals $0.00
  assertion (result.general_pension_reduction = $0.00)
  assertion (result.savings_pension_reduction = $0.00)
  assertion (result.compensatory_pension_and_alimony_reduction = $0.00)
  assertion (result.applied_social_security_reduction = $0.00)
  assertion (result.general_taxable_base_before_offset = (-$0.01))
  assertion (result.general_taxable_base = (-$0.01))
  assertion (result.savings_taxable_base = $0.00)
  assertion (result.unused_negative_general_taxable_base = $0.01)

#[test]
declaration scope Test_Alava_07_PensionBelow_Oracle:
  result scope Alava_taxable_base.AlavaTaxableBase

scope Test_Alava_07_PensionBelow_Oracle:
  definition result.general_tax_base equals $100.00
  definition result.savings_tax_base equals $10.00
  definition result.judicial_spousal_pension_paid equals $99.99
  definition result.judicial_non_child_alimony_paid equals $0.00
  definition result.social_security_reduction equals $0.00
  definition result.disabled_person_reduction equals $0.00
  definition result.prior_years_negative_general_taxable_base equals $0.00
  assertion (result.general_pension_reduction = $99.99)
  assertion (result.savings_pension_reduction = $0.00)
  assertion (result.compensatory_pension_and_alimony_reduction = $99.99)
  assertion (result.applied_social_security_reduction = $0.00)
  assertion (result.general_taxable_base_before_offset = $0.01)
  assertion (result.general_taxable_base = $0.01)
  assertion (result.savings_taxable_base = $10.00)
  assertion (result.unused_negative_general_taxable_base = $0.00)

#[test]
declaration scope Test_Alava_07_GeneralAt_Oracle:
  result scope Alava_taxable_base.AlavaTaxableBase

scope Test_Alava_07_GeneralAt_Oracle:
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.judicial_spousal_pension_paid equals $0.00
  definition result.judicial_non_child_alimony_paid equals $0.00
  definition result.social_security_reduction equals $0.00
  definition result.disabled_person_reduction equals $0.00
  definition result.prior_years_negative_general_taxable_base equals $0.00
  assertion (result.general_pension_reduction = $0.00)
  assertion (result.savings_pension_reduction = $0.00)
  assertion (result.compensatory_pension_and_alimony_reduction = $0.00)
  assertion (result.applied_social_security_reduction = $0.00)
  assertion (result.general_taxable_base_before_offset = $0.00)
  assertion (result.general_taxable_base = $0.00)
  assertion (result.savings_taxable_base = $0.00)
  assertion (result.unused_negative_general_taxable_base = $0.00)

#[test]
declaration scope Test_Alava_07_PensionAt_Oracle:
  result scope Alava_taxable_base.AlavaTaxableBase

scope Test_Alava_07_PensionAt_Oracle:
  definition result.general_tax_base equals $100.00
  definition result.savings_tax_base equals $10.00
  definition result.judicial_spousal_pension_paid equals $100.00
  definition result.judicial_non_child_alimony_paid equals $0.00
  definition result.social_security_reduction equals $0.00
  definition result.disabled_person_reduction equals $0.00
  definition result.prior_years_negative_general_taxable_base equals $0.00
  assertion (result.general_pension_reduction = $100.00)
  assertion (result.savings_pension_reduction = $0.00)
  assertion (result.compensatory_pension_and_alimony_reduction = $100.00)
  assertion (result.applied_social_security_reduction = $0.00)
  assertion (result.general_taxable_base_before_offset = $0.00)
  assertion (result.general_taxable_base = $0.00)
  assertion (result.savings_taxable_base = $10.00)
  assertion (result.unused_negative_general_taxable_base = $0.00)

#[test]
declaration scope Test_Alava_07_GeneralAbove_Oracle:
  result scope Alava_taxable_base.AlavaTaxableBase

scope Test_Alava_07_GeneralAbove_Oracle:
  definition result.general_tax_base equals $0.01
  definition result.savings_tax_base equals $0.00
  definition result.judicial_spousal_pension_paid equals $0.00
  definition result.judicial_non_child_alimony_paid equals $0.00
  definition result.social_security_reduction equals $0.00
  definition result.disabled_person_reduction equals $0.00
  definition result.prior_years_negative_general_taxable_base equals $0.00
  assertion (result.general_pension_reduction = $0.00)
  assertion (result.savings_pension_reduction = $0.00)
  assertion (result.compensatory_pension_and_alimony_reduction = $0.00)
  assertion (result.applied_social_security_reduction = $0.00)
  assertion (result.general_taxable_base_before_offset = $0.01)
  assertion (result.general_taxable_base = $0.01)
  assertion (result.savings_taxable_base = $0.00)
  assertion (result.unused_negative_general_taxable_base = $0.00)

#[test]
declaration scope Test_Alava_07_PensionAbove_Oracle:
  result scope Alava_taxable_base.AlavaTaxableBase

scope Test_Alava_07_PensionAbove_Oracle:
  definition result.general_tax_base equals $100.00
  definition result.savings_tax_base equals $10.00
  definition result.judicial_spousal_pension_paid equals $100.01
  definition result.judicial_non_child_alimony_paid equals $0.00
  definition result.social_security_reduction equals $0.00
  definition result.disabled_person_reduction equals $0.00
  definition result.prior_years_negative_general_taxable_base equals $0.00
  assertion (result.general_pension_reduction = $100.00)
  assertion (result.savings_pension_reduction = $0.01)
  assertion (result.compensatory_pension_and_alimony_reduction = $100.01)
  assertion (result.applied_social_security_reduction = $0.00)
  assertion (result.general_taxable_base_before_offset = $0.00)
  assertion (result.general_taxable_base = $0.00)
  assertion (result.savings_taxable_base = $9.99)
  assertion (result.unused_negative_general_taxable_base = $0.00)

#[test]
declaration scope Test_Alava_07_JudicialFirst_Oracle:
  result scope Alava_taxable_base.AlavaTaxableBase

scope Test_Alava_07_JudicialFirst_Oracle:
  definition result.general_tax_base equals $1,000.00
  definition result.savings_tax_base equals $800.00
  definition result.judicial_spousal_pension_paid equals $900.00
  definition result.judicial_non_child_alimony_paid equals $450.00
  definition result.social_security_reduction equals $500.00
  definition result.disabled_person_reduction equals $500.00
  definition result.prior_years_negative_general_taxable_base equals $120.00
  assertion (result.general_pension_reduction = $1,000.00)
  assertion (result.savings_pension_reduction = $350.00)
  assertion (result.compensatory_pension_and_alimony_reduction = $1,350.00)
  assertion (result.applied_social_security_reduction = $0.00)
  assertion (result.general_taxable_base_before_offset = $0.00)
  assertion (result.general_taxable_base = $0.00)
  assertion (result.savings_taxable_base = $450.00)
  assertion (result.unused_negative_general_taxable_base = $120.00)

#[test]
declaration scope Test_Alava_07_BothExhausted_Oracle:
  result scope Alava_taxable_base.AlavaTaxableBase

scope Test_Alava_07_BothExhausted_Oracle:
  definition result.general_tax_base equals $500.00
  definition result.savings_tax_base equals $300.00
  definition result.judicial_spousal_pension_paid equals $1,000.00
  definition result.judicial_non_child_alimony_paid equals $0.00
  definition result.social_security_reduction equals $0.00
  definition result.disabled_person_reduction equals $0.00
  definition result.prior_years_negative_general_taxable_base equals $0.00
  assertion (result.general_pension_reduction = $500.00)
  assertion (result.savings_pension_reduction = $300.00)
  assertion (result.compensatory_pension_and_alimony_reduction = $800.00)
  assertion (result.applied_social_security_reduction = $0.00)
  assertion (result.general_taxable_base_before_offset = $0.00)
  assertion (result.general_taxable_base = $0.00)
  assertion (result.savings_taxable_base = $0.00)
  assertion (result.unused_negative_general_taxable_base = $0.00)

#[test]
declaration scope Test_Alava_07_AfterPlans_Oracle:
  result scope Alava_taxable_base.AlavaTaxableBase

scope Test_Alava_07_AfterPlans_Oracle:
  definition result.general_tax_base equals $5,000.00
  definition result.savings_tax_base equals $1,500.00
  definition result.judicial_spousal_pension_paid equals $600.00
  definition result.judicial_non_child_alimony_paid equals $400.00
  definition result.social_security_reduction equals $2,000.00
  definition result.disabled_person_reduction equals $500.00
  definition result.prior_years_negative_general_taxable_base equals $900.00
  assertion (result.general_pension_reduction = $1,000.00)
  assertion (result.savings_pension_reduction = $0.00)
  assertion (result.compensatory_pension_and_alimony_reduction = $1,000.00)
  assertion (result.applied_social_security_reduction = $2,500.00)
  assertion (result.general_taxable_base_before_offset = $1,500.00)
  assertion (result.general_taxable_base = $600.00)
  assertion (result.savings_taxable_base = $1,500.00)
  assertion (result.unused_negative_general_taxable_base = $0.00)

#[test]
declaration scope Test_Alava_07_PlansCapped_Oracle:
  result scope Alava_taxable_base.AlavaTaxableBase

scope Test_Alava_07_PlansCapped_Oracle:
  definition result.general_tax_base equals $2,000.00
  definition result.savings_tax_base equals $800.00
  definition result.judicial_spousal_pension_paid equals $1,000.00
  definition result.judicial_non_child_alimony_paid equals $0.00
  definition result.social_security_reduction equals $900.00
  definition result.disabled_person_reduction equals $500.00
  definition result.prior_years_negative_general_taxable_base equals $250.00
  assertion (result.general_pension_reduction = $1,000.00)
  assertion (result.savings_pension_reduction = $0.00)
  assertion (result.compensatory_pension_and_alimony_reduction = $1,000.00)
  assertion (result.applied_social_security_reduction = $1,000.00)
  assertion (result.general_taxable_base_before_offset = $0.00)
  assertion (result.general_taxable_base = $0.00)
  assertion (result.savings_taxable_base = $800.00)
  assertion (result.unused_negative_general_taxable_base = $250.00)

#[test]
declaration scope Test_Alava_07_CarryForward_Oracle:
  result scope Alava_taxable_base.AlavaTaxableBase

scope Test_Alava_07_CarryForward_Oracle:
  definition result.general_tax_base equals $1,300.00
  definition result.savings_tax_base equals $400.00
  definition result.judicial_spousal_pension_paid equals $0.00
  definition result.judicial_non_child_alimony_paid equals $0.00
  definition result.social_security_reduction equals $500.00
  definition result.disabled_person_reduction equals $200.00
  definition result.prior_years_negative_general_taxable_base equals $1,000.00
  assertion (result.general_pension_reduction = $0.00)
  assertion (result.savings_pension_reduction = $0.00)
  assertion (result.compensatory_pension_and_alimony_reduction = $0.00)
  assertion (result.applied_social_security_reduction = $700.00)
  assertion (result.general_taxable_base_before_offset = $600.00)
  assertion (result.general_taxable_base = $0.00)
  assertion (result.savings_taxable_base = $400.00)
  assertion (result.unused_negative_general_taxable_base = $400.00)

#[test]
declaration scope Test_Alava_07_ExistingDeficit_Oracle:
  result scope Alava_taxable_base.AlavaTaxableBase

scope Test_Alava_07_ExistingDeficit_Oracle:
  definition result.general_tax_base equals -$900.00
  definition result.savings_tax_base equals $600.00
  definition result.judicial_spousal_pension_paid equals $400.00
  definition result.judicial_non_child_alimony_paid equals $0.00
  definition result.social_security_reduction equals $100.00
  definition result.disabled_person_reduction equals $80.00
  definition result.prior_years_negative_general_taxable_base equals $100.00
  assertion (result.general_pension_reduction = $0.00)
  assertion (result.savings_pension_reduction = $400.00)
  assertion (result.compensatory_pension_and_alimony_reduction = $400.00)
  assertion (result.applied_social_security_reduction = $0.00)
  assertion (result.general_taxable_base_before_offset = (-$900.00))
  assertion (result.general_taxable_base = (-$900.00))
  assertion (result.savings_taxable_base = $200.00)
  assertion (result.unused_negative_general_taxable_base = $1,000.00)

#[test]
declaration scope Test_Alava_07_InvalidReductions_Oracle:
  result scope Alava_taxable_base.AlavaTaxableBase

scope Test_Alava_07_InvalidReductions_Oracle:
  definition result.general_tax_base equals $500.00
  definition result.savings_tax_base equals $300.00
  definition result.judicial_spousal_pension_paid equals -$40.00
  definition result.judicial_non_child_alimony_paid equals $100.00
  definition result.social_security_reduction equals -$20.00
  definition result.disabled_person_reduction equals $50.00
  definition result.prior_years_negative_general_taxable_base equals -$10.00
  assertion (result.general_pension_reduction = $100.00)
  assertion (result.savings_pension_reduction = $0.00)
  assertion (result.compensatory_pension_and_alimony_reduction = $100.00)
  assertion (result.applied_social_security_reduction = $50.00)
  assertion (result.general_taxable_base_before_offset = $350.00)
  assertion (result.general_taxable_base = $350.00)
  assertion (result.savings_taxable_base = $300.00)
  assertion (result.unused_negative_general_taxable_base = $0.00)
```
