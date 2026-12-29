> Using Isd_asturias_inheritance_personal
> Using Isd_state_tariff_and_tax

# W8-AS-02 · ISD 2026 · Principado de Asturias · Sucesiones · parentesco y vivienda

Oracle independiente. BOE-A-2015-945, 17, 17 bis. ADR 083 §§1, 2 y 4.

El valor total fija el tipo y la parte individual determina la reducción limitada a 122.606,47 €. Los grupos I y II sustituyen la reducción estatal por 300.000 € y la base liquidable tiene suelo cero.

## Artículo 17 bis · porcentaje por inmueble y límite individual

```catala
#[test]
declaration scope Test_W8AS02_HomeZero_Oracle:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope Test_W8AS02_HomeZero_Oracle:
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $0.00
  assertion result.habitual_home_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS02_HomeCent_Oracle:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope Test_W8AS02_HomeCent_Oracle:
  definition result.habitual_home_value equals $0.01
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $0.01
  assertion result.home_rate = 0.99
  assertion result.habitual_home_reduction = $0.01
```

```catala
#[test]
declaration scope Test_W8AS02_Whole90000Below_Oracle:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope Test_W8AS02_Whole90000Below_Oracle:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $89,999.99
  assertion result.home_rate = 0.99
  assertion result.habitual_home_reduction = $9,900.00
```

```catala
#[test]
declaration scope Test_W8AS02_Whole90000At_Oracle:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope Test_W8AS02_Whole90000At_Oracle:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $90,000.00
  assertion result.home_rate = 0.99
  assertion result.habitual_home_reduction = $9,900.00
```

```catala
#[test]
declaration scope Test_W8AS02_Whole90000Above_Oracle:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope Test_W8AS02_Whole90000Above_Oracle:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $90,000.01
  assertion result.home_rate = 0.98
  assertion result.habitual_home_reduction = $9,800.00
```

```catala
#[test]
declaration scope Test_W8AS02_Whole120000Below_Oracle:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope Test_W8AS02_Whole120000Below_Oracle:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $119,999.99
  assertion result.home_rate = 0.98
  assertion result.habitual_home_reduction = $9,800.00
```

```catala
#[test]
declaration scope Test_W8AS02_Whole120000At_Oracle:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope Test_W8AS02_Whole120000At_Oracle:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $120,000.00
  assertion result.home_rate = 0.98
  assertion result.habitual_home_reduction = $9,800.00
```

```catala
#[test]
declaration scope Test_W8AS02_Whole120000Above_Oracle:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope Test_W8AS02_Whole120000Above_Oracle:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $120,000.01
  assertion result.home_rate = 0.97
  assertion result.habitual_home_reduction = $9,700.00
```

```catala
#[test]
declaration scope Test_W8AS02_Whole180000Below_Oracle:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope Test_W8AS02_Whole180000Below_Oracle:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $179,999.99
  assertion result.home_rate = 0.97
  assertion result.habitual_home_reduction = $9,700.00
```

```catala
#[test]
declaration scope Test_W8AS02_Whole180000At_Oracle:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope Test_W8AS02_Whole180000At_Oracle:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $180,000.00
  assertion result.home_rate = 0.97
  assertion result.habitual_home_reduction = $9,700.00
```

```catala
#[test]
declaration scope Test_W8AS02_Whole180000Above_Oracle:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope Test_W8AS02_Whole180000Above_Oracle:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $180,000.01
  assertion result.home_rate = 0.96
  assertion result.habitual_home_reduction = $9,600.00
```

```catala
#[test]
declaration scope Test_W8AS02_Whole240000Below_Oracle:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope Test_W8AS02_Whole240000Below_Oracle:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $239,999.99
  assertion result.home_rate = 0.96
  assertion result.habitual_home_reduction = $9,600.00
```

```catala
#[test]
declaration scope Test_W8AS02_Whole240000At_Oracle:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope Test_W8AS02_Whole240000At_Oracle:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $240,000.00
  assertion result.home_rate = 0.96
  assertion result.habitual_home_reduction = $9,600.00
```

