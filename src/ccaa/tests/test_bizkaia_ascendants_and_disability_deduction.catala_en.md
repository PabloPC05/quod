> Using Bizkaia_ascendants_and_disability_deduction
> Using Fiscal_types

# W2-BI-19 — Fronteras art. 81 y 82

```catala
#[test]
declaration scope Test_BI19_Ascendant_Empty_List:
  output result scope Bizkaia_ascendants_and_disability_deduction.BizkaiaAscendantsDeduction
scope Test_BI19_Ascendant_Empty_List:
  definition result.ascendants equals []
  definition result.minimum_wage equals $15,876.00
  definition result.descendants_sharing_the_deduction equals 0
  assertion result.ascendants_deduction = $0.00

#[test]
declaration scope Test_BI19_Ascendant_One_Eligible:
  output result scope Bizkaia_ascendants_and_disability_deduction.BizkaiaAscendantsDeduction
scope Test_BI19_Ascendant_One_Eligible:
  definition result.ascendants equals [Bizkaia_ascendants_and_disability_deduction.BizkaiaAscendant { -- coexists_all_year_or_lives_in_a_residence: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- shares_family_unit_with_high_income: false }]
  definition result.minimum_wage equals $15,876.00
  definition result.descendants_sharing_the_deduction equals 1
  assertion result.ascendants_deduction = $328.00

#[test]
declaration scope Test_BI19_Ascendant_Shared_And_Zero_Divisor:
  output result scope Bizkaia_ascendants_and_disability_deduction.BizkaiaAscendantsDeduction
scope Test_BI19_Ascendant_Shared_And_Zero_Divisor:
  definition result.ascendants equals [Bizkaia_ascendants_and_disability_deduction.BizkaiaAscendant { -- coexists_all_year_or_lives_in_a_residence: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- shares_family_unit_with_high_income: false }]
  definition result.minimum_wage equals $15,876.00
  definition result.descendants_sharing_the_deduction equals 0
  assertion result.ascendants_deduction = $328.00

#[test]
declaration scope Test_BI19_Ascendant_Negative_Divisor:
  output result scope Bizkaia_ascendants_and_disability_deduction.BizkaiaAscendantsDeduction
scope Test_BI19_Ascendant_Negative_Divisor:
  definition result.ascendants equals [Bizkaia_ascendants_and_disability_deduction.BizkaiaAscendant { -- coexists_all_year_or_lives_in_a_residence: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- shares_family_unit_with_high_income: false }]
  definition result.minimum_wage equals $15,876.00
  definition result.descendants_sharing_the_deduction equals -2
  assertion result.ascendants_deduction = $328.00

#[test]
declaration scope Test_BI19_Disability_33_Percent_Lower_Bound:
  output result scope Bizkaia_ascendants_and_disability_deduction.BizkaiaDisabilityOrDependencyDeduction
scope Test_BI19_Disability_33_Percent_Lower_Bound:
  definition result.disabled_relatives equals [Bizkaia_ascendants_and_disability_deduction.BizkaiaDisabledRelative { -- dependency_degree: NoDependency -- disability_level: Between33And65 -- relation: SpouseOrPartner -- coexists_with_taxpayer: true -- income_above_twice_minimum_wage: true -- age: 40 }]
  definition result.minimum_wage equals $15,876.00
  definition result.deduction_applied_by_the_disabled_person equals true
  definition result.taxpayers_sharing_the_deduction equals 1
  assertion result.disability_or_dependency_deduction = $906.00

#[test]
declaration scope Test_BI19_Disability_65_Percent_Inclusive:
  output result scope Bizkaia_ascendants_and_disability_deduction.BizkaiaDisabilityOrDependencyDeduction
scope Test_BI19_Disability_65_Percent_Inclusive:
  definition result.disabled_relatives equals [Bizkaia_ascendants_and_disability_deduction.BizkaiaDisabledRelative { -- dependency_degree: NoDependency -- disability_level: AtLeast65 -- relation: SpouseOrPartner -- coexists_with_taxpayer: true -- income_above_twice_minimum_wage: true -- age: 40 }]
  definition result.minimum_wage equals $15,876.00
  definition result.deduction_applied_by_the_disabled_person equals true
  definition result.taxpayers_sharing_the_deduction equals 1
  assertion result.disability_or_dependency_deduction = $1,294.00

#[test]
declaration scope Test_BI19_Disability_Dependent_Grades:
  output result scope Bizkaia_ascendants_and_disability_deduction.BizkaiaDisabilityOrDependencyDeduction
scope Test_BI19_Disability_Dependent_Grades:
  definition result.disabled_relatives equals [Bizkaia_ascendants_and_disability_deduction.BizkaiaDisabledRelative { -- dependency_degree: ModerateDependency -- disability_level: None -- relation: SpouseOrPartner -- coexists_with_taxpayer: true -- income_above_twice_minimum_wage: true -- age: 40 }; Bizkaia_ascendants_and_disability_deduction.BizkaiaDisabledRelative { -- dependency_degree: SevereDependency -- disability_level: None -- relation: SpouseOrPartner -- coexists_with_taxpayer: true -- income_above_twice_minimum_wage: true -- age: 40 }; Bizkaia_ascendants_and_disability_deduction.BizkaiaDisabledRelative { -- dependency_degree: GreatDependency -- disability_level: None -- relation: SpouseOrPartner -- coexists_with_taxpayer: true -- income_above_twice_minimum_wage: true -- age: 40 }]
  definition result.minimum_wage equals $15,876.00
  definition result.deduction_applied_by_the_disabled_person equals true
  definition result.taxpayers_sharing_the_deduction equals 1
  assertion result.disability_or_dependency_deduction = $4,781.00

#[test]
declaration scope Test_BI19_Disability_Zero_Divisor_And_Option:
  output result scope Bizkaia_ascendants_and_disability_deduction.BizkaiaDisabilityOrDependencyDeduction
scope Test_BI19_Disability_Zero_Divisor_And_Option:
  definition result.disabled_relatives equals [Bizkaia_ascendants_and_disability_deduction.BizkaiaDisabledRelative { -- dependency_degree: NoDependency -- disability_level: Between33And65 -- relation: Descendant -- coexists_with_taxpayer: true -- income_above_twice_minimum_wage: false -- age: 20 }]
  definition result.minimum_wage equals $15,876.00
  definition result.deduction_applied_by_the_disabled_person equals false
  definition result.taxpayers_sharing_the_deduction equals 0
  assertion result.disability_or_dependency_deduction = $906.00
#[test]
declaration scope Test_BI19_Ascendant_Negative_Minimum_Wage:
  output result scope Bizkaia_ascendants_and_disability_deduction.BizkaiaAscendantsDeduction
scope Test_BI19_Ascendant_Negative_Minimum_Wage:
  definition result.ascendants equals [Bizkaia_ascendants_and_disability_deduction.BizkaiaAscendant { -- coexists_all_year_or_lives_in_a_residence: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- shares_family_unit_with_high_income: false }]
  definition result.minimum_wage equals -$1.00
  definition result.descendants_sharing_the_deduction equals 1
  assertion result.ascendants_deduction = $0.00

#[test]
declaration scope Test_BI19_Disability_Empty_List:
  output result scope Bizkaia_ascendants_and_disability_deduction.BizkaiaDisabilityOrDependencyDeduction
scope Test_BI19_Disability_Empty_List:
  definition result.disabled_relatives equals []
  definition result.minimum_wage equals $15,876.00
  definition result.deduction_applied_by_the_disabled_person equals true
  definition result.taxpayers_sharing_the_deduction equals 1
  assertion result.disability_or_dependency_deduction = $0.00

#[test]
declaration scope Test_BI19_Over_65_Cohabiting_Nonrelative:
  output result scope Bizkaia_ascendants_and_disability_deduction.BizkaiaDisabilityOrDependencyDeduction
scope Test_BI19_Over_65_Cohabiting_Nonrelative:
  definition result.disabled_relatives equals [Bizkaia_ascendants_and_disability_deduction.BizkaiaDisabledRelative { -- dependency_degree: NoDependency -- disability_level: Between33And65 -- relation: CohabitingPersonOver65 -- coexists_with_taxpayer: true -- income_above_twice_minimum_wage: false -- age: 65 }]
  definition result.minimum_wage equals $15,876.00
  definition result.deduction_applied_by_the_disabled_person equals true
  definition result.taxpayers_sharing_the_deduction equals 1
  assertion result.disability_or_dependency_deduction = $906.00

```
