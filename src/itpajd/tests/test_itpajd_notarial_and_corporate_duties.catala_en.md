> Using Itpajd_notarial_and_corporate_duties

# W7-ITP-02 · Coder · ADR 079

```catala
#[test]
declaration scope Test_ITP2_OutsideCorporateDutyZero:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdCorporateDuty

scope Test_ITP2_OutsideCorporateDutyZero:
  definition result.corporate_transaction equals OutsideCorporateDuty
  definition result.delivered_assets_value equals $0.00
  definition result.contribution_base equals $0.00
  assertion result.subject_to_corporate_duty = false
  assertion result.corporate_exemption_applies = false
  assertion result.corporate_taxable_base = $0.00
  assertion result.corporate_duty = $0.00

#[test]
declaration scope Test_ITP2_IncorporationZero:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdCorporateDuty

scope Test_ITP2_IncorporationZero:
  definition result.corporate_transaction equals Incorporation
  definition result.delivered_assets_value equals $0.00
  definition result.contribution_base equals $0.00
  assertion result.subject_to_corporate_duty = true
  assertion result.corporate_exemption_applies = true
  assertion result.corporate_taxable_base = $0.00
  assertion result.corporate_duty = $0.00

#[test]
declaration scope Test_ITP2_IncorporationAssets:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdCorporateDuty

scope Test_ITP2_IncorporationAssets:
  definition result.corporate_transaction equals Incorporation
  definition result.delivered_assets_value equals $0.00
  definition result.contribution_base equals $1,000.50
  assertion result.subject_to_corporate_duty = true
  assertion result.corporate_exemption_applies = true
  assertion result.corporate_taxable_base = $1,000.50
  assertion result.corporate_duty = $0.00

#[test]
declaration scope Test_ITP2_CapitalIncreaseZero:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdCorporateDuty

scope Test_ITP2_CapitalIncreaseZero:
  definition result.corporate_transaction equals CapitalIncrease
  definition result.delivered_assets_value equals $0.00
  definition result.contribution_base equals $0.00
  assertion result.subject_to_corporate_duty = true
  assertion result.corporate_exemption_applies = true
  assertion result.corporate_taxable_base = $0.00
  assertion result.corporate_duty = $0.00

#[test]
declaration scope Test_ITP2_CapitalIncreaseAssets:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdCorporateDuty

scope Test_ITP2_CapitalIncreaseAssets:
  definition result.corporate_transaction equals CapitalIncrease
  definition result.delivered_assets_value equals $0.00
  definition result.contribution_base equals $1,000.50
  assertion result.subject_to_corporate_duty = true
  assertion result.corporate_exemption_applies = true
  assertion result.corporate_taxable_base = $1,000.50
  assertion result.corporate_duty = $0.00

#[test]
declaration scope Test_ITP2_CapitalReductionZero:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdCorporateDuty

scope Test_ITP2_CapitalReductionZero:
  definition result.corporate_transaction equals CapitalReduction
  definition result.delivered_assets_value equals $0.00
  definition result.contribution_base equals $0.00
  assertion result.subject_to_corporate_duty = true
  assertion result.corporate_exemption_applies = false
  assertion result.corporate_taxable_base = $0.00
  assertion result.corporate_duty = $0.00

#[test]
declaration scope Test_ITP2_CapitalReductionAssets:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdCorporateDuty

scope Test_ITP2_CapitalReductionAssets:
  definition result.corporate_transaction equals CapitalReduction
  definition result.delivered_assets_value equals $1,000.50
  definition result.contribution_base equals $0.00
  assertion result.subject_to_corporate_duty = true
  assertion result.corporate_exemption_applies = false
  assertion result.corporate_taxable_base = $1,000.50
  assertion result.corporate_duty = $10.01

#[test]
declaration scope Test_ITP2_DissolutionZero:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdCorporateDuty

scope Test_ITP2_DissolutionZero:
  definition result.corporate_transaction equals Dissolution
  definition result.delivered_assets_value equals $0.00
  definition result.contribution_base equals $0.00
  assertion result.subject_to_corporate_duty = true
  assertion result.corporate_exemption_applies = false
  assertion result.corporate_taxable_base = $0.00
  assertion result.corporate_duty = $0.00

#[test]
declaration scope Test_ITP2_DissolutionAssets:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdCorporateDuty

scope Test_ITP2_DissolutionAssets:
  definition result.corporate_transaction equals Dissolution
  definition result.delivered_assets_value equals $1,000.50
  definition result.contribution_base equals $0.00
  assertion result.subject_to_corporate_duty = true
  assertion result.corporate_exemption_applies = false
  assertion result.corporate_taxable_base = $1,000.50
  assertion result.corporate_duty = $10.01

#[test]
declaration scope Test_ITP2_NoNotarialDocumentSheets:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_NoNotarialDocumentSheets:
  definition result.notarial_document equals NoNotarialDocument
  definition result.stamped_units equals 2
  definition result.uses_double_sheets equals true
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.00
  assertion result.subject_to_variable_duty = false
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $0.00
  assertion result.applicable_rate = 0.0
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.00

#[test]
declaration scope Test_ITP2_NoNotarialDocumentFolios:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_NoNotarialDocumentFolios:
  definition result.notarial_document equals NoNotarialDocument
  definition result.stamped_units equals 2
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.00
  assertion result.subject_to_variable_duty = false
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $0.00
  assertion result.applicable_rate = 0.0
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.00

#[test]
declaration scope Test_ITP2_OriginalInstrumentSheets:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_OriginalInstrumentSheets:
  definition result.notarial_document equals OriginalInstrument
  definition result.stamped_units equals 2
  definition result.uses_double_sheets equals true
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.60
  assertion result.subject_to_variable_duty = false
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $0.00
  assertion result.applicable_rate = 0.0
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.60

#[test]
declaration scope Test_ITP2_OriginalInstrumentFolios:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_OriginalInstrumentFolios:
  definition result.notarial_document equals OriginalInstrument
  definition result.stamped_units equals 2
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.30
  assertion result.subject_to_variable_duty = false
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $0.00
  assertion result.applicable_rate = 0.0
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.30

#[test]
declaration scope Test_ITP2_FirstCertifiedCopySheets:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_FirstCertifiedCopySheets:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 2
  definition result.uses_double_sheets equals true
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.60
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $100,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $500.00
  assertion result.notarial_duty = $500.60

#[test]
declaration scope Test_ITP2_FirstCertifiedCopyFolios:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_FirstCertifiedCopyFolios:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 2
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.30
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $100,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $500.00
  assertion result.notarial_duty = $500.30

#[test]
declaration scope Test_ITP2_LaterCertifiedCopySheets:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_LaterCertifiedCopySheets:
  definition result.notarial_document equals LaterCertifiedCopy
  definition result.stamped_units equals 2
  definition result.uses_double_sheets equals true
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.60
  assertion result.subject_to_variable_duty = false
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $0.00
  assertion result.applicable_rate = 0.0
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.60

#[test]
declaration scope Test_ITP2_LaterCertifiedCopyFolios:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_LaterCertifiedCopyFolios:
  definition result.notarial_document equals LaterCertifiedCopy
  definition result.stamped_units equals 2
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.30
  assertion result.subject_to_variable_duty = false
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $0.00
  assertion result.applicable_rate = 0.0
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.30

#[test]
declaration scope Test_ITP2_SimpleCopySheets:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_SimpleCopySheets:
  definition result.notarial_document equals SimpleCopy
  definition result.stamped_units equals 2
  definition result.uses_double_sheets equals true
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.00
  assertion result.subject_to_variable_duty = false
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $0.00
  assertion result.applicable_rate = 0.0
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.00

#[test]
declaration scope Test_ITP2_SimpleCopyFolios:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_SimpleCopyFolios:
  definition result.notarial_document equals SimpleCopy
  definition result.stamped_units equals 2
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.00
  assertion result.subject_to_variable_duty = false
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $0.00
  assertion result.applicable_rate = 0.0
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.00

#[test]
declaration scope Test_ITP2_NotarialTestimonySheets:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_NotarialTestimonySheets:
  definition result.notarial_document equals NotarialTestimony
  definition result.stamped_units equals 2
  definition result.uses_double_sheets equals true
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.60
  assertion result.subject_to_variable_duty = false
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $0.00
  assertion result.applicable_rate = 0.0
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.60

#[test]
declaration scope Test_ITP2_NotarialTestimonyFolios:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_NotarialTestimonyFolios:
  definition result.notarial_document equals NotarialTestimony
  definition result.stamped_units equals 2
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.30
  assertion result.subject_to_variable_duty = false
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $0.00
  assertion result.applicable_rate = 0.0
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.30

#[test]
declaration scope Test_ITP2_Excluded_subject_to_tpo:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_Excluded_subject_to_tpo:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals true
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = false
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $0.00
  assertion result.applicable_rate = 0.0
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.15

#[test]
declaration scope Test_ITP2_Excluded_subject_to_inheritance_and_gift_tax:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_Excluded_subject_to_inheritance_and_gift_tax:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals true
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = false
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $0.00
  assertion result.applicable_rate = 0.0
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.15

#[test]
declaration scope Test_ITP2_Excluded_subject_to_corporate_duty:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_Excluded_subject_to_corporate_duty:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals true
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = false
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $0.00
  assertion result.applicable_rate = 0.0
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.15

#[test]
declaration scope Test_ITP2_Excluded_valuable_object:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_Excluded_valuable_object:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals false
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = false
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $0.00
  assertion result.applicable_rate = 0.0
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.15

#[test]
declaration scope Test_ITP2_Excluded_registrable_act:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_Excluded_registrable_act:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals false
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = false
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $0.00
  assertion result.applicable_rate = 0.0
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.15

#[test]
declaration scope Test_ITP2_BaseAt:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_BaseAt:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $0.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $0.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.15

#[test]
declaration scope Test_ITP2_BaseAbove:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_BaseAbove:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $0.01
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $0.01
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.15

#[test]
declaration scope Test_ITP2_Stamp15Below:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_Stamp15Below:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $0.14
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $0.14
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.15

#[test]
declaration scope Test_ITP2_Stamp15At:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_Stamp15At:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $0.15
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $0.15
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.15

#[test]
declaration scope Test_ITP2_Stamp15Above:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_Stamp15Above:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $0.16
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $0.16
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.15

#[test]
declaration scope Test_ITP2_Stamp30Below:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_Stamp30Below:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals true
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $0.29
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.30
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $0.29
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.30

#[test]
declaration scope Test_ITP2_Stamp30At:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_Stamp30At:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals true
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $0.30
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.30
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $0.30
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.30

#[test]
declaration scope Test_ITP2_Stamp30Above:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_Stamp30Above:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals true
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $0.31
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.30
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $0.31
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.30

#[test]
declaration scope Test_ITP2_RegionalRate0:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_RegionalRate0:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Present content (0.0)
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $100,000.00
  assertion result.applicable_rate = 0.0
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.15

#[test]
declaration scope Test_ITP2_RegionalRate1:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_RegionalRate1:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Present content (0.0049)
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $100,000.00
  assertion result.applicable_rate = 0.0049
  assertion result.variable_duty = $490.00
  assertion result.notarial_duty = $490.15

#[test]
declaration scope Test_ITP2_RegionalRate2:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_RegionalRate2:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Present content (0.005)
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $100,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $500.00
  assertion result.notarial_duty = $500.15

#[test]
declaration scope Test_ITP2_RegionalRate3:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_RegionalRate3:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Present content (0.0051)
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $100,000.00
  assertion result.applicable_rate = 0.0051
  assertion result.variable_duty = $510.00
  assertion result.notarial_duty = $510.15

#[test]
declaration scope Test_ITP2_RegionalRate4:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_RegionalRate4:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Present content (0.0099)
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $100,000.00
  assertion result.applicable_rate = 0.0099
  assertion result.variable_duty = $990.00
  assertion result.notarial_duty = $990.15

#[test]
declaration scope Test_ITP2_RegionalRate5:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_RegionalRate5:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Present content (0.01)
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $100,000.00
  assertion result.applicable_rate = 0.01
  assertion result.variable_duty = $1,000.00
  assertion result.notarial_duty = $1,000.15

#[test]
declaration scope Test_ITP2_RegionalRate6:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_RegionalRate6:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Present content (0.0101)
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $100,000.00
  assertion result.applicable_rate = 0.0101
  assertion result.variable_duty = $1,010.00
  assertion result.notarial_duty = $1,010.15

#[test]
declaration scope Test_ITP2_RegionalRate7:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_RegionalRate7:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Present content (0.015)
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $100,000.00
  assertion result.applicable_rate = 0.015
  assertion result.variable_duty = $1,500.00
  assertion result.notarial_duty = $1,500.15

#[test]
declaration scope Test_ITP2_PropertyFloor:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_PropertyFloor:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Present content ($125,000)
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $125,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $625.00
  assertion result.notarial_duty = $625.15

#[test]
declaration scope Test_ITP2_LowerFloor:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_LowerFloor:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Present content ($75,000)
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $100,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $500.00
  assertion result.notarial_duty = $500.15

#[test]
declaration scope Test_ITP2_ThreeInterestYears:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_ThreeInterestYears:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals true
  definition result.mortgage_loan_creation equals true
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $100,000
  definition result.annual_interest_amount equals $5,000
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = true
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $115,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $575.00
  assertion result.notarial_duty = $575.15

#[test]
declaration scope Test_ITP2_ExplicitGuarantee:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_ExplicitGuarantee:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Present content ($170,000)
  definition result.mortgage_loan equals true
  definition result.mortgage_loan_creation equals true
  definition result.secured_amount equals Present content ($135,000)
  definition result.loan_principal equals $100,000
  definition result.annual_interest_amount equals $5,000
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = true
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $135,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $675.00
  assertion result.notarial_duty = $675.15

#[test]
declaration scope Test_ITP2_UnprotectedHome:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_UnprotectedHome:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals true
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $100,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $500.00
  assertion result.notarial_duty = $500.15

#[test]
declaration scope Test_ITP2_ProtectedFirst:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_ProtectedFirst:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals true
  definition result.first_housing_transfer equals true
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = true
  assertion result.exempt_variable_base = $100,000.00
  assertion result.variable_taxable_base = $100,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.15

#[test]
declaration scope Test_ITP2_ProtectedLater:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_ProtectedLater:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals true
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $100,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $500.00
  assertion result.notarial_duty = $500.15

#[test]
declaration scope Test_ITP2_ProtectedPrincipalBelow:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_ProtectedPrincipalBelow:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals true
  definition result.mortgage_loan_creation equals true
  definition result.secured_amount equals Present content ($135,000)
  definition result.loan_principal equals $99,999.99
  definition result.annual_interest_amount equals $5,000
  definition result.protected_housing_qualified equals true
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals true
  definition result.housing_price equals $100,000
  definition result.maximum_housing_price equals $100,000
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = true
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = true
  assertion result.exempt_variable_base = $135,000.00
  assertion result.variable_taxable_base = $135,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.15

#[test]
declaration scope Test_ITP2_MaximumPriceBelow:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_MaximumPriceBelow:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals true
  definition result.mortgage_loan_creation equals true
  definition result.secured_amount equals Present content ($135,000)
  definition result.loan_principal equals $100,000
  definition result.annual_interest_amount equals $5,000
  definition result.protected_housing_qualified equals true
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals true
  definition result.housing_price equals $100,000
  definition result.maximum_housing_price equals $99,999.99
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = true
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $135,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $675.00
  assertion result.notarial_duty = $675.15

#[test]
declaration scope Test_ITP2_ProtectedPrincipalAt:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_ProtectedPrincipalAt:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals true
  definition result.mortgage_loan_creation equals true
  definition result.secured_amount equals Present content ($135,000)
  definition result.loan_principal equals $100,000.00
  definition result.annual_interest_amount equals $5,000
  definition result.protected_housing_qualified equals true
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals true
  definition result.housing_price equals $100,000
  definition result.maximum_housing_price equals $100,000
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = true
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = true
  assertion result.exempt_variable_base = $135,000.00
  assertion result.variable_taxable_base = $135,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.15

#[test]
declaration scope Test_ITP2_MaximumPriceAt:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_MaximumPriceAt:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals true
  definition result.mortgage_loan_creation equals true
  definition result.secured_amount equals Present content ($135,000)
  definition result.loan_principal equals $100,000
  definition result.annual_interest_amount equals $5,000
  definition result.protected_housing_qualified equals true
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals true
  definition result.housing_price equals $100,000
  definition result.maximum_housing_price equals $100,000.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = true
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = true
  assertion result.exempt_variable_base = $135,000.00
  assertion result.variable_taxable_base = $135,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.15

#[test]
declaration scope Test_ITP2_ProtectedPrincipalAbove:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_ProtectedPrincipalAbove:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals true
  definition result.mortgage_loan_creation equals true
  definition result.secured_amount equals Present content ($135,000)
  definition result.loan_principal equals $100,000.01
  definition result.annual_interest_amount equals $5,000
  definition result.protected_housing_qualified equals true
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals true
  definition result.housing_price equals $100,000
  definition result.maximum_housing_price equals $100,000
  definition result.certified_exempt_secured_amount equals Present content ($134,999)
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = true
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $134,999.00
  assertion result.variable_taxable_base = $135,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $0.01
  assertion result.notarial_duty = $0.16

#[test]
declaration scope Test_ITP2_MaximumPriceAbove:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_MaximumPriceAbove:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals true
  definition result.mortgage_loan_creation equals true
  definition result.secured_amount equals Present content ($135,000)
  definition result.loan_principal equals $100,000
  definition result.annual_interest_amount equals $5,000
  definition result.protected_housing_qualified equals true
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals true
  definition result.housing_price equals $100,000
  definition result.maximum_housing_price equals $100,000.01
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = true
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = true
  assertion result.exempt_variable_base = $135,000.00
  assertion result.variable_taxable_base = $135,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.15

#[test]
declaration scope Test_ITP2_ProtectedBreakdown:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_ProtectedBreakdown:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals true
  definition result.mortgage_loan_creation equals true
  definition result.secured_amount equals Present content ($135,000)
  definition result.loan_principal equals $120,000
  definition result.annual_interest_amount equals $5,000
  definition result.protected_housing_qualified equals true
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals true
  definition result.housing_price equals $100,000
  definition result.maximum_housing_price equals $100,000
  definition result.certified_exempt_secured_amount equals Present content ($90,000)
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = true
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $90,000.00
  assertion result.variable_taxable_base = $135,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $225.00
  assertion result.notarial_duty = $225.15

#[test]
declaration scope Test_ITP2_MixedPurpose:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_MixedPurpose:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals true
  definition result.mortgage_loan_creation equals true
  definition result.secured_amount equals Present content ($135,000)
  definition result.loan_principal equals $100,000
  definition result.annual_interest_amount equals $5,000
  definition result.protected_housing_qualified equals true
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $100,000
  definition result.maximum_housing_price equals $100,000
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = true
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $135,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $675.00
  assertion result.notarial_duty = $675.15

#[test]
declaration scope Test_ITP2_Cancellation:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_Cancellation:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals true
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = true
  assertion result.exempt_variable_base = $100,000.00
  assertion result.variable_taxable_base = $100,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.15

#[test]
declaration scope Test_ITP2_NovationInterest:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_NovationInterest:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $1,000.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals true
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals true
  definition result.interest_or_term_only equals true
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = true
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = true
  assertion result.exempt_variable_base = $1,000.00
  assertion result.variable_taxable_base = $1,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.15

#[test]
declaration scope Test_ITP2_NovationTerm:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_NovationTerm:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $2,000.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals true
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals true
  definition result.interest_or_term_only equals true
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = true
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = true
  assertion result.exempt_variable_base = $2,000.00
  assertion result.variable_taxable_base = $2,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.15

#[test]
declaration scope Test_ITP2_NovationBoth:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_NovationBoth:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $3,000.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals true
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals true
  definition result.interest_or_term_only equals true
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = true
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = true
  assertion result.exempt_variable_base = $3,000.00
  assertion result.variable_taxable_base = $3,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.15

#[test]
declaration scope Test_ITP2_NovationOther:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_NovationOther:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $4,000.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals true
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals true
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = true
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $4,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $20.00
  assertion result.notarial_duty = $20.15

#[test]
declaration scope Test_ITP2_NovationLenderOutside:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_NovationLenderOutside:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $5,000.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals true
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals true
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = true
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $5,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $25.00
  assertion result.notarial_duty = $25.15

#[test]
declaration scope Test_ITP2_ProtectedZeroBase:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_ProtectedZeroBase:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $0
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals true
  definition result.first_housing_transfer equals true
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = true
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $0.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.15

#[test]
declaration scope Test_ITP2_ExemptCorporateExclusion:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_ExemptCorporateExclusion:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals true
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals true
  definition result.first_housing_transfer equals true
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = false
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $0.00
  assertion result.applicable_rate = 0.0
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.15

#[test]
declaration scope Test_ITP2_MissingDocument:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_MissingDocument:
  definition result.notarial_document equals NoNotarialDocument
  definition result.stamped_units equals 0
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.00
  assertion result.subject_to_variable_duty = false
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $0.00
  assertion result.applicable_rate = 0.0
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.00

#[test]
declaration scope Test_ITP2_ExactFullBreakdown:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_ITP2_ExactFullBreakdown:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals true
  definition result.mortgage_loan_creation equals true
  definition result.secured_amount equals Present content ($135,000)
  definition result.loan_principal equals $120,000
  definition result.annual_interest_amount equals $5,000
  definition result.protected_housing_qualified equals true
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals true
  definition result.housing_price equals $100,000
  definition result.maximum_housing_price equals $100,000
  definition result.certified_exempt_secured_amount equals Present content ($135,000)
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = true
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = true
  assertion result.exempt_variable_base = $135,000.00
  assertion result.variable_taxable_base = $135,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.15
```