```catala
#[test]
declaration scope Test_W8AS02_Whole240000Above_Oracle:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope Test_W8AS02_Whole240000Above_Oracle:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $240,000.01
  assertion result.home_rate = 0.95
  assertion result.habitual_home_reduction = $9,500.00
```

```catala
#[test]
declaration scope Test_W8AS02_Share122606_46_Oracle:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope Test_W8AS02_Share122606_46_Oracle:
  # El 97 % de 126.398,42 da 122.606,4674 antes del redondeo.
  definition result.habitual_home_value equals $122,606.46
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $160,000.00
  assertion result.home_rate = 0.97
  assertion result.habitual_home_reduction = $118,928.27
```

```catala
#[test]
declaration scope Test_W8AS02_Share122606_47_Oracle:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope Test_W8AS02_Share122606_47_Oracle:
  # El 97 % de 126.398,42 da 122.606,4674 antes del redondeo.
  definition result.habitual_home_value equals $122,606.47
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $160,000.00
  assertion result.home_rate = 0.97
  assertion result.habitual_home_reduction = $118,928.28
```

```catala
#[test]
declaration scope Test_W8AS02_Share122606_48_Oracle:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope Test_W8AS02_Share122606_48_Oracle:
  # El 97 % de 126.398,42 da 122.606,4674 antes del redondeo.
  definition result.habitual_home_value equals $122,606.48
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $160,000.00
  assertion result.home_rate = 0.97
  assertion result.habitual_home_reduction = $118,928.29
```

```catala
#[test]
declaration scope Test_W8AS02_Share126398_41_Oracle:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope Test_W8AS02_Share126398_41_Oracle:
  # El 97 % de 126.398,42 da 122.606,4674 antes del redondeo.
  definition result.habitual_home_value equals $126,398.41
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $160,000.00
  assertion result.home_rate = 0.97
  assertion result.habitual_home_reduction = $122,606.46
```

```catala
#[test]
declaration scope Test_W8AS02_Share126398_42_Oracle:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope Test_W8AS02_Share126398_42_Oracle:
  # El 97 % de 126.398,42 da 122.606,4674 antes del redondeo.
  definition result.habitual_home_value equals $126,398.42
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $160,000.00
  assertion result.home_rate = 0.97
  assertion result.habitual_home_reduction = $122,606.47
```

```catala
#[test]
declaration scope Test_W8AS02_Share126398_43_Oracle:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope Test_W8AS02_Share126398_43_Oracle:
  # El 97 % de 126.398,42 da 122.606,4674 antes del redondeo.
  definition result.habitual_home_value equals $126,398.43
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $160,000.00
  assertion result.home_rate = 0.97
  assertion result.habitual_home_reduction = $122,606.47
```

```catala
#[test]
declaration scope Test_W8AS02_Share127715_06_Oracle:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope Test_W8AS02_Share127715_06_Oracle:
  definition result.habitual_home_value equals $127,715.06
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $200,000.00
  assertion result.home_rate = 0.96
  assertion result.habitual_home_reduction = $122,606.46
```

```catala
#[test]
declaration scope Test_W8AS02_Share127715_07_Oracle:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope Test_W8AS02_Share127715_07_Oracle:
  definition result.habitual_home_value equals $127,715.07
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $200,000.00
  assertion result.home_rate = 0.96
  assertion result.habitual_home_reduction = $122,606.47
```

```catala
#[test]
declaration scope Test_W8AS02_Share127715_08_Oracle:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope Test_W8AS02_Share127715_08_Oracle:
  definition result.habitual_home_value equals $127,715.08
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $200,000.00
  assertion result.home_rate = 0.96
  assertion result.habitual_home_reduction = $122,606.47
```

