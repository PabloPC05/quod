> Using Isd_aragon_inheritance_family
> Using Fiscal_types

# W8-AR-11 · ISD 2026 · Aragón · Sucesiones · límite familiar · Oracle

Se comprueban los límites de 500.000 € y 575.000 €, el incremento de 150.000 € por menor y el reparto por línea. El seguro reduce el saldo disponible sin consumir el límite. Las donaciones del mismo causante dentro de cinco años llegan agregadas y las bases bonificadas minoran el resultado en un 65 %.

## Base restante y límites por discapacidad

```catala
#[test]
declaration scope Test_AragonIsdInheritanceFamilyNegative_Oracle:
  result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamilyNegative_Oracle:
  definition result.taxable_base equals -$0.01
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $0.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceFamilyZero_Oracle:
  result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamilyZero_Oracle:
  definition result.taxable_base equals $0.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $0.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceFamilyCent_Oracle:
  result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamilyCent_Oracle:
  definition result.taxable_base equals $0.01
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $0.01
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $0.01
  assertion result.family_reduction_exact = 0.01
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceFamilyBelow_Oracle:
  result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamilyBelow_Oracle:
  definition result.taxable_base equals $499,999.99
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $499,999.99
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $499,999.99
  assertion result.family_reduction_exact = 499999.99
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceFamilyLimit_Oracle:
  result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamilyLimit_Oracle:
  definition result.taxable_base equals $500,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $500,000.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $500,000.00
  assertion result.family_reduction_exact = 500000.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceFamilyAbove_Oracle:
  result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamilyAbove_Oracle:
  definition result.taxable_base equals $500,000.01
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $500,000.01
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $500,000.00
  assertion result.family_reduction_exact = 500000.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceFamilyDisabilityBelow_Oracle:
  result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamilyDisabilityBelow_Oracle:
  definition result.taxable_base equals $574,999.99
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $574,999.99
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $574,999.99
  assertion result.family_reduction_exact = 574999.99
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceFamilyDisabilityLimit_Oracle:
  result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamilyDisabilityLimit_Oracle:
  definition result.taxable_base equals $575,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $575,000.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $575,000.00
  assertion result.family_reduction_exact = 575000.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceFamilyDisabilityAbove_Oracle:
  result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamilyDisabilityAbove_Oracle:
  definition result.taxable_base equals $575,000.01
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $575,000.01
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $575,000.00
  assertion result.family_reduction_exact = 575000.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceFamilyBandBelow33_Oracle:
  result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamilyBandBelow33_Oracle:
  definition result.taxable_base equals $900,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $900,000.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $500,000.00
  assertion result.family_reduction_exact = 500000.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceFamilyBandAt33_Oracle:
  result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamilyBandAt33_Oracle:
  definition result.taxable_base equals $900,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $900,000.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $575,000.00
  assertion result.family_reduction_exact = 575000.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceFamilyBandBelow65_Oracle:
  result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamilyBandBelow65_Oracle:
  definition result.taxable_base equals $800,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $800,000.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $575,000.00
  assertion result.family_reduction_exact = 575000.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceFamilyBandAt65_Oracle:
  result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamilyBandAt65_Oracle:
  definition result.taxable_base equals $800,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $800,000.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $500,000.00
  assertion result.family_reduction_exact = 500000.0
```

## Cónyuge con menores, pareja equiparada e hijo del cónyuge

```catala
#[test]
declaration scope Test_AragonIsdInheritanceFamilyChildIncrementBelow_Oracle:
  result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamilyChildIncrementBelow_Oracle:
  definition result.taxable_base equals $649,999.99
  definition result.spouse equals true
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals false
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 1
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.prior_reductions_excluding_insurance equals 500000.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $149,999.99
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $149,999.99
  assertion result.family_reduction_exact = 149999.99
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceFamilyChildIncrementLimit_Oracle:
  result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamilyChildIncrementLimit_Oracle:
  definition result.taxable_base equals $650,000.00
  definition result.spouse equals true
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals false
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 1
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.prior_reductions_excluding_insurance equals 500000.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $150,000.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $150,000.00
  assertion result.family_reduction_exact = 150000.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceFamilyChildIncrementAbove_Oracle:
  result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamilyChildIncrementAbove_Oracle:
  definition result.taxable_base equals $650,000.01
  definition result.spouse equals true
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals false
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 1
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.prior_reductions_excluding_insurance equals 500000.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $150,000.01
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $150,000.00
  assertion result.family_reduction_exact = 150000.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceFamilyTwoChildren_Oracle:
  result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamilyTwoChildren_Oracle:
  definition result.taxable_base equals $900,000.00
  definition result.spouse equals true
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals false
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 2
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $900,000.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $800,000.00
  assertion result.family_reduction_exact = 800000.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceFamilyEquivalent_Oracle:
  result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamilyEquivalent_Oracle:
  definition result.taxable_base equals $900,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals true
  definition result.direct_relative equals false
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 1
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $900,000.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $650,000.00
  assertion result.family_reduction_exact = 650000.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceFamilyStepchild_Oracle:
  result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamilyStepchild_Oracle:
  definition result.taxable_base equals $900,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals false
  definition result.spouse_child equals true
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $900,000.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $500,000.00
  assertion result.family_reduction_exact = 500000.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceFamilyNoLink_Oracle:
  result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamilyNoLink_Oracle:
  definition result.taxable_base equals $900,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals false
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $900,000.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceFamilyNoElection_Oracle:
  result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamilyNoElection_Oracle:
  definition result.taxable_base equals $900,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $900,000.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals false
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceFamilyStartup_Oracle:
  result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamilyStartup_Oracle:
  definition result.taxable_base equals $900,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $900,000.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals true
  definition result.family_option equals true
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
```

