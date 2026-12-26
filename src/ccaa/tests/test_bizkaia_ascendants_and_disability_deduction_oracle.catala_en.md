> Using Bizkaia_ascendants_and_disability_deduction
> Using Fiscal_types

# Oracle ciego — W2-BI-19

```catala
#[test]
declaration scope Test_W2BI19_Ascendientes_CeroRepartidores:
  output result scope Bizkaia_ascendants_and_disability_deduction.BizkaiaAscendantsDeduction

scope Test_W2BI19_Ascendientes_CeroRepartidores:
  definition result.minimum_wage equals $1,000.00
  definition result.descendants_sharing_the_deduction equals 0
  definition result.ascendants equals [Bizkaia_ascendants_and_disability_deduction.BizkaiaAscendant { -- coexists_all_year_or_lives_in_a_residence: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- shares_family_unit_with_high_income: false }]
  assertion result.ascendants_deduction = $0.00

#[test]
declaration scope Test_W2BI19_Discapacidad_CeroRepartidores:
  output result scope Bizkaia_ascendants_and_disability_deduction.BizkaiaDisabilityOrDependencyDeduction

scope Test_W2BI19_Discapacidad_CeroRepartidores:
  definition result.minimum_wage equals $1,000.00
  definition result.deduction_applied_by_the_disabled_person equals false
  definition result.taxpayers_sharing_the_deduction equals 0
  definition result.disabled_relatives equals [Bizkaia_ascendants_and_disability_deduction.BizkaiaDisabledRelative { -- dependency_degree: NoDependency -- disability_level: AtLeast65 -- relation: SpouseOrPartner -- coexists_with_taxpayer: true -- income_above_twice_minimum_wage: false -- age: 40 }]
  assertion result.disability_or_dependency_deduction = $0.00

```

Esperados calculados a mano desde los arts. 81 y 82 fijados en `sources/ccaa/2026/bizkaia/NF-13-2013.md`. El art. 81 establece 328 euros por ascendiente elegible, prorrateado a partes iguales; el art. 82 fija los cuatro importes por grado.

