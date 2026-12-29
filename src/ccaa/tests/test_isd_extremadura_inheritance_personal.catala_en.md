> Using Isd_extremadura_inheritance_personal
> Using Isd_state_tariff_and_tax

# W8-EX-04 — Pruebas del Coder

```catala
#[test]
declaration scope TestExtremaduraIsdInheritancePersonalState0Below:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope TestExtremaduraIsdInheritancePersonalState0Below:
  definition result.relationship_group equals GroupIII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals -$0.01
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
declaration scope TestExtremaduraIsdInheritancePersonalState0At:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope TestExtremaduraIsdInheritancePersonalState0At:
  definition result.relationship_group equals GroupIII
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
declaration scope TestExtremaduraIsdInheritancePersonalState0Above:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope TestExtremaduraIsdInheritancePersonalState0Above:
  definition result.relationship_group equals GroupIII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $0.01
  definition result.disability_rate equals 0.0
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $0.01
  assertion result.relationship_reduction_exact = 0.01
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritancePersonalState60000Below:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope TestExtremaduraIsdInheritancePersonalState60000Below:
  definition result.relationship_group equals GroupIII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $59,999.99
  definition result.disability_rate equals 0.0
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $59,999.99
  assertion result.relationship_reduction_exact = 59999.99
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritancePersonalState60000At:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope TestExtremaduraIsdInheritancePersonalState60000At:
  definition result.relationship_group equals GroupIII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $60,000.00
  definition result.disability_rate equals 0.0
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $60,000.00
  assertion result.relationship_reduction_exact = 60000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritancePersonalState60000Above:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope TestExtremaduraIsdInheritancePersonalState60000Above:
  definition result.relationship_group equals GroupIII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $60,000.01
  definition result.disability_rate equals 0.0
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $60,000.01
  assertion result.relationship_reduction_exact = 60000.01
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritancePersonalState120000Below:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope TestExtremaduraIsdInheritancePersonalState120000Below:
  definition result.relationship_group equals GroupIII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $119,999.99
  definition result.disability_rate equals 0.0
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $119,999.99
  assertion result.relationship_reduction_exact = 119999.99
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritancePersonalState120000At:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope TestExtremaduraIsdInheritancePersonalState120000At:
  definition result.relationship_group equals GroupIII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $120,000.00
  definition result.disability_rate equals 0.0
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $120,000.00
  assertion result.relationship_reduction_exact = 120000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritancePersonalState120000Above:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope TestExtremaduraIsdInheritancePersonalState120000Above:
  definition result.relationship_group equals GroupIII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $120,000.01
  definition result.disability_rate equals 0.0
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $120,000.01
  assertion result.relationship_reduction_exact = 120000.01
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritancePersonalState180000Below:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope TestExtremaduraIsdInheritancePersonalState180000Below:
  definition result.relationship_group equals GroupIII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $179,999.99
  definition result.disability_rate equals 0.0
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $179,999.99
  assertion result.relationship_reduction_exact = 179999.99
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritancePersonalState180000At:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope TestExtremaduraIsdInheritancePersonalState180000At:
  definition result.relationship_group equals GroupIII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $180,000.00
  definition result.disability_rate equals 0.0
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $180,000.00
  assertion result.relationship_reduction_exact = 180000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritancePersonalState180000Above:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope TestExtremaduraIsdInheritancePersonalState180000Above:
  definition result.relationship_group equals GroupIII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $180,000.01
  definition result.disability_rate equals 0.0
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $180,000.01
  assertion result.relationship_reduction_exact = 180000.01
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritancePersonalState500000Below:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope TestExtremaduraIsdInheritancePersonalState500000Below:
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
declaration scope TestExtremaduraIsdInheritancePersonalState500000At:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope TestExtremaduraIsdInheritancePersonalState500000At:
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
declaration scope TestExtremaduraIsdInheritancePersonalState500000Above:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope TestExtremaduraIsdInheritancePersonalState500000Above:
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
declaration scope TestExtremaduraIsdInheritancePersonalRate33Below:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope TestExtremaduraIsdInheritancePersonalRate33Below:
  definition result.relationship_group equals GroupIII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $0.00
  definition result.disability_rate equals 0.3299
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $0.00
  assertion result.relationship_reduction_exact = 0.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritancePersonalRate33At:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope TestExtremaduraIsdInheritancePersonalRate33At:
  definition result.relationship_group equals GroupIII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $0.00
  definition result.disability_rate equals 0.33
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $0.00
  assertion result.relationship_reduction_exact = 0.0
  assertion result.disability_reduction = $60,000.00
  assertion result.disability_reduction_exact = 60000.0
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritancePersonalRate33Above:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope TestExtremaduraIsdInheritancePersonalRate33Above:
  definition result.relationship_group equals GroupIII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $0.00
  definition result.disability_rate equals 0.3301
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $0.00
  assertion result.relationship_reduction_exact = 0.0
  assertion result.disability_reduction = $60,000.00
  assertion result.disability_reduction_exact = 60000.0
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritancePersonalRate50Below:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope TestExtremaduraIsdInheritancePersonalRate50Below:
  definition result.relationship_group equals GroupIII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $0.00
  definition result.disability_rate equals 0.4999
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $0.00
  assertion result.relationship_reduction_exact = 0.0
  assertion result.disability_reduction = $60,000.00
  assertion result.disability_reduction_exact = 60000.0
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritancePersonalRate50At:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope TestExtremaduraIsdInheritancePersonalRate50At:
  definition result.relationship_group equals GroupIII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $0.00
  definition result.disability_rate equals 0.5
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $0.00
  assertion result.relationship_reduction_exact = 0.0
  assertion result.disability_reduction = $120,000.00
  assertion result.disability_reduction_exact = 120000.0
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritancePersonalRate50Above:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope TestExtremaduraIsdInheritancePersonalRate50Above:
  definition result.relationship_group equals GroupIII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $0.00
  definition result.disability_rate equals 0.5001
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $0.00
  assertion result.relationship_reduction_exact = 0.0
  assertion result.disability_reduction = $120,000.00
  assertion result.disability_reduction_exact = 120000.0
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritancePersonalRate65Below:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope TestExtremaduraIsdInheritancePersonalRate65Below:
  definition result.relationship_group equals GroupIII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $0.00
  definition result.disability_rate equals 0.6499
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $0.00
  assertion result.relationship_reduction_exact = 0.0
  assertion result.disability_reduction = $120,000.00
  assertion result.disability_reduction_exact = 120000.0
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritancePersonalRate65At:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope TestExtremaduraIsdInheritancePersonalRate65At:
  definition result.relationship_group equals GroupIII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $0.00
  definition result.disability_rate equals 0.65
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $0.00
  assertion result.relationship_reduction_exact = 0.0
  assertion result.disability_reduction = $180,000.00
  assertion result.disability_reduction_exact = 180000.0
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritancePersonalRate65Above:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope TestExtremaduraIsdInheritancePersonalRate65Above:
  definition result.relationship_group equals GroupIII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $0.00
  definition result.disability_rate equals 0.6501
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals false
  assertion result.relationship_reduction = $0.00
  assertion result.relationship_reduction_exact = 0.0
  assertion result.disability_reduction = $180,000.00
  assertion result.disability_reduction_exact = 180000.0
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritancePersonalFirstGroup:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope TestExtremaduraIsdInheritancePersonalFirstGroup:
  definition result.relationship_group equals GroupI
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $0.00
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
declaration scope TestExtremaduraIsdInheritancePersonalBetterProof:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope TestExtremaduraIsdInheritancePersonalBetterProof:
  definition result.relationship_group equals GroupIII
  definition result.special_relationship equals true
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $0.00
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
declaration scope TestExtremaduraIsdInheritancePersonalGuardianship:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope TestExtremaduraIsdInheritancePersonalGuardianship:
  definition result.relationship_group equals GroupIII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals true
  definition result.state_relationship equals $0.00
  definition result.disability_rate equals 0.0
  definition result.recognized_pension equals true
  definition result.prior_representative_guardianship equals true
  assertion result.relationship_reduction = $500,000.00
  assertion result.relationship_reduction_exact = 500000.0
  assertion result.disability_reduction = $180,000.00
  assertion result.disability_reduction_exact = 180000.0
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritancePersonalGuardianshipAlone:
  output result scope Isd_extremadura_inheritance_personal.ExtremaduraIsdInheritancePersonal

scope TestExtremaduraIsdInheritancePersonalGuardianshipAlone:
  definition result.relationship_group equals GroupIII
  definition result.special_relationship equals false
  definition result.equivalent_spouse equals false
  definition result.state_relationship equals $0.00
  definition result.disability_rate equals 0.0
  definition result.recognized_pension equals false
  definition result.prior_representative_guardianship equals true
  assertion result.relationship_reduction = $0.00
  assertion result.relationship_reduction_exact = 0.0
  assertion result.disability_reduction = $180,000.00
  assertion result.disability_reduction_exact = 180000.0
```