## Acceso, seguro, línea recta y ejecuciones previas

```catala
#[test]
declaration scope Test_AragonIsdInheritanceFamilyJustBelow_Oracle:
  result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamilyJustBelow_Oracle:
  definition result.taxable_base equals $900,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.prior_reductions_excluding_insurance equals 499999.99
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $400,000.01
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $0.01
  assertion result.family_reduction_exact = 0.01
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceFamilyExhausted_Oracle:
  result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamilyExhausted_Oracle:
  definition result.taxable_base equals $900,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.prior_reductions_excluding_insurance equals 500000.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $400,000.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceFamilyOverLimit_Oracle:
  result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamilyOverLimit_Oracle:
  definition result.taxable_base equals $900,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.prior_reductions_excluding_insurance equals 500000.01
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $399,999.99
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceFamilyInsuranceExcluded_Oracle:
  result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamilyInsuranceExcluded_Oracle:
  definition result.taxable_base equals $900,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.prior_reductions_excluding_insurance equals 480000.0
  definition result.life_insurance_reduction equals $50,000.00
  definition result.previous_individual_base equals $370,000.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $20,000.00
  assertion result.family_reduction_exact = 20000.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceFamilyInsuranceBalance_Oracle:
  result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamilyInsuranceBalance_Oracle:
  definition result.taxable_base equals $60,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $50,000.00
  definition result.previous_individual_base equals $10,000.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $10,000.00
  assertion result.family_reduction_exact = 10000.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceFamilyQuarterLine_Oracle:
  result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamilyQuarterLine_Oracle:
  definition result.taxable_base equals $250,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $250,000.00
  definition result.line_base equals $1,000,000.00
  definition result.mixed_generations equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $125,000.00
  assertion result.family_reduction_exact = 125000.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceFamilyEmptyLine_Oracle:
  result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamilyEmptyLine_Oracle:
  definition result.taxable_base equals $0.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $0.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceFamilyZeroDenominator_Oracle:
  result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamilyZeroDenominator_Oracle:
  definition result.taxable_base equals $900,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $900,000.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceFamilyPriorExecutions_Oracle:
  result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamilyPriorExecutions_Oracle:
  definition result.taxable_base equals $900,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $900,000.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $180,000.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $320,000.00
  assertion result.family_reduction_exact = 320000.0
```

## Historial de cinco años y minoración posterior al saldo

```catala
#[test]
declaration scope Test_AragonIsdInheritanceFamilyGiftHistory_Oracle:
  result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamilyGiftHistory_Oracle:
  definition result.taxable_base equals $900,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $900,000.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $130,000.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $370,000.00
  assertion result.family_reduction_exact = 370000.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceFamilyCombinedHistory_Oracle:
  result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamilyCombinedHistory_Oracle:
  definition result.taxable_base equals $900,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $900,000.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $100,000.00
  definition result.prior_bonus_bases equals $40,000.00
  definition result.family_limit_used equals $50,000.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $324,000.00
  assertion result.family_reduction_exact = 324000.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceFamilyAfterBalance_Oracle:
  result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamilyAfterBalance_Oracle:
  definition result.taxable_base equals $100,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $100,000.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $100,000.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $35,000.00
  assertion result.family_reduction_exact = 35000.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceFamilyFloor_Oracle:
  result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamilyFloor_Oracle:
  definition result.taxable_base equals $10,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $10,000.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $20,000.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceFamilyFractional_Oracle:
  result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamilyFractional_Oracle:
  definition result.taxable_base equals $900,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $900,000.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.01
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $499,999.99
  assertion result.family_reduction_exact = 499999.9935
```
