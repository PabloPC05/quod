> Using Bizkaia_social_security_reductions
> Using Fiscal_types

# Tests de frontera — `Bizkaia_social_security_reductions` (W2-BI-13)

Umbrales comprobados: 5.000, 8.000, 4.000, 10.000 y 24.250 euros, cada uno en cero, u−0,01, u y u+0,01. edge_classes: negative_money.

```catala
#[test]
declaration scope Test_BI13_individual_contributions_5000_0_1:
  output unit scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_individual_contributions_5000_0_1:
  definition unit.individual_contributions equals $0.00
  definition unit.employer_contributions equals $0.00
  definition unit.self_employed_employment_system_contributions equals $0.00
  definition unit.spouse_contributions equals $0.00
  definition unit.prior_years_excess_of_letter_a equals $0.00
  definition unit.prior_years_excess_of_letter_c equals $0.00
  definition unit.disability_system_contributions_by_third_parties equals $0.00
  definition unit.disability_system_own_contributions equals $0.00
  assertion unit.social_security_reduction = $0.00

```
```catala
#[test]
declaration scope Test_BI13_individual_contributions_5000_0_2:
  output unit scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_individual_contributions_5000_0_2:
  definition unit.individual_contributions equals $4,999.99
  definition unit.employer_contributions equals $0.00
  definition unit.self_employed_employment_system_contributions equals $0.00
  definition unit.spouse_contributions equals $0.00
  definition unit.prior_years_excess_of_letter_a equals $0.00
  definition unit.prior_years_excess_of_letter_c equals $0.00
  definition unit.disability_system_contributions_by_third_parties equals $0.00
  definition unit.disability_system_own_contributions equals $0.00
  assertion unit.social_security_reduction = $4,999.99

```
```catala
#[test]
declaration scope Test_BI13_individual_contributions_5000_0_3:
  output unit scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_individual_contributions_5000_0_3:
  definition unit.individual_contributions equals $5,000.00
  definition unit.employer_contributions equals $0.00
  definition unit.self_employed_employment_system_contributions equals $0.00
  definition unit.spouse_contributions equals $0.00
  definition unit.prior_years_excess_of_letter_a equals $0.00
  definition unit.prior_years_excess_of_letter_c equals $0.00
  definition unit.disability_system_contributions_by_third_parties equals $0.00
  definition unit.disability_system_own_contributions equals $0.00
  assertion unit.social_security_reduction = $5,000.00

```
```catala
#[test]
declaration scope Test_BI13_individual_contributions_5000_0_4:
  output unit scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_individual_contributions_5000_0_4:
  definition unit.individual_contributions equals $5,000.01
  definition unit.employer_contributions equals $0.00
  definition unit.self_employed_employment_system_contributions equals $0.00
  definition unit.spouse_contributions equals $0.00
  definition unit.prior_years_excess_of_letter_a equals $0.00
  definition unit.prior_years_excess_of_letter_c equals $0.00
  definition unit.disability_system_contributions_by_third_parties equals $0.00
  definition unit.disability_system_own_contributions equals $0.00
  assertion unit.social_security_reduction = $5,000.00

```
```catala
#[test]
declaration scope Test_BI13_employer_contributions_8000_0_1:
  output unit scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_employer_contributions_8000_0_1:
  definition unit.individual_contributions equals $0.00
  definition unit.employer_contributions equals $0.00
  definition unit.self_employed_employment_system_contributions equals $0.00
  definition unit.spouse_contributions equals $0.00
  definition unit.prior_years_excess_of_letter_a equals $0.00
  definition unit.prior_years_excess_of_letter_c equals $0.00
  definition unit.disability_system_contributions_by_third_parties equals $0.00
  definition unit.disability_system_own_contributions equals $0.00
  assertion unit.social_security_reduction = $0.00

```
```catala
#[test]
declaration scope Test_BI13_employer_contributions_8000_0_2:
  output unit scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_employer_contributions_8000_0_2:
  definition unit.individual_contributions equals $0.00
  definition unit.employer_contributions equals $7,999.99
  definition unit.self_employed_employment_system_contributions equals $0.00
  definition unit.spouse_contributions equals $0.00
  definition unit.prior_years_excess_of_letter_a equals $0.00
  definition unit.prior_years_excess_of_letter_c equals $0.00
  definition unit.disability_system_contributions_by_third_parties equals $0.00
  definition unit.disability_system_own_contributions equals $0.00
  assertion unit.social_security_reduction = $7,999.99

```
```catala
#[test]
declaration scope Test_BI13_employer_contributions_8000_0_3:
  output unit scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_employer_contributions_8000_0_3:
  definition unit.individual_contributions equals $0.00
  definition unit.employer_contributions equals $8,000.00
  definition unit.self_employed_employment_system_contributions equals $0.00
  definition unit.spouse_contributions equals $0.00
  definition unit.prior_years_excess_of_letter_a equals $0.00
  definition unit.prior_years_excess_of_letter_c equals $0.00
  definition unit.disability_system_contributions_by_third_parties equals $0.00
  definition unit.disability_system_own_contributions equals $0.00
  assertion unit.social_security_reduction = $8,000.00

```
```catala
#[test]
declaration scope Test_BI13_employer_contributions_8000_0_4:
  output unit scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_employer_contributions_8000_0_4:
  definition unit.individual_contributions equals $0.00
  definition unit.employer_contributions equals $8,000.01
  definition unit.self_employed_employment_system_contributions equals $0.00
  definition unit.spouse_contributions equals $0.00
  definition unit.prior_years_excess_of_letter_a equals $0.00
  definition unit.prior_years_excess_of_letter_c equals $0.00
  definition unit.disability_system_contributions_by_third_parties equals $0.00
  definition unit.disability_system_own_contributions equals $0.00
  assertion unit.social_security_reduction = $8,000.00

```
```catala
#[test]
declaration scope Test_BI13_self_employed_employment_system_contributions_4000_0_1:
  output unit scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_self_employed_employment_system_contributions_4000_0_1:
  definition unit.individual_contributions equals $0.00
  definition unit.employer_contributions equals $0.00
  definition unit.self_employed_employment_system_contributions equals $0.00
  definition unit.spouse_contributions equals $0.00
  definition unit.prior_years_excess_of_letter_a equals $0.00
  definition unit.prior_years_excess_of_letter_c equals $0.00
  definition unit.disability_system_contributions_by_third_parties equals $0.00
  definition unit.disability_system_own_contributions equals $0.00
  assertion unit.social_security_reduction = $0.00

```
```catala
#[test]
declaration scope Test_BI13_self_employed_employment_system_contributions_4000_0_2:
  output unit scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_self_employed_employment_system_contributions_4000_0_2:
  definition unit.individual_contributions equals $0.00
  definition unit.employer_contributions equals $0.00
  definition unit.self_employed_employment_system_contributions equals $3,999.99
  definition unit.spouse_contributions equals $0.00
  definition unit.prior_years_excess_of_letter_a equals $0.00
  definition unit.prior_years_excess_of_letter_c equals $0.00
  definition unit.disability_system_contributions_by_third_parties equals $0.00
  definition unit.disability_system_own_contributions equals $0.00
  assertion unit.social_security_reduction = $3,999.99

```
```catala
#[test]
declaration scope Test_BI13_self_employed_employment_system_contributions_4000_0_3:
  output unit scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_self_employed_employment_system_contributions_4000_0_3:
  definition unit.individual_contributions equals $0.00
  definition unit.employer_contributions equals $0.00
  definition unit.self_employed_employment_system_contributions equals $4,000.00
  definition unit.spouse_contributions equals $0.00
  definition unit.prior_years_excess_of_letter_a equals $0.00
  definition unit.prior_years_excess_of_letter_c equals $0.00
  definition unit.disability_system_contributions_by_third_parties equals $0.00
  definition unit.disability_system_own_contributions equals $0.00
  assertion unit.social_security_reduction = $4,000.00

```
```catala
#[test]
declaration scope Test_BI13_self_employed_employment_system_contributions_4000_0_4:
  output unit scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_self_employed_employment_system_contributions_4000_0_4:
  definition unit.individual_contributions equals $0.00
  definition unit.employer_contributions equals $0.00
  definition unit.self_employed_employment_system_contributions equals $4,000.01
  definition unit.spouse_contributions equals $0.00
  definition unit.prior_years_excess_of_letter_a equals $0.00
  definition unit.prior_years_excess_of_letter_c equals $0.00
  definition unit.disability_system_contributions_by_third_parties equals $0.00
  definition unit.disability_system_own_contributions equals $0.00
  assertion unit.social_security_reduction = $4,000.00

```
```catala
#[test]
declaration scope Test_BI13_individual_contributions_10000_0_1:
  output unit scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_individual_contributions_10000_0_1:
  definition unit.individual_contributions equals $0.00
  definition unit.employer_contributions equals $5,000.00
  definition unit.self_employed_employment_system_contributions equals $0.00
  definition unit.spouse_contributions equals $0.00
  definition unit.prior_years_excess_of_letter_a equals $0.00
  definition unit.prior_years_excess_of_letter_c equals $0.00
  definition unit.disability_system_contributions_by_third_parties equals $0.00
  definition unit.disability_system_own_contributions equals $0.00
  assertion unit.social_security_reduction = $5,000.00

```
```catala
#[test]
declaration scope Test_BI13_individual_contributions_10000_0_2:
  output unit scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_individual_contributions_10000_0_2:
  definition unit.individual_contributions equals $9,999.99
  definition unit.employer_contributions equals $5,000.00
  definition unit.self_employed_employment_system_contributions equals $0.00
  definition unit.spouse_contributions equals $0.00
  definition unit.prior_years_excess_of_letter_a equals $0.00
  definition unit.prior_years_excess_of_letter_c equals $0.00
  definition unit.disability_system_contributions_by_third_parties equals $0.00
  definition unit.disability_system_own_contributions equals $0.00
  assertion unit.social_security_reduction = $10,000.00

```
```catala
#[test]
declaration scope Test_BI13_individual_contributions_10000_0_3:
  output unit scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_individual_contributions_10000_0_3:
  definition unit.individual_contributions equals $10,000.00
  definition unit.employer_contributions equals $5,000.00
  definition unit.self_employed_employment_system_contributions equals $0.00
  definition unit.spouse_contributions equals $0.00
  definition unit.prior_years_excess_of_letter_a equals $0.00
  definition unit.prior_years_excess_of_letter_c equals $0.00
  definition unit.disability_system_contributions_by_third_parties equals $0.00
  definition unit.disability_system_own_contributions equals $0.00
  assertion unit.social_security_reduction = $10,000.00

```
```catala
#[test]
declaration scope Test_BI13_individual_contributions_10000_0_4:
  output unit scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_individual_contributions_10000_0_4:
  definition unit.individual_contributions equals $10,000.01
  definition unit.employer_contributions equals $5,000.00
  definition unit.self_employed_employment_system_contributions equals $0.00
  definition unit.spouse_contributions equals $0.00
  definition unit.prior_years_excess_of_letter_a equals $0.00
  definition unit.prior_years_excess_of_letter_c equals $0.00
  definition unit.disability_system_contributions_by_third_parties equals $0.00
  definition unit.disability_system_own_contributions equals $0.00
  assertion unit.social_security_reduction = $10,000.00

```
```catala
#[test]
declaration scope Test_BI13_disability_system_own_contributions_24250_0_1:
  output unit scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_disability_system_own_contributions_24250_0_1:
  definition unit.individual_contributions equals $0.00
  definition unit.employer_contributions equals $0.00
  definition unit.self_employed_employment_system_contributions equals $0.00
  definition unit.spouse_contributions equals $0.00
  definition unit.prior_years_excess_of_letter_a equals $0.00
  definition unit.prior_years_excess_of_letter_c equals $0.00
  definition unit.disability_system_contributions_by_third_parties equals $0.00
  definition unit.disability_system_own_contributions equals $0.00
  assertion unit.disabled_person_reduction = $0.00

```
```catala
#[test]
declaration scope Test_BI13_disability_system_own_contributions_24250_0_2:
  output unit scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_disability_system_own_contributions_24250_0_2:
  definition unit.individual_contributions equals $0.00
  definition unit.employer_contributions equals $0.00
  definition unit.self_employed_employment_system_contributions equals $0.00
  definition unit.spouse_contributions equals $0.00
  definition unit.prior_years_excess_of_letter_a equals $0.00
  definition unit.prior_years_excess_of_letter_c equals $0.00
  definition unit.disability_system_contributions_by_third_parties equals $0.00
  definition unit.disability_system_own_contributions equals $24,249.99
  assertion unit.disabled_person_reduction = $24,249.99

```
```catala
#[test]
declaration scope Test_BI13_disability_system_own_contributions_24250_0_3:
  output unit scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_disability_system_own_contributions_24250_0_3:
  definition unit.individual_contributions equals $0.00
  definition unit.employer_contributions equals $0.00
  definition unit.self_employed_employment_system_contributions equals $0.00
  definition unit.spouse_contributions equals $0.00
  definition unit.prior_years_excess_of_letter_a equals $0.00
  definition unit.prior_years_excess_of_letter_c equals $0.00
  definition unit.disability_system_contributions_by_third_parties equals $0.00
  definition unit.disability_system_own_contributions equals $24,250.00
  assertion unit.disabled_person_reduction = $24,250.00

```
```catala
#[test]
declaration scope Test_BI13_disability_system_own_contributions_24250_0_4:
  output unit scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_disability_system_own_contributions_24250_0_4:
  definition unit.individual_contributions equals $0.00
  definition unit.employer_contributions equals $0.00
  definition unit.self_employed_employment_system_contributions equals $0.00
  definition unit.spouse_contributions equals $0.00
  definition unit.prior_years_excess_of_letter_a equals $0.00
  definition unit.prior_years_excess_of_letter_c equals $0.00
  definition unit.disability_system_contributions_by_third_parties equals $0.00
  definition unit.disability_system_own_contributions equals $24,250.01
  assertion unit.disabled_person_reduction = $24,250.00

```
```catala
#[test]
declaration scope Test_BI13_Disability_Third_Party_Cap:
  output unit scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_Disability_Third_Party_Cap:
  definition unit.individual_contributions equals $0.00
  definition unit.employer_contributions equals $0.00
  definition unit.self_employed_employment_system_contributions equals $0.00
  definition unit.spouse_contributions equals $0.00
  definition unit.prior_years_excess_of_letter_a equals $0.00
  definition unit.prior_years_excess_of_letter_c equals $0.00
  definition unit.disability_system_own_contributions equals $0.00
  definition unit.disability_system_contributions_by_third_parties equals $9,000.00
  assertion unit.disabled_person_reduction = $8,000.00

```
```catala
#[test]
declaration scope Test_BI13_Joint_Employment_Limit:
  output unit scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_Joint_Employment_Limit:
  definition unit.individual_contributions equals $5,000.00
  definition unit.employer_contributions equals $8,000.00
  definition unit.self_employed_employment_system_contributions equals $4,000.00
  definition unit.spouse_contributions equals $0.00
  definition unit.prior_years_excess_of_letter_a equals $0.00
  definition unit.prior_years_excess_of_letter_c equals $0.00
  definition unit.disability_system_contributions_by_third_parties equals $0.00
  definition unit.disability_system_own_contributions equals $0.00
  assertion unit.social_security_reduction = $10,000.00

```
```catala
#[test]
declaration scope Test_BI13_Prior_Year_Excesses_Respect_Category_Caps:
  output unit scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_Prior_Year_Excesses_Respect_Category_Caps:
  definition unit.individual_contributions equals $4,000.00
  definition unit.employer_contributions equals $0.00
  definition unit.self_employed_employment_system_contributions equals $3,000.00
  definition unit.spouse_contributions equals $0.00
  definition unit.prior_years_excess_of_letter_a equals $2,000.00
  definition unit.prior_years_excess_of_letter_c equals $2,000.00
  definition unit.disability_system_contributions_by_third_parties equals $0.00
  definition unit.disability_system_own_contributions equals $0.00
  assertion unit.social_security_reduction = $9,000.00

```
```catala
#[test]
declaration scope Test_BI13_Negative_Money:
  output unit scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_Negative_Money:
  definition unit.individual_contributions equals -$1.00
  definition unit.employer_contributions equals -$1.00
  definition unit.self_employed_employment_system_contributions equals -$1.00
  definition unit.spouse_contributions equals -$1.00
  definition unit.prior_years_excess_of_letter_a equals -$1.00
  definition unit.prior_years_excess_of_letter_c equals -$1.00
  definition unit.disability_system_contributions_by_third_parties equals -$1.00
  definition unit.disability_system_own_contributions equals -$1.00
  assertion unit.social_security_reduction = $0.00
  assertion unit.disabled_person_reduction = $0.00

```

