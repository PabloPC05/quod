> Using Isd_aragon_inheritance_personal
> Using Fiscal_types

# W8-AR-05 · ISD 2026 · Aragón · Sucesiones · hijos, discapacidad y víctimas · Oracle

Se aísla cada reducción del 100 % para verificar el tope de tres millones del hijo menor, el grado acreditado desde el 65 % y la doble exigencia de vínculo y causa reconocida. La discapacidad llega por bandas.

## Hijo menor de dieciocho años

```catala
#[test]
declaration scope Test_AragonIsdInheritancePersonalNegative_Oracle:
  result scope Isd_aragon_inheritance_personal.AragonIsdInheritancePersonal

scope Test_AragonIsdInheritancePersonalNegative_Oracle:
  definition result.taxable_base equals -$0.01
  definition result.completed_age equals 17
  definition result.child equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse_or_direct_relative equals true
  definition result.recognized_fatal_violence_or_terrorism equals false
  assertion result.minor_reduction = $0.00
  assertion result.minor_reduction_exact = 0.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.victim_reduction = $0.00
  assertion result.victim_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritancePersonalZero_Oracle:
  result scope Isd_aragon_inheritance_personal.AragonIsdInheritancePersonal

scope Test_AragonIsdInheritancePersonalZero_Oracle:
  definition result.taxable_base equals $0.00
  definition result.completed_age equals 17
  definition result.child equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse_or_direct_relative equals true
  definition result.recognized_fatal_violence_or_terrorism equals false
  assertion result.minor_reduction = $0.00
  assertion result.minor_reduction_exact = 0.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.victim_reduction = $0.00
  assertion result.victim_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritancePersonalCent_Oracle:
  result scope Isd_aragon_inheritance_personal.AragonIsdInheritancePersonal

scope Test_AragonIsdInheritancePersonalCent_Oracle:
  definition result.taxable_base equals $0.01
  definition result.completed_age equals 17
  definition result.child equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse_or_direct_relative equals true
  definition result.recognized_fatal_violence_or_terrorism equals false
  assertion result.minor_reduction = $0.01
  assertion result.minor_reduction_exact = 0.01
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.victim_reduction = $0.00
  assertion result.victim_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritancePersonalBelow_Oracle:
  result scope Isd_aragon_inheritance_personal.AragonIsdInheritancePersonal

scope Test_AragonIsdInheritancePersonalBelow_Oracle:
  definition result.taxable_base equals $2,999,999.99
  definition result.completed_age equals 17
  definition result.child equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse_or_direct_relative equals true
  definition result.recognized_fatal_violence_or_terrorism equals false
  assertion result.minor_reduction = $2,999,999.99
  assertion result.minor_reduction_exact = 2999999.99
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.victim_reduction = $0.00
  assertion result.victim_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritancePersonalLimit_Oracle:
  result scope Isd_aragon_inheritance_personal.AragonIsdInheritancePersonal

scope Test_AragonIsdInheritancePersonalLimit_Oracle:
  definition result.taxable_base equals $3,000,000.00
  definition result.completed_age equals 17
  definition result.child equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse_or_direct_relative equals true
  definition result.recognized_fatal_violence_or_terrorism equals false
  assertion result.minor_reduction = $3,000,000.00
  assertion result.minor_reduction_exact = 3000000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.victim_reduction = $0.00
  assertion result.victim_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritancePersonalAbove_Oracle:
  result scope Isd_aragon_inheritance_personal.AragonIsdInheritancePersonal

scope Test_AragonIsdInheritancePersonalAbove_Oracle:
  definition result.taxable_base equals $3,000,000.01
  definition result.completed_age equals 17
  definition result.child equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse_or_direct_relative equals true
  definition result.recognized_fatal_violence_or_terrorism equals false
  assertion result.minor_reduction = $3,000,000.00
  assertion result.minor_reduction_exact = 3000000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.victim_reduction = $0.00
  assertion result.victim_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritancePersonalAge0_Oracle:
  result scope Isd_aragon_inheritance_personal.AragonIsdInheritancePersonal

scope Test_AragonIsdInheritancePersonalAge0_Oracle:
  definition result.taxable_base equals $100.00
  definition result.completed_age equals 0
  definition result.child equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse_or_direct_relative equals true
  definition result.recognized_fatal_violence_or_terrorism equals false
  assertion result.minor_reduction = $100.00
  assertion result.minor_reduction_exact = 100.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.victim_reduction = $0.00
  assertion result.victim_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritancePersonalAge17_Oracle:
  result scope Isd_aragon_inheritance_personal.AragonIsdInheritancePersonal

scope Test_AragonIsdInheritancePersonalAge17_Oracle:
  definition result.taxable_base equals $100.00
  definition result.completed_age equals 17
  definition result.child equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse_or_direct_relative equals true
  definition result.recognized_fatal_violence_or_terrorism equals false
  assertion result.minor_reduction = $100.00
  assertion result.minor_reduction_exact = 100.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.victim_reduction = $0.00
  assertion result.victim_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritancePersonalAge18_Oracle:
  result scope Isd_aragon_inheritance_personal.AragonIsdInheritancePersonal

scope Test_AragonIsdInheritancePersonalAge18_Oracle:
  definition result.taxable_base equals $100.00
  definition result.completed_age equals 18
  definition result.child equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse_or_direct_relative equals true
  definition result.recognized_fatal_violence_or_terrorism equals false
  assertion result.minor_reduction = $0.00
  assertion result.minor_reduction_exact = 0.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.victim_reduction = $0.00
  assertion result.victim_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritancePersonalAge19_Oracle:
  result scope Isd_aragon_inheritance_personal.AragonIsdInheritancePersonal

scope Test_AragonIsdInheritancePersonalAge19_Oracle:
  definition result.taxable_base equals $100.00
  definition result.completed_age equals 19
  definition result.child equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse_or_direct_relative equals true
  definition result.recognized_fatal_violence_or_terrorism equals false
  assertion result.minor_reduction = $0.00
  assertion result.minor_reduction_exact = 0.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.victim_reduction = $0.00
  assertion result.victim_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritancePersonalNotChild_Oracle:
  result scope Isd_aragon_inheritance_personal.AragonIsdInheritancePersonal

scope Test_AragonIsdInheritancePersonalNotChild_Oracle:
  definition result.taxable_base equals $3,000,000.01
  definition result.completed_age equals 17
  definition result.child equals false
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse_or_direct_relative equals true
  definition result.recognized_fatal_violence_or_terrorism equals false
  assertion result.minor_reduction = $0.00
  assertion result.minor_reduction_exact = 0.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.victim_reduction = $0.00
  assertion result.victim_reduction_exact = 0.0
```