## Precondiciones · ADR 079 §1

Cada caso de rechazo se ejecuta por separado con `clerk run -s Reject_…` y debe fallar por aserción.

```catala
declaration scope Reject_ITP2_NegativeDelivery:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdCorporateDuty

scope Reject_ITP2_NegativeDelivery:
  definition result.corporate_transaction equals CapitalReduction
  definition result.delivered_assets_value equals -$0.01
  definition result.contribution_base equals $0

declaration scope Reject_ITP2_NoBreakdown:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Reject_ITP2_NoBreakdown:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals true
  definition result.mortgage_loan_creation equals true
  definition result.secured_amount equals Present content ($135,000)
  definition result.loan_principal equals $120,000
  definition result.annual_interest_amount equals $5,000
  definition result.protected_housing_qualified equals true
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals true
  definition result.housing_price equals $100,000
  definition result.maximum_housing_price equals $100,000
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent

declaration scope Reject_ITP2_ExcessBreakdown:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Reject_ITP2_ExcessBreakdown:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals true
  definition result.mortgage_loan_creation equals true
  definition result.secured_amount equals Present content ($135,000)
  definition result.loan_principal equals $120,000
  definition result.annual_interest_amount equals $5,000
  definition result.protected_housing_qualified equals true
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals true
  definition result.housing_price equals $100,000
  definition result.maximum_housing_price equals $100,000
  definition result.certified_exempt_secured_amount equals Present content ($135,000.01)
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent

declaration scope Reject_ITP2_MissingMortgage:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Reject_ITP2_MissingMortgage:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals true
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent

declaration scope Reject_ITP2_SeparateConventions:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Reject_ITP2_SeparateConventions:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals true
  definition result.mortgage_loan_creation equals true
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals true
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent

declaration scope Reject_ITP2_NegativeStamp:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Reject_ITP2_NegativeStamp:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals -1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent

declaration scope Reject_ITP2_NegativeValue:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Reject_ITP2_NegativeValue:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals -$0.01
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0
  definition result.annual_interest_amount equals $0
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0
  definition result.maximum_housing_price equals $0
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
```
