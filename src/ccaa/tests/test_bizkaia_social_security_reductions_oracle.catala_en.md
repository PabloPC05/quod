> Using Bizkaia_social_security_reductions

# Blind Oracle — W2-BI-13 (arts. 70, 71 y 72 NF 13/2013)

Valores calculados manualmente desde `sources/ccaa/2026/bizkaia/NF-13-2013.md`.
La reducción ordinaria aplica los límites de 5.000, 8.000 y 4.000 euros y el máximo conjunto de 10.000 euros con preferencia de empleo (art. 71.1 y 71.4). En discapacidad, primero reduce la aportación propia y el conjunto no supera 24.250 euros (art. 72.1).

```catala
#[test]
declaration scope Test_Bizkaia_W2BI13_Individual_Zero:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction
scope Test_Bizkaia_W2BI13_Individual_Zero:
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess_of_letter_a equals $0.00
  definition result.prior_years_excess_of_letter_c equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI13_Individual_4999_99:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction
scope Test_Bizkaia_W2BI13_Individual_4999_99:
  definition result.individual_contributions equals $4,999.99
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess_of_letter_a equals $0.00
  definition result.prior_years_excess_of_letter_c equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $4,999.99
  assertion result.disabled_person_reduction = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI13_Individual_5000_00:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction
scope Test_Bizkaia_W2BI13_Individual_5000_00:
  definition result.individual_contributions equals $5,000.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess_of_letter_a equals $0.00
  definition result.prior_years_excess_of_letter_c equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $5,000.00
  assertion result.disabled_person_reduction = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI13_Individual_5000_01:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction
scope Test_Bizkaia_W2BI13_Individual_5000_01:
  definition result.individual_contributions equals $5,000.01
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess_of_letter_a equals $0.00
  definition result.prior_years_excess_of_letter_c equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $5,000.00
  assertion result.disabled_person_reduction = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI13_Employer_7999_99:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction
scope Test_Bizkaia_W2BI13_Employer_7999_99:
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $7,999.99
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess_of_letter_a equals $0.00
  definition result.prior_years_excess_of_letter_c equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $7,999.99
  assertion result.disabled_person_reduction = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI13_Employer_8000_00:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction
scope Test_Bizkaia_W2BI13_Employer_8000_00:
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $8,000.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess_of_letter_a equals $0.00
  definition result.prior_years_excess_of_letter_c equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $8,000.00
  assertion result.disabled_person_reduction = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI13_Employer_8000_01:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction
scope Test_Bizkaia_W2BI13_Employer_8000_01:
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $8,000.01
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess_of_letter_a equals $0.00
  definition result.prior_years_excess_of_letter_c equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $8,000.00
  assertion result.disabled_person_reduction = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI13_Self_Employed_3999_99:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction
scope Test_Bizkaia_W2BI13_Self_Employed_3999_99:
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $3,999.99
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess_of_letter_a equals $0.00
  definition result.prior_years_excess_of_letter_c equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $3,999.99
  assertion result.disabled_person_reduction = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI13_Self_Employed_4000_00:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction
scope Test_Bizkaia_W2BI13_Self_Employed_4000_00:
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $4,000.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess_of_letter_a equals $0.00
  definition result.prior_years_excess_of_letter_c equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $4,000.00
  assertion result.disabled_person_reduction = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI13_Self_Employed_4000_01:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction
scope Test_Bizkaia_W2BI13_Self_Employed_4000_01:
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $4,000.01
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess_of_letter_a equals $0.00
  definition result.prior_years_excess_of_letter_c equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $4,000.00
  assertion result.disabled_person_reduction = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI13_Joint_9999_99:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction
scope Test_Bizkaia_W2BI13_Joint_9999_99:
  definition result.individual_contributions equals $3,999.99
  definition result.employer_contributions equals $6,000.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess_of_letter_a equals $0.00
  definition result.prior_years_excess_of_letter_c equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $9,999.99
  assertion result.disabled_person_reduction = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI13_Joint_10000_00:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction
scope Test_Bizkaia_W2BI13_Joint_10000_00:
  definition result.individual_contributions equals $4,000.00
  definition result.employer_contributions equals $6,000.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess_of_letter_a equals $0.00
  definition result.prior_years_excess_of_letter_c equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $10,000.00
  assertion result.disabled_person_reduction = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI13_Joint_10000_01:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction
scope Test_Bizkaia_W2BI13_Joint_10000_01:
  definition result.individual_contributions equals $4,000.01
  definition result.employer_contributions equals $6,000.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess_of_letter_a equals $0.00
  definition result.prior_years_excess_of_letter_c equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $10,000.00
  assertion result.disabled_person_reduction = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI13_Disability_24249_99:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction
scope Test_Bizkaia_W2BI13_Disability_24249_99:
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess_of_letter_a equals $0.00
  definition result.prior_years_excess_of_letter_c equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $24,249.99
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $24,249.99

#[test]
declaration scope Test_Bizkaia_W2BI13_Disability_24250_00:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction
scope Test_Bizkaia_W2BI13_Disability_24250_00:
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess_of_letter_a equals $0.00
  definition result.prior_years_excess_of_letter_c equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $24,250.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $24,250.00

#[test]
declaration scope Test_Bizkaia_W2BI13_Disability_24250_01:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction
scope Test_Bizkaia_W2BI13_Disability_24250_01:
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess_of_letter_a equals $0.00
  definition result.prior_years_excess_of_letter_c equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $24,250.01
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $24,250.00

#[test]
declaration scope Test_Bizkaia_W2BI13_Negative_Money:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction
scope Test_Bizkaia_W2BI13_Negative_Money:
  definition result.individual_contributions equals -$1.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess_of_letter_a equals $0.00
  definition result.prior_years_excess_of_letter_c equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $0.00
```
