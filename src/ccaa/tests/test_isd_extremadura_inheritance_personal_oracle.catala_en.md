> Using Isd_extremadura_inheritance_personal
> Using Isd_state_tariff_and_tax

# W8-EX-04 · ISD 2026 · Extremadura · Sucesiones · mejoras personales · Oracle

Arts. 16 a 18 y 52. La mejora sustituye al parentesco estatal y se suma a la discapacidad. Los importes fijos no son umbrales de entrada. Se inyectan sus céntimos vecinos como comparadores sintéticos para aislar la sustitución.

```catala
#[test]
declaration scope Test_W8EX04_GroupI_Oracle:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope Test_W8EX04_GroupI_Oracle:
  definition result.relationship_group equals GroupI
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $47,858.59
  definition result.disability_rate equals 0.0
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $500,000.00
  assertion result.relationship_reduction_exact = 500000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX04_GroupIII_Oracle:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope Test_W8EX04_GroupIII_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $7,993.46
  definition result.disability_rate equals 0.0
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $7,993.46
  assertion result.relationship_reduction_exact = 7993.46
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX04_GroupIV_Oracle:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope Test_W8EX04_GroupIV_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $0.00
  definition result.disability_rate equals 0.0
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $0.00
  assertion result.relationship_reduction_exact = 0.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX04_Special_Oracle:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope Test_W8EX04_Special_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.special_relationship equals true
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $0.00
  definition result.disability_rate equals 0.0
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $500,000.00
  assertion result.relationship_reduction_exact = 500000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX04_Partner_Oracle:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope Test_W8EX04_Partner_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals true
  definition result.state_relationship equals $0.00
  definition result.disability_rate equals 0.0
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $500,000.00
  assertion result.relationship_reduction_exact = 500000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX04_StateNegative_Oracle:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope Test_W8EX04_StateNegative_Oracle:
  definition result.relationship_group equals GroupII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals (-$0.01)
  definition result.disability_rate equals 0.0
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $500,000.00
  assertion result.relationship_reduction_exact = 500000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX04_StateZero_Oracle:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope Test_W8EX04_StateZero_Oracle:
  definition result.relationship_group equals GroupII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $0.00
  definition result.disability_rate equals 0.0
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $500,000.00
  assertion result.relationship_reduction_exact = 500000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX04_StateCent_Oracle:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope Test_W8EX04_StateCent_Oracle:
  definition result.relationship_group equals GroupII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $0.01
  definition result.disability_rate equals 0.0
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $500,000.00
  assertion result.relationship_reduction_exact = 500000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX04_State60000Below_Oracle:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope Test_W8EX04_State60000Below_Oracle:
  definition result.relationship_group equals GroupII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $59,999.99
  definition result.disability_rate equals 0.0
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $500,000.00
  assertion result.relationship_reduction_exact = 500000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX04_State60000Equal_Oracle:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope Test_W8EX04_State60000Equal_Oracle:
  definition result.relationship_group equals GroupII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $60,000.00
  definition result.disability_rate equals 0.0
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $500,000.00
  assertion result.relationship_reduction_exact = 500000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX04_State60000Above_Oracle:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope Test_W8EX04_State60000Above_Oracle:
  definition result.relationship_group equals GroupII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $60,000.01
  definition result.disability_rate equals 0.0
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $500,000.00
  assertion result.relationship_reduction_exact = 500000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX04_State120000Below_Oracle:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope Test_W8EX04_State120000Below_Oracle:
  definition result.relationship_group equals GroupII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $119,999.99
  definition result.disability_rate equals 0.0
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $500,000.00
  assertion result.relationship_reduction_exact = 500000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX04_State120000Equal_Oracle:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope Test_W8EX04_State120000Equal_Oracle:
  definition result.relationship_group equals GroupII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $120,000.00
  definition result.disability_rate equals 0.0
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $500,000.00
  assertion result.relationship_reduction_exact = 500000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX04_State120000Above_Oracle:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope Test_W8EX04_State120000Above_Oracle:
  definition result.relationship_group equals GroupII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $120,000.01
  definition result.disability_rate equals 0.0
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $500,000.00
  assertion result.relationship_reduction_exact = 500000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX04_State180000Below_Oracle:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope Test_W8EX04_State180000Below_Oracle:
  definition result.relationship_group equals GroupII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $179,999.99
  definition result.disability_rate equals 0.0
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $500,000.00
  assertion result.relationship_reduction_exact = 500000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX04_State180000Equal_Oracle:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope Test_W8EX04_State180000Equal_Oracle:
  definition result.relationship_group equals GroupII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $180,000.00
  definition result.disability_rate equals 0.0
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $500,000.00
  assertion result.relationship_reduction_exact = 500000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX04_State180000Above_Oracle:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope Test_W8EX04_State180000Above_Oracle:
  definition result.relationship_group equals GroupII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $180,000.01
  definition result.disability_rate equals 0.0
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $500,000.00
  assertion result.relationship_reduction_exact = 500000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX04_State500000Below_Oracle:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope Test_W8EX04_State500000Below_Oracle:
  definition result.relationship_group equals GroupII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $499,999.99
  definition result.disability_rate equals 0.0
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $500,000.00
  assertion result.relationship_reduction_exact = 500000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX04_State500000Equal_Oracle:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope Test_W8EX04_State500000Equal_Oracle:
  definition result.relationship_group equals GroupII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $500,000.00
  definition result.disability_rate equals 0.0
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $500,000.00
  assertion result.relationship_reduction_exact = 500000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX04_State500000Above_Oracle:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope Test_W8EX04_State500000Above_Oracle:
  definition result.relationship_group equals GroupII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $500,000.01
  definition result.disability_rate equals 0.0
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $500,000.00
  assertion result.relationship_reduction_exact = 500000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX04_Disability0_Oracle:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope Test_W8EX04_Disability0_Oracle:
  definition result.relationship_group equals GroupII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $15,956.87
  definition result.disability_rate equals 0.0
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $500,000.00
  assertion result.relationship_reduction_exact = 500000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX04_Disability3299_Oracle:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope Test_W8EX04_Disability3299_Oracle:
  definition result.relationship_group equals GroupII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $15,956.87
  definition result.disability_rate equals 0.3299
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $500,000.00
  assertion result.relationship_reduction_exact = 500000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX04_Disability3300_Oracle:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope Test_W8EX04_Disability3300_Oracle:
  definition result.relationship_group equals GroupII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $15,956.87
  definition result.disability_rate equals 0.33
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $500,000.00
  assertion result.relationship_reduction_exact = 500000.0
  assertion result.disability_reduction = $60,000.00
  assertion result.disability_reduction_exact = 60000.0
```