```catala
#[test]
declaration scope Test_W8AS02_Share129059_43_Oracle:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope Test_W8AS02_Share129059_43_Oracle:
  definition result.habitual_home_value equals $129,059.43
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $300,000.00
  assertion result.home_rate = 0.95
  assertion result.habitual_home_reduction = $122,606.46
```

```catala
#[test]
declaration scope Test_W8AS02_Share129059_44_Oracle:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope Test_W8AS02_Share129059_44_Oracle:
  definition result.habitual_home_value equals $129,059.44
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $300,000.00
  assertion result.home_rate = 0.95
  assertion result.habitual_home_reduction = $122,606.47
```

```catala
#[test]
declaration scope Test_W8AS02_Share129059_45_Oracle:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope Test_W8AS02_Share129059_45_Oracle:
  definition result.habitual_home_value equals $129,059.45
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $300,000.00
  assertion result.home_rate = 0.95
  assertion result.habitual_home_reduction = $122,606.47
```

```catala
#[test]
declaration scope Test_W8AS02_Collateral64Years2_Oracle:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope Test_W8AS02_Collateral64Years2_Oracle:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 64
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $90,000.00
  assertion result.habitual_home_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS02_Collateral65Years2_Oracle:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope Test_W8AS02_Collateral65Years2_Oracle:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 65
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $90,000.00
  assertion result.habitual_home_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS02_Collateral66Years0_Oracle:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope Test_W8AS02_Collateral66Years0_Oracle:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $90,000.00
  assertion result.habitual_home_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS02_Collateral66Years1_Oracle:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope Test_W8AS02_Collateral66Years1_Oracle:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 1
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $90,000.00
  assertion result.habitual_home_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS02_Collateral66Years2_Oracle:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope Test_W8AS02_Collateral66Years2_Oracle:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $90,000.00
  assertion result.habitual_home_reduction = $9,900.00
```

```catala
#[test]
declaration scope Test_W8AS02_Collateral66Years3_Oracle:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope Test_W8AS02_Collateral66Years3_Oracle:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 3
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $90,000.00
  assertion result.habitual_home_reduction = $9,900.00
```

```catala
#[test]
declaration scope Test_W8AS02_Unrelated_Oracle:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope Test_W8AS02_Unrelated_Oracle:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $90,000.00
  assertion result.habitual_home_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS02_HomeRetentionBefore_Oracle:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope Test_W8AS02_HomeRetentionBefore_Oracle:
  # Permanencia desde el fallecimiento de 30 de junio de 2026.
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals |2029-06-29| >= |2029-06-30|
  definition result.whole_home_value equals $90,000.00
  assertion result.habitual_home_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS02_HomeRetentionAt_Oracle:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope Test_W8AS02_HomeRetentionAt_Oracle:
  # Permanencia desde el fallecimiento de 30 de junio de 2026.
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals |2029-06-30| >= |2029-06-30|
  definition result.whole_home_value equals $90,000.00
  assertion result.habitual_home_reduction = $9,900.00
```

```catala
#[test]
declaration scope Test_W8AS02_HomeRetentionAfter_Oracle:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope Test_W8AS02_HomeRetentionAfter_Oracle:
  # Permanencia desde el fallecimiento de 30 de junio de 2026.
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals |2029-07-01| >= |2029-06-30|
  definition result.whole_home_value equals $90,000.00
  assertion result.habitual_home_reduction = $9,900.00
```

```catala
#[test]
declaration scope Test_W8AS02_HomeDeath_Oracle:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope Test_W8AS02_HomeDeath_Oracle:
  # El adquirente fallece dentro de los tres años.
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals |2028-04-15| < |2029-06-30|
  definition result.whole_home_value equals $90,000.00
  assertion result.home_rate = 0.99
  assertion result.habitual_home_reduction = $9,900.00
```

## Artículo 17 · sustitución y concurrencia de reducciones

