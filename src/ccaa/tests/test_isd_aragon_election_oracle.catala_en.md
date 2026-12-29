> Using Isd_aragon_election

# W8-AR-01 · ISD 2026 · Aragón · Opción, afinidad y parejas · Oracle

La DA primera exige cuatro años completos de inscripción y excluye la línea recta y los colaterales hasta segundo grado, que llegan clasificados en prohibited_kinship. El art. 133-4 distingue afinidad, pacto de presente y opción estatal supletoria.

## Inscripción, parentesco y constancia civil

```catala
#[test]
declaration scope Test_AragonIsdElectionSameDay_Oracle:
  result scope Isd_aragon_election.AragonIsdElection

scope Test_AragonIsdElectionSameDay_Oracle:
  definition result.accrual_date equals |2026-03-31|
  definition result.registration_date equals Present content |2026-03-31|
  definition result.registration_valid equals true
  definition result.civil_record_compliant equals true
  definition result.prohibited_kinship equals false
  definition result.connecting_spouse_deceased equals true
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

```catala
#[test]
declaration scope Test_AragonIsdElectionOneDayShort_Oracle:
  result scope Isd_aragon_election.AragonIsdElection

scope Test_AragonIsdElectionOneDayShort_Oracle:
  definition result.accrual_date equals |2026-03-31|
  definition result.registration_date equals Present content |2022-04-01|
  definition result.registration_valid equals true
  definition result.civil_record_compliant equals true
  definition result.prohibited_kinship equals false
  definition result.connecting_spouse_deceased equals true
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

```catala
#[test]
declaration scope Test_AragonIsdElectionFourYears_Oracle:
  result scope Isd_aragon_election.AragonIsdElection

scope Test_AragonIsdElectionFourYears_Oracle:
  definition result.accrual_date equals |2026-03-31|
  definition result.registration_date equals Present content |2022-03-31|
  definition result.registration_valid equals true
  definition result.civil_record_compliant equals true
  definition result.prohibited_kinship equals false
  definition result.connecting_spouse_deceased equals true
  definition result.remarried equals false
  definition result.present_succession_agreement equals false
  definition result.regional_choice_in_time equals false
  definition result.subsequent_condition equals false
  definition result.connecting_marriage equals true
  assertion result.equivalent_spouse = true
  assertion result.affinity_preserved = true
  assertion result.donation_benefits = false
  assertion result.state_default = true
```

```catala
#[test]
declaration scope Test_AragonIsdElectionOneDayMore_Oracle:
  result scope Isd_aragon_election.AragonIsdElection

scope Test_AragonIsdElectionOneDayMore_Oracle:
  definition result.accrual_date equals |2026-03-31|
  definition result.registration_date equals Present content |2022-03-30|
  definition result.registration_valid equals true
  definition result.civil_record_compliant equals true
  definition result.prohibited_kinship equals false
  definition result.connecting_spouse_deceased equals true
  definition result.remarried equals false
  definition result.present_succession_agreement equals false
  definition result.regional_choice_in_time equals false
  definition result.subsequent_condition equals false
  definition result.connecting_marriage equals true
  assertion result.equivalent_spouse = true
  assertion result.affinity_preserved = true
  assertion result.donation_benefits = false
  assertion result.state_default = true
```

```catala
#[test]
declaration scope Test_AragonIsdElectionNoRecord_Oracle:
  result scope Isd_aragon_election.AragonIsdElection

scope Test_AragonIsdElectionNoRecord_Oracle:
  definition result.accrual_date equals |2026-03-31|
  definition result.registration_date equals Absent
  definition result.registration_valid equals true
  definition result.civil_record_compliant equals true
  definition result.prohibited_kinship equals false
  definition result.connecting_spouse_deceased equals true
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

```catala
#[test]
declaration scope Test_AragonIsdElectionInvalidRecord_Oracle:
  result scope Isd_aragon_election.AragonIsdElection

scope Test_AragonIsdElectionInvalidRecord_Oracle:
  definition result.accrual_date equals |2026-03-31|
  definition result.registration_date equals Present content |2022-03-31|
  definition result.registration_valid equals false
  definition result.civil_record_compliant equals true
  definition result.prohibited_kinship equals false
  definition result.connecting_spouse_deceased equals true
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