```catala
#[test]
declaration scope Test_W2BI19_Ascendientes_UnDescendiente:
  output result scope Bizkaia_ascendants_and_disability_deduction.BizkaiaAscendantsDeduction

scope Test_W2BI19_Ascendientes_UnDescendiente:
  definition result.minimum_wage equals $1,000.00
  definition result.descendants_sharing_the_deduction equals 1
  definition result.ascendants equals [Bizkaia_ascendants_and_disability_deduction.BizkaiaAscendant { -- coexists_all_year_or_lives_in_a_residence: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- shares_family_unit_with_high_income: false }]
  assertion result.ascendants_deduction = $328.00

#[test]
declaration scope Test_W2BI19_Ascendientes_DosDescendientes:
  output result scope Bizkaia_ascendants_and_disability_deduction.BizkaiaAscendantsDeduction

scope Test_W2BI19_Ascendientes_DosDescendientes:
  definition result.minimum_wage equals $1,000.00
  definition result.descendants_sharing_the_deduction equals 2
  definition result.ascendants equals [Bizkaia_ascendants_and_disability_deduction.BizkaiaAscendant { -- coexists_all_year_or_lives_in_a_residence: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- shares_family_unit_with_high_income: false }]
  assertion result.ascendants_deduction = $164.00

#[test]
declaration scope Test_W2BI19_Ascendientes_TresDescendientes:
  output result scope Bizkaia_ascendants_and_disability_deduction.BizkaiaAscendantsDeduction

scope Test_W2BI19_Ascendientes_TresDescendientes:
  definition result.minimum_wage equals $1,000.00
  definition result.descendants_sharing_the_deduction equals 3
  definition result.ascendants equals [Bizkaia_ascendants_and_disability_deduction.BizkaiaAscendant { -- coexists_all_year_or_lives_in_a_residence: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- shares_family_unit_with_high_income: false }]
  assertion result.ascendants_deduction = $109.33

#[test]
declaration scope Test_W2BI19_AscendientesListaVacia:
  output result scope Bizkaia_ascendants_and_disability_deduction.BizkaiaAscendantsDeduction

scope Test_W2BI19_AscendientesListaVacia:
  definition result.minimum_wage equals $1,000.00
  definition result.descendants_sharing_the_deduction equals 1
  definition result.ascendants equals []
  assertion result.ascendants_deduction = $0.00

#[test]
declaration scope Test_W2BI19_Discapacidad_33a65:
  output result scope Bizkaia_ascendants_and_disability_deduction.BizkaiaDisabilityOrDependencyDeduction

scope Test_W2BI19_Discapacidad_33a65:
  definition result.minimum_wage equals $1,000.00
  definition result.deduction_applied_by_the_disabled_person equals true
  definition result.taxpayers_sharing_the_deduction equals 1
  definition result.disabled_relatives equals [Bizkaia_ascendants_and_disability_deduction.BizkaiaDisabledRelative { -- dependency_degree: NoDependency -- disability_level: Between33And65 -- relation: SpouseOrPartner -- coexists_with_taxpayer: true -- income_above_twice_minimum_wage: false -- age: 40 }]
  assertion result.disability_or_dependency_deduction = $906.00

#[test]
declaration scope Test_W2BI19_Discapacidad_65plus:
  output result scope Bizkaia_ascendants_and_disability_deduction.BizkaiaDisabilityOrDependencyDeduction

scope Test_W2BI19_Discapacidad_65plus:
  definition result.minimum_wage equals $1,000.00
  definition result.deduction_applied_by_the_disabled_person equals true
  definition result.taxpayers_sharing_the_deduction equals 1
  definition result.disabled_relatives equals [Bizkaia_ascendants_and_disability_deduction.BizkaiaDisabledRelative { -- dependency_degree: NoDependency -- disability_level: AtLeast65 -- relation: SpouseOrPartner -- coexists_with_taxpayer: true -- income_above_twice_minimum_wage: false -- age: 40 }]
  assertion result.disability_or_dependency_deduction = $1,294.00

#[test]
declaration scope Test_W2BI19_Discapacidad_Moderada:
  output result scope Bizkaia_ascendants_and_disability_deduction.BizkaiaDisabilityOrDependencyDeduction

scope Test_W2BI19_Discapacidad_Moderada:
  definition result.minimum_wage equals $1,000.00
  definition result.deduction_applied_by_the_disabled_person equals true
  definition result.taxpayers_sharing_the_deduction equals 1
  definition result.disabled_relatives equals [Bizkaia_ascendants_and_disability_deduction.BizkaiaDisabledRelative { -- dependency_degree: ModerateDependency -- disability_level: None -- relation: SpouseOrPartner -- coexists_with_taxpayer: true -- income_above_twice_minimum_wage: false -- age: 40 }]
  assertion result.disability_or_dependency_deduction = $1,294.00

#[test]
declaration scope Test_W2BI19_Discapacidad_Severa:
  output result scope Bizkaia_ascendants_and_disability_deduction.BizkaiaDisabilityOrDependencyDeduction

scope Test_W2BI19_Discapacidad_Severa:
  definition result.minimum_wage equals $1,000.00
  definition result.deduction_applied_by_the_disabled_person equals true
  definition result.taxpayers_sharing_the_deduction equals 1
  definition result.disabled_relatives equals [Bizkaia_ascendants_and_disability_deduction.BizkaiaDisabledRelative { -- dependency_degree: SevereDependency -- disability_level: None -- relation: SpouseOrPartner -- coexists_with_taxpayer: true -- income_above_twice_minimum_wage: false -- age: 40 }]
  assertion result.disability_or_dependency_deduction = $1,552.00

#[test]
declaration scope Test_W2BI19_Discapacidad_Gran:
  output result scope Bizkaia_ascendants_and_disability_deduction.BizkaiaDisabilityOrDependencyDeduction

scope Test_W2BI19_Discapacidad_Gran:
  definition result.minimum_wage equals $1,000.00
  definition result.deduction_applied_by_the_disabled_person equals true
  definition result.taxpayers_sharing_the_deduction equals 1
  definition result.disabled_relatives equals [Bizkaia_ascendants_and_disability_deduction.BizkaiaDisabledRelative { -- dependency_degree: GreatDependency -- disability_level: None -- relation: SpouseOrPartner -- coexists_with_taxpayer: true -- income_above_twice_minimum_wage: false -- age: 40 }]
  assertion result.disability_or_dependency_deduction = $1,935.00

#[test]
declaration scope Test_W2BI19_DiscapacidadListaVacia:
  output result scope Bizkaia_ascendants_and_disability_deduction.BizkaiaDisabilityOrDependencyDeduction

scope Test_W2BI19_DiscapacidadListaVacia:
  definition result.minimum_wage equals $1,000.00
  definition result.deduction_applied_by_the_disabled_person equals true
  definition result.taxpayers_sharing_the_deduction equals 1
  definition result.disabled_relatives equals []
  assertion result.disability_or_dependency_deduction = $0.00
```
