> Using Isd_aragon_election

# W8-AR-01 · Coder · ADR 084

```catala
#[test]
declaration scope Test_AragonIsdElection_NoRegistration:
  output result scope Isd_aragon_election.AragonIsdElection

scope Test_AragonIsdElection_NoRegistration:
  definition result.accrual_date equals |2026-01-31|
  definition result.registration_date equals Absent
  definition result.registration_valid equals true
  definition result.civil_record_compliant equals true
  definition result.prohibited_kinship equals false
  definition result.connecting_spouse_deceased equals false
  definition result.remarried equals false
  definition result.present_succession_agreement equals false
  definition result.regional_choice_in_time equals false
  definition result.subsequent_condition equals false
  definition result.connecting_marriage equals true
  assertion result.equivalent_spouse = false
  assertion result.affinity_preserved = true
  assertion result.donation_benefits = false
  assertion result.state_default = true

#[test]
declaration scope Test_AragonIsdElection_SameDate:
  output result scope Isd_aragon_election.AragonIsdElection

scope Test_AragonIsdElection_SameDate:
  definition result.accrual_date equals |2026-01-31|
  definition result.registration_date equals Present content (|2026-01-31|)
  definition result.registration_valid equals true
  definition result.civil_record_compliant equals true
  definition result.prohibited_kinship equals false
  definition result.connecting_spouse_deceased equals false
  definition result.remarried equals false
  definition result.present_succession_agreement equals false
  definition result.regional_choice_in_time equals false
  definition result.subsequent_condition equals false
  definition result.connecting_marriage equals true
  assertion result.equivalent_spouse = false
  assertion result.affinity_preserved = true
  assertion result.donation_benefits = false
  assertion result.state_default = true

#[test]
declaration scope Test_AragonIsdElection_FourYearsBelow:
  output result scope Isd_aragon_election.AragonIsdElection

scope Test_AragonIsdElection_FourYearsBelow:
  definition result.accrual_date equals |2026-01-31|
  definition result.registration_date equals Present content (|2022-02-01|)
  definition result.registration_valid equals true
  definition result.civil_record_compliant equals true
  definition result.prohibited_kinship equals false
  definition result.connecting_spouse_deceased equals false
  definition result.remarried equals false
  definition result.present_succession_agreement equals false
  definition result.regional_choice_in_time equals false
  definition result.subsequent_condition equals false
  definition result.connecting_marriage equals true
  assertion result.equivalent_spouse = false
  assertion result.affinity_preserved = true
  assertion result.donation_benefits = false
  assertion result.state_default = true

#[test]
declaration scope Test_AragonIsdElection_FourYearsAt:
  output result scope Isd_aragon_election.AragonIsdElection

scope Test_AragonIsdElection_FourYearsAt:
  definition result.accrual_date equals |2026-01-31|
  definition result.registration_date equals Present content (|2022-01-31|)
  definition result.registration_valid equals true
  definition result.civil_record_compliant equals true
  definition result.prohibited_kinship equals false
  definition result.connecting_spouse_deceased equals false
  definition result.remarried equals false
  definition result.present_succession_agreement equals false
  definition result.regional_choice_in_time equals false
  definition result.subsequent_condition equals false
  definition result.connecting_marriage equals true
  assertion result.equivalent_spouse = true
  assertion result.affinity_preserved = true
  assertion result.donation_benefits = false
  assertion result.state_default = true

#[test]
declaration scope Test_AragonIsdElection_FourYearsAbove:
  output result scope Isd_aragon_election.AragonIsdElection

scope Test_AragonIsdElection_FourYearsAbove:
  definition result.accrual_date equals |2026-01-31|
  definition result.registration_date equals Present content (|2022-01-30|)
  definition result.registration_valid equals true
  definition result.civil_record_compliant equals true
  definition result.prohibited_kinship equals false
  definition result.connecting_spouse_deceased equals false
  definition result.remarried equals false
  definition result.present_succession_agreement equals false
  definition result.regional_choice_in_time equals false
  definition result.subsequent_condition equals false
  definition result.connecting_marriage equals true
  assertion result.equivalent_spouse = true
  assertion result.affinity_preserved = true
  assertion result.donation_benefits = false
  assertion result.state_default = true

#[test]
declaration scope Test_AragonIsdElection_Collateral0:
  output result scope Isd_aragon_election.AragonIsdElection

scope Test_AragonIsdElection_Collateral0:
  definition result.accrual_date equals |2026-01-31|
  definition result.registration_date equals Present content (|2022-01-31|)
  definition result.registration_valid equals true
  definition result.civil_record_compliant equals true
  definition result.prohibited_kinship equals true
  definition result.connecting_spouse_deceased equals false
  definition result.remarried equals false
  definition result.present_succession_agreement equals false
  definition result.regional_choice_in_time equals false
  definition result.subsequent_condition equals false
  definition result.connecting_marriage equals true
  assertion result.equivalent_spouse = false
  assertion result.affinity_preserved = true
  assertion result.donation_benefits = false
  assertion result.state_default = true

#[test]
declaration scope Test_AragonIsdElection_Collateral1:
  output result scope Isd_aragon_election.AragonIsdElection

scope Test_AragonIsdElection_Collateral1:
  definition result.accrual_date equals |2026-01-31|
  definition result.registration_date equals Present content (|2022-01-31|)
  definition result.registration_valid equals true
  definition result.civil_record_compliant equals true
  definition result.prohibited_kinship equals true
  definition result.connecting_spouse_deceased equals false
  definition result.remarried equals false
  definition result.present_succession_agreement equals false
  definition result.regional_choice_in_time equals false
  definition result.subsequent_condition equals false
  definition result.connecting_marriage equals true
  assertion result.equivalent_spouse = false
  assertion result.affinity_preserved = true
  assertion result.donation_benefits = false
  assertion result.state_default = true

#[test]
declaration scope Test_AragonIsdElection_Collateral2:
  output result scope Isd_aragon_election.AragonIsdElection

scope Test_AragonIsdElection_Collateral2:
  definition result.accrual_date equals |2026-01-31|
  definition result.registration_date equals Present content (|2022-01-31|)
  definition result.registration_valid equals true
  definition result.civil_record_compliant equals true
  definition result.prohibited_kinship equals true
  definition result.connecting_spouse_deceased equals false
  definition result.remarried equals false
  definition result.present_succession_agreement equals false
  definition result.regional_choice_in_time equals false
  definition result.subsequent_condition equals false
  definition result.connecting_marriage equals true
  assertion result.equivalent_spouse = false
  assertion result.affinity_preserved = true
  assertion result.donation_benefits = false
  assertion result.state_default = true

#[test]
declaration scope Test_AragonIsdElection_Collateral3:
  output result scope Isd_aragon_election.AragonIsdElection

scope Test_AragonIsdElection_Collateral3:
  definition result.accrual_date equals |2026-01-31|
  definition result.registration_date equals Present content (|2022-01-31|)
  definition result.registration_valid equals true
  definition result.civil_record_compliant equals true
  definition result.prohibited_kinship equals false
  definition result.connecting_spouse_deceased equals false
  definition result.remarried equals false
  definition result.present_succession_agreement equals false
  definition result.regional_choice_in_time equals false
  definition result.subsequent_condition equals false
  definition result.connecting_marriage equals true
  assertion result.equivalent_spouse = true
  assertion result.affinity_preserved = true
  assertion result.donation_benefits = false
  assertion result.state_default = true

#[test]
declaration scope Test_AragonIsdElection_Widowed:
  output result scope Isd_aragon_election.AragonIsdElection

scope Test_AragonIsdElection_Widowed:
  definition result.accrual_date equals |2026-01-31|
  definition result.registration_date equals Present content (|2022-01-31|)
  definition result.registration_valid equals true
  definition result.civil_record_compliant equals true
  definition result.prohibited_kinship equals false
  definition result.connecting_spouse_deceased equals true
  definition result.remarried equals false
  definition result.present_succession_agreement equals true
  definition result.regional_choice_in_time equals true
  definition result.subsequent_condition equals false
  definition result.connecting_marriage equals true
  assertion result.equivalent_spouse = true
  assertion result.affinity_preserved = true
  assertion result.donation_benefits = true
  assertion result.state_default = false

#[test]
declaration scope Test_AragonIsdElection_Remarriage:
  output result scope Isd_aragon_election.AragonIsdElection

scope Test_AragonIsdElection_Remarriage:
  definition result.accrual_date equals |2026-01-31|
  definition result.registration_date equals Present content (|2022-01-31|)
  definition result.registration_valid equals true
  definition result.civil_record_compliant equals true
  definition result.prohibited_kinship equals false
  definition result.connecting_spouse_deceased equals true
  definition result.remarried equals true
  definition result.present_succession_agreement equals false
  definition result.regional_choice_in_time equals false
  definition result.subsequent_condition equals true
  definition result.connecting_marriage equals true
  assertion result.equivalent_spouse = true
  assertion result.affinity_preserved = false
  assertion result.donation_benefits = false
  assertion result.state_default = false

#[test]
declaration scope Test_AragonIsdElection_MissingCivilRecord:
  output result scope Isd_aragon_election.AragonIsdElection

scope Test_AragonIsdElection_MissingCivilRecord:
  definition result.accrual_date equals |2026-01-31|
  definition result.registration_date equals Present content (|2022-01-31|)
  definition result.registration_valid equals true
  definition result.civil_record_compliant equals false
  definition result.prohibited_kinship equals false
  definition result.connecting_spouse_deceased equals false
  definition result.remarried equals false
  definition result.present_succession_agreement equals false
  definition result.regional_choice_in_time equals false
  definition result.subsequent_condition equals false
  definition result.connecting_marriage equals false
  assertion result.equivalent_spouse = false
  assertion result.affinity_preserved = false
  assertion result.donation_benefits = false
  assertion result.state_default = true

#[test]
declaration scope Test_AragonIsdElection_InvalidRegistration:
  output result scope Isd_aragon_election.AragonIsdElection

scope Test_AragonIsdElection_InvalidRegistration:
  definition result.accrual_date equals |2026-01-31|
  definition result.registration_date equals Present content (|2022-01-31|)
  definition result.registration_valid equals false
  definition result.civil_record_compliant equals true
  definition result.prohibited_kinship equals false
  definition result.connecting_spouse_deceased equals false
  definition result.remarried equals false
  definition result.present_succession_agreement equals false
  definition result.regional_choice_in_time equals false
  definition result.subsequent_condition equals false
  definition result.connecting_marriage equals true
  assertion result.equivalent_spouse = false
  assertion result.affinity_preserved = true
  assertion result.donation_benefits = false
  assertion result.state_default = true
```