```catala
#[test]
declaration scope Test_W8EX04_Disability3301_Oracle:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope Test_W8EX04_Disability3301_Oracle:
  definition result.relationship_group equals GroupII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $15,956.87
  definition result.disability_rate equals 0.3301
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $500,000.00
  assertion result.relationship_reduction_exact = 500000.0
  assertion result.disability_reduction = $60,000.00
  assertion result.disability_reduction_exact = 60000.0
```

```catala
#[test]
declaration scope Test_W8EX04_Disability4999_Oracle:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope Test_W8EX04_Disability4999_Oracle:
  definition result.relationship_group equals GroupII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $15,956.87
  definition result.disability_rate equals 0.4999
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $500,000.00
  assertion result.relationship_reduction_exact = 500000.0
  assertion result.disability_reduction = $60,000.00
  assertion result.disability_reduction_exact = 60000.0
```

```catala
#[test]
declaration scope Test_W8EX04_Disability5000_Oracle:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope Test_W8EX04_Disability5000_Oracle:
  definition result.relationship_group equals GroupII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $15,956.87
  definition result.disability_rate equals 0.5
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $500,000.00
  assertion result.relationship_reduction_exact = 500000.0
  assertion result.disability_reduction = $120,000.00
  assertion result.disability_reduction_exact = 120000.0
```

```catala
#[test]
declaration scope Test_W8EX04_Disability5001_Oracle:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope Test_W8EX04_Disability5001_Oracle:
  definition result.relationship_group equals GroupII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $15,956.87
  definition result.disability_rate equals 0.5001
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $500,000.00
  assertion result.relationship_reduction_exact = 500000.0
  assertion result.disability_reduction = $120,000.00
  assertion result.disability_reduction_exact = 120000.0
```

```catala
#[test]
declaration scope Test_W8EX04_Disability6499_Oracle:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope Test_W8EX04_Disability6499_Oracle:
  definition result.relationship_group equals GroupII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $15,956.87
  definition result.disability_rate equals 0.6499
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $500,000.00
  assertion result.relationship_reduction_exact = 500000.0
  assertion result.disability_reduction = $120,000.00
  assertion result.disability_reduction_exact = 120000.0
```

```catala
#[test]
declaration scope Test_W8EX04_Disability6500_Oracle:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope Test_W8EX04_Disability6500_Oracle:
  definition result.relationship_group equals GroupII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $15,956.87
  definition result.disability_rate equals 0.65
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $500,000.00
  assertion result.relationship_reduction_exact = 500000.0
  assertion result.disability_reduction = $180,000.00
  assertion result.disability_reduction_exact = 180000.0
```

```catala
#[test]
declaration scope Test_W8EX04_Disability6501_Oracle:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope Test_W8EX04_Disability6501_Oracle:
  definition result.relationship_group equals GroupII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $15,956.87
  definition result.disability_rate equals 0.6501
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $500,000.00
  assertion result.relationship_reduction_exact = 500000.0
  assertion result.disability_reduction = $180,000.00
  assertion result.disability_reduction_exact = 180000.0
```

```catala
#[test]
declaration scope Test_W8EX04_Pension_Oracle:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope Test_W8EX04_Pension_Oracle:
  definition result.relationship_group equals GroupII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $15,956.87
  definition result.disability_rate equals 0.0
  definition result.recognized_pension equals true
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $500,000.00
  assertion result.relationship_reduction_exact = 500000.0
  assertion result.disability_reduction = $60,000.00
  assertion result.disability_reduction_exact = 60000.0
```

```catala
#[test]
declaration scope Test_W8EX04_HigherProof_Oracle:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope Test_W8EX04_HigherProof_Oracle:
  definition result.relationship_group equals GroupII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $15,956.87
  definition result.disability_rate equals 0.5
  definition result.recognized_pension equals true
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $500,000.00
  assertion result.relationship_reduction_exact = 500000.0
  assertion result.disability_reduction = $120,000.00
  assertion result.disability_reduction_exact = 120000.0
```

```catala
#[test]
declaration scope Test_W8EX04_Guardianship_Oracle:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope Test_W8EX04_Guardianship_Oracle:
  definition result.relationship_group equals GroupII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $15,956.87
  definition result.disability_rate equals 0.0
  definition result.recognized_pension equals true
  definition result.prior_representative_guardianship equals true
  assertion result.relationship_reduction = $500,000.00
  assertion result.relationship_reduction_exact = 500000.0
  assertion result.disability_reduction = $180,000.00
  assertion result.disability_reduction_exact = 180000.0
```