## Discapacidad y fallecimiento por causa cualificada

```catala
#[test]
declaration scope Test_AragonIsdInheritancePersonalDisabilityNone_Oracle:
  result scope Isd_aragon_inheritance_personal.AragonIsdInheritancePersonal

scope Test_AragonIsdInheritancePersonalDisabilityNone_Oracle:
  definition result.taxable_base equals $3,000,000.01
  definition result.completed_age equals 35
  definition result.child equals false
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse_or_direct_relative equals true
  definition result.recognized_fatal_violence_or_terrorism equals false
  assertion result.minor_reduction = $0.00
  assertion result.minor_reduction_exact = 0.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.victim_reduction = $0.00
  assertion result.victim_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritancePersonalDisabilityBelow65_Oracle:
  result scope Isd_aragon_inheritance_personal.AragonIsdInheritancePersonal

scope Test_AragonIsdInheritancePersonalDisabilityBelow65_Oracle:
  definition result.taxable_base equals $3,000,000.01
  definition result.completed_age equals 35
  definition result.child equals false
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.spouse_or_direct_relative equals true
  definition result.recognized_fatal_violence_or_terrorism equals false
  assertion result.minor_reduction = $0.00
  assertion result.minor_reduction_exact = 0.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.victim_reduction = $0.00
  assertion result.victim_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritancePersonalDisabilityAt65_Oracle:
  result scope Isd_aragon_inheritance_personal.AragonIsdInheritancePersonal

scope Test_AragonIsdInheritancePersonalDisabilityAt65_Oracle:
  definition result.taxable_base equals $3,000,000.01
  definition result.completed_age equals 35
  definition result.child equals false
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.spouse_or_direct_relative equals true
  definition result.recognized_fatal_violence_or_terrorism equals false
  assertion result.minor_reduction = $0.00
  assertion result.minor_reduction_exact = 0.0
  assertion result.disability_reduction = $3,000,000.01
  assertion result.disability_reduction_exact = 3000000.01
  assertion result.victim_reduction = $0.00
  assertion result.victim_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritancePersonalDisabilityAbove65_Oracle:
  result scope Isd_aragon_inheritance_personal.AragonIsdInheritancePersonal

scope Test_AragonIsdInheritancePersonalDisabilityAbove65_Oracle:
  definition result.taxable_base equals $101.01
  definition result.completed_age equals 35
  definition result.child equals false
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.spouse_or_direct_relative equals true
  definition result.recognized_fatal_violence_or_terrorism equals false
  assertion result.minor_reduction = $0.00
  assertion result.minor_reduction_exact = 0.0
  assertion result.disability_reduction = $101.01
  assertion result.disability_reduction_exact = 101.01
  assertion result.victim_reduction = $0.00
  assertion result.victim_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritancePersonalRecognized_Oracle:
  result scope Isd_aragon_inheritance_personal.AragonIsdInheritancePersonal

scope Test_AragonIsdInheritancePersonalRecognized_Oracle:
  definition result.taxable_base equals $3,000,000.01
  definition result.completed_age equals 35
  definition result.child equals false
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse_or_direct_relative equals true
  definition result.recognized_fatal_violence_or_terrorism equals true
  assertion result.minor_reduction = $0.00
  assertion result.minor_reduction_exact = 0.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.victim_reduction = $3,000,000.01
  assertion result.victim_reduction_exact = 3000000.01
```

```catala
#[test]
declaration scope Test_AragonIsdInheritancePersonalNoLink_Oracle:
  result scope Isd_aragon_inheritance_personal.AragonIsdInheritancePersonal

scope Test_AragonIsdInheritancePersonalNoLink_Oracle:
  definition result.taxable_base equals $3,000,000.01
  definition result.completed_age equals 35
  definition result.child equals false
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse_or_direct_relative equals false
  definition result.recognized_fatal_violence_or_terrorism equals true
  assertion result.minor_reduction = $0.00
  assertion result.minor_reduction_exact = 0.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.victim_reduction = $0.00
  assertion result.victim_reduction_exact = 0.0
```