```catala
#[test]
declaration scope Test_BI13_Disability_Joint_Cap_24250:
  output unit scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_Disability_Joint_Cap_24250:
  # Art. 72.1: el conjunto de las reducciones, incluidas las de la propia persona con
  # discapacidad, no puede exceder de 24.250 euros: 20.000 + 8.000 = 28.000 se queda en 24.250.
  definition unit.individual_contributions equals $0.00
  definition unit.employer_contributions equals $0.00
  definition unit.self_employed_employment_system_contributions equals $0.00
  definition unit.spouse_contributions equals $0.00
  definition unit.prior_years_excess_of_letter_a equals $0.00
  definition unit.prior_years_excess_of_letter_c equals $0.00
  definition unit.disability_system_contributions_by_third_parties equals $8,000.00
  definition unit.disability_system_own_contributions equals $20,000.00
  assertion unit.disabled_person_reduction = $24,250.00
```

```catala
#[test]
declaration scope Test_BI13_Spouse_Outside_Joint_Limit:
  output unit scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_Spouse_Outside_Joint_Limit:
  # Art. 70.3: «con independencia» de los límites del art. 71: 10.000 + 2.400 = 12.400.
  definition unit.individual_contributions equals $5,000.00
  definition unit.employer_contributions equals $8,000.00
  definition unit.self_employed_employment_system_contributions equals $0.00
  definition unit.spouse_contributions equals $2,400.00
  definition unit.prior_years_excess_of_letter_a equals $0.00
  definition unit.prior_years_excess_of_letter_c equals $0.00
  definition unit.disability_system_contributions_by_third_parties equals $0.00
  definition unit.disability_system_own_contributions equals $0.00
  assertion unit.social_security_reduction = $12,400.00
```