```catala
#[test]
declaration scope Test_AragonIsdElectionMissingCivilEntry_Oracle:
  result scope Isd_aragon_election.AragonIsdElection

scope Test_AragonIsdElectionMissingCivilEntry_Oracle:
  definition result.accrual_date equals |2026-03-31|
  definition result.registration_date equals Present content |2022-03-31|
  definition result.registration_valid equals true
  definition result.civil_record_compliant equals false
  definition result.prohibited_kinship equals false
  definition result.connecting_spouse_deceased equals true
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

```catala
#[test]
declaration scope Test_AragonIsdElectionDirectLine_Oracle:
  result scope Isd_aragon_election.AragonIsdElection

scope Test_AragonIsdElectionDirectLine_Oracle:
  definition result.accrual_date equals |2026-03-31|
  definition result.registration_date equals Present content |2020-03-31|
  definition result.registration_valid equals true
  definition result.civil_record_compliant equals true
  definition result.prohibited_kinship equals true
  definition result.connecting_spouse_deceased equals true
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

```catala
#[test]
declaration scope Test_AragonIsdElectionSecondDegree_Oracle:
  result scope Isd_aragon_election.AragonIsdElection

scope Test_AragonIsdElectionSecondDegree_Oracle:
  definition result.accrual_date equals |2026-03-31|
  definition result.registration_date equals Present content |2022-03-31|
  definition result.registration_valid equals true
  definition result.civil_record_compliant equals true
  definition result.prohibited_kinship equals true
  definition result.connecting_spouse_deceased equals true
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

```catala
#[test]
declaration scope Test_AragonIsdElectionThirdDegree_Oracle:
  result scope Isd_aragon_election.AragonIsdElection

scope Test_AragonIsdElectionThirdDegree_Oracle:
  definition result.accrual_date equals |2026-03-31|
  definition result.registration_date equals Present content |2022-03-31|
  definition result.registration_valid equals true
  definition result.civil_record_compliant equals true
  definition result.prohibited_kinship equals false
  definition result.connecting_spouse_deceased equals true
  definition result.remarried equals false
  definition result.present_succession_agreement equals false
  definition result.regional_choice_in_time equals true
  definition result.subsequent_condition equals false
  definition result.connecting_marriage equals true
  assertion result.equivalent_spouse = true
  assertion result.affinity_preserved = true
  assertion result.donation_benefits = false
  assertion result.state_default = false
```

## Afinidad y elección del régimen

```catala
#[test]
declaration scope Test_AragonIsdElectionRemarriage_Oracle:
  result scope Isd_aragon_election.AragonIsdElection

scope Test_AragonIsdElectionRemarriage_Oracle:
  definition result.accrual_date equals |2026-03-31|
  definition result.registration_date equals Present content |2022-03-31|
  definition result.registration_valid equals true
  definition result.civil_record_compliant equals true
  definition result.prohibited_kinship equals false
  definition result.connecting_spouse_deceased equals true
  definition result.remarried equals true
  definition result.present_succession_agreement equals false
  definition result.regional_choice_in_time equals false
  definition result.subsequent_condition equals false
  definition result.connecting_marriage equals true
  assertion result.equivalent_spouse = true
  assertion result.affinity_preserved = false
  assertion result.donation_benefits = false
  assertion result.state_default = true
```

```catala
#[test]
declaration scope Test_AragonIsdElectionMarriageInForce_Oracle:
  result scope Isd_aragon_election.AragonIsdElection

scope Test_AragonIsdElectionMarriageInForce_Oracle:
  definition result.accrual_date equals |2026-03-31|
  definition result.registration_date equals Present content |2022-03-31|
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
```

```catala
#[test]
declaration scope Test_AragonIsdElectionNoMarriage_Oracle:
  result scope Isd_aragon_election.AragonIsdElection

scope Test_AragonIsdElectionNoMarriage_Oracle:
  definition result.accrual_date equals |2026-03-31|
  definition result.registration_date equals Present content |2022-03-31|
  definition result.registration_valid equals true
  definition result.civil_record_compliant equals true
  definition result.prohibited_kinship equals false
  definition result.connecting_spouse_deceased equals false
  definition result.remarried equals false
  definition result.present_succession_agreement equals false
  definition result.regional_choice_in_time equals false
  definition result.subsequent_condition equals true
  definition result.connecting_marriage equals false
  assertion result.equivalent_spouse = true
  assertion result.affinity_preserved = false
  assertion result.donation_benefits = false
  assertion result.state_default = false
```

```catala
#[test]
declaration scope Test_AragonIsdElectionPresentAgreement_Oracle:
  result scope Isd_aragon_election.AragonIsdElection

scope Test_AragonIsdElectionPresentAgreement_Oracle:
  definition result.accrual_date equals |2026-03-31|
  definition result.registration_date equals Present content |2022-03-31|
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
```