```catala
#[test]
declaration scope Test_W8AS02_BaseNegative_Oracle:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceBase

scope Test_W8AS02_BaseNegative_Oracle:
  definition result.taxable_base equals -$0.01
  definition result.relationship_group equals GroupII
  definition result.state_relationship_reduction equals $15,956.87
  definition result.state_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.relationship_reduction = $300,000.00
  assertion result.reduced_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W8AS02_BaseZero_Oracle:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceBase

scope Test_W8AS02_BaseZero_Oracle:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals GroupII
  definition result.state_relationship_reduction equals $15,956.87
  definition result.state_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.relationship_reduction = $300,000.00
  assertion result.reduced_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W8AS02_BaseCent_Oracle:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceBase

scope Test_W8AS02_BaseCent_Oracle:
  definition result.taxable_base equals $0.01
  definition result.relationship_group equals GroupII
  definition result.state_relationship_reduction equals $15,956.87
  definition result.state_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.relationship_reduction = $300,000.00
  assertion result.reduced_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W8AS02_BaseBelow_Oracle:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceBase

scope Test_W8AS02_BaseBelow_Oracle:
  definition result.taxable_base equals $299,999.99
  definition result.relationship_group equals GroupII
  definition result.state_relationship_reduction equals $15,956.87
  definition result.state_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.relationship_reduction = $300,000.00
  assertion result.reduced_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W8AS02_BaseAt_Oracle:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceBase

scope Test_W8AS02_BaseAt_Oracle:
  definition result.taxable_base equals $300,000.00
  definition result.relationship_group equals GroupII
  definition result.state_relationship_reduction equals $15,956.87
  definition result.state_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.relationship_reduction = $300,000.00
  assertion result.reduced_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W8AS02_BaseAbove_Oracle:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceBase

scope Test_W8AS02_BaseAbove_Oracle:
  definition result.taxable_base equals $300,000.01
  definition result.relationship_group equals GroupII
  definition result.state_relationship_reduction equals $15,956.87
  definition result.state_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.relationship_reduction = $300,000.00
  assertion result.reduced_taxable_base = $0.01
```

```catala
#[test]
declaration scope Test_W8AS02_Child_Oracle:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceBase

scope Test_W8AS02_Child_Oracle:
  definition result.taxable_base equals $400,000.00
  definition result.relationship_group equals GroupI
  definition result.state_relationship_reduction equals $47,858.59
  definition result.state_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.relationship_reduction = $300,000.00
  assertion result.reduced_taxable_base = $100,000.00
```

```catala
#[test]
declaration scope Test_W8AS02_GroupIII_Oracle:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceBase

scope Test_W8AS02_GroupIII_Oracle:
  definition result.taxable_base equals $300,000.00
  definition result.relationship_group equals GroupIII
  definition result.state_relationship_reduction equals $7,993.46
  definition result.state_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.relationship_reduction = $7,993.46
  assertion result.reduced_taxable_base = $292,006.54
```

```catala
#[test]
declaration scope Test_W8AS02_GroupIV_Oracle:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceBase

scope Test_W8AS02_GroupIV_Oracle:
  definition result.taxable_base equals $300,000.00
  definition result.relationship_group equals GroupIV
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.reduced_taxable_base = $300,000.00
```

```catala
#[test]
declaration scope Test_W8AS02_Compatible_Oracle:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceBase

scope Test_W8AS02_Compatible_Oracle:
  # 600.000 − 300.000 − 47.858,59 − 9.195,49 − 97.000 − 4.000 − 1.000.
  definition result.taxable_base equals $600,000.00
  definition result.relationship_group equals GroupII
  definition result.state_relationship_reduction equals $15,956.87
  definition result.state_disability_reduction equals $47,858.59
  definition result.life_insurance_reduction equals $9,195.49
  definition result.habitual_home_reduction equals $97,000.00
  definition result.family_business_reduction equals $4,000.00
  definition result.other_compatible_reductions equals $1,000.00
  assertion result.relationship_reduction = $300,000.00
  assertion result.reduced_taxable_base = $140,945.92
```
