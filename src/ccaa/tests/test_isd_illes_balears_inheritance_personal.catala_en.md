> Using Isd_illes_balears_inheritance_personal
> Using Isd_state_tariff_and_tax
> Using Fiscal_types

# W8-IB-04 · Pruebas del Coder · parentesco y discapacidad

Los importes fijos son salidas. Se contrasta el saldo al aplicarlos a bases
de cero y de un céntimo a ambos lados de cada importe. El suplemento anual
se aísla frente al importe del grupo II. El grado llega como DisabilityLevel.

```catala
#[test]
declaration scope Test_W8IB04_Coder_Age0:
  output result scope Isd_illes_balears_inheritance_personal.BalearicIslandsIsdInheritancePersonal

scope Test_W8IB04_Coder_Age0:
  definition result.relationship_group equals GroupI
  definition result.equivalent_spouse equals false
  definition result.completed_age equals 0
  definition result.personal_obligation equals true
  definition result.taxpayer_disability_level equals None
  definition result.mental_disability equals false
  assertion result.relationship_reduction = $50,000.00
  assertion result.relationship_reduction_exact = 50000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB04_Coder_Age16:
  output result scope Isd_illes_balears_inheritance_personal.BalearicIslandsIsdInheritancePersonal

scope Test_W8IB04_Coder_Age16:
  definition result.relationship_group equals GroupI
  definition result.equivalent_spouse equals false
  definition result.completed_age equals 16
  definition result.personal_obligation equals true
  definition result.taxpayer_disability_level equals None
  definition result.mental_disability equals false
  assertion result.relationship_reduction = $50,000.00
  assertion result.relationship_reduction_exact = 50000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB04_Coder_Age17:
  output result scope Isd_illes_balears_inheritance_personal.BalearicIslandsIsdInheritancePersonal

scope Test_W8IB04_Coder_Age17:
  definition result.relationship_group equals GroupI
  definition result.equivalent_spouse equals false
  definition result.completed_age equals 17
  definition result.personal_obligation equals true
  definition result.taxpayer_disability_level equals None
  definition result.mental_disability equals false
  assertion result.relationship_reduction = $50,000.00
  assertion result.relationship_reduction_exact = 50000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion (Money.max of $0.00, ($0.00 - result.relationship_reduction)) = $0.00
  assertion (Money.max of $0.00, ($49,999.99 - result.relationship_reduction)) = $0.00
  assertion (Money.max of $0.00, ($50,000.00 - result.relationship_reduction)) = $0.00
  assertion (Money.max of $0.00, ($50,000.01 - result.relationship_reduction)) = $0.01
```

```catala
#[test]
declaration scope Test_W8IB04_Coder_Age18:
  output result scope Isd_illes_balears_inheritance_personal.BalearicIslandsIsdInheritancePersonal

scope Test_W8IB04_Coder_Age18:
  definition result.relationship_group equals GroupI
  definition result.equivalent_spouse equals false
  definition result.completed_age equals 18
  definition result.personal_obligation equals true
  definition result.taxpayer_disability_level equals None
  definition result.mental_disability equals false
  assertion result.relationship_reduction = $43,750.00
  assertion result.relationship_reduction_exact = 43750.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB04_Coder_Age19:
  output result scope Isd_illes_balears_inheritance_personal.BalearicIslandsIsdInheritancePersonal

scope Test_W8IB04_Coder_Age19:
  definition result.relationship_group equals GroupI
  definition result.equivalent_spouse equals false
  definition result.completed_age equals 19
  definition result.personal_obligation equals true
  definition result.taxpayer_disability_level equals None
  definition result.mental_disability equals false
  assertion result.relationship_reduction = $37,500.00
  assertion result.relationship_reduction_exact = 37500.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB04_Coder_Age20:
  output result scope Isd_illes_balears_inheritance_personal.BalearicIslandsIsdInheritancePersonal

scope Test_W8IB04_Coder_Age20:
  definition result.relationship_group equals GroupI
  definition result.equivalent_spouse equals false
  definition result.completed_age equals 20
  definition result.personal_obligation equals true
  definition result.taxpayer_disability_level equals None
  definition result.mental_disability equals false
  assertion result.relationship_reduction = $31,250.00
  assertion result.relationship_reduction_exact = 31250.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion (Money.max of $0.00, ($0.00 - (result.relationship_reduction - $25,000.00))) = $0.00
  assertion (Money.max of $0.00, ($6,249.99 - (result.relationship_reduction - $25,000.00))) = $0.00
  assertion (Money.max of $0.00, ($6,250.00 - (result.relationship_reduction - $25,000.00))) = $0.00
  assertion (Money.max of $0.00, ($6,250.01 - (result.relationship_reduction - $25,000.00))) = $0.01
```

```catala
#[test]
declaration scope Test_W8IB04_Coder_Age21:
  output result scope Isd_illes_balears_inheritance_personal.BalearicIslandsIsdInheritancePersonal

scope Test_W8IB04_Coder_Age21:
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.completed_age equals 21
  definition result.personal_obligation equals true
  definition result.taxpayer_disability_level equals None
  definition result.mental_disability equals false
  assertion result.relationship_reduction = $25,000.00
  assertion result.relationship_reduction_exact = 25000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion (Money.max of $0.00, ($0.00 - result.relationship_reduction)) = $0.00
  assertion (Money.max of $0.00, ($24,999.99 - result.relationship_reduction)) = $0.00
  assertion (Money.max of $0.00, ($25,000.00 - result.relationship_reduction)) = $0.00
  assertion (Money.max of $0.00, ($25,000.01 - result.relationship_reduction)) = $0.01
```

```catala
#[test]
declaration scope Test_W8IB04_Coder_Age22:
  output result scope Isd_illes_balears_inheritance_personal.BalearicIslandsIsdInheritancePersonal

scope Test_W8IB04_Coder_Age22:
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.completed_age equals 22
  definition result.personal_obligation equals true
  definition result.taxpayer_disability_level equals None
  definition result.mental_disability equals false
  assertion result.relationship_reduction = $25,000.00
  assertion result.relationship_reduction_exact = 25000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB04_Coder_Third:
  output result scope Isd_illes_balears_inheritance_personal.BalearicIslandsIsdInheritancePersonal

scope Test_W8IB04_Coder_Third:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.completed_age equals 21
  definition result.personal_obligation equals true
  definition result.taxpayer_disability_level equals None
  definition result.mental_disability equals false
  assertion result.relationship_reduction = $8,000.00
  assertion result.relationship_reduction_exact = 8000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion (Money.max of $0.00, ($0.00 - result.relationship_reduction)) = $0.00
  assertion (Money.max of $0.00, ($7,999.99 - result.relationship_reduction)) = $0.00
  assertion (Money.max of $0.00, ($8,000.00 - result.relationship_reduction)) = $0.00
  assertion (Money.max of $0.00, ($8,000.01 - result.relationship_reduction)) = $0.01
```

```catala
#[test]
declaration scope Test_W8IB04_Coder_Fourth:
  output result scope Isd_illes_balears_inheritance_personal.BalearicIslandsIsdInheritancePersonal

scope Test_W8IB04_Coder_Fourth:
  definition result.relationship_group equals GroupIV
  definition result.equivalent_spouse equals false
  definition result.completed_age equals 21
  definition result.personal_obligation equals true
  definition result.taxpayer_disability_level equals None
  definition result.mental_disability equals false
  assertion result.relationship_reduction = $1,000.00
  assertion result.relationship_reduction_exact = 1000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion (Money.max of $0.00, ($0.00 - result.relationship_reduction)) = $0.00
  assertion (Money.max of $0.00, ($999.99 - result.relationship_reduction)) = $0.00
  assertion (Money.max of $0.00, ($1,000.00 - result.relationship_reduction)) = $0.00
  assertion (Money.max of $0.00, ($1,000.01 - result.relationship_reduction)) = $0.01
```

```catala
#[test]
declaration scope Test_W8IB04_Coder_Partner:
  output result scope Isd_illes_balears_inheritance_personal.BalearicIslandsIsdInheritancePersonal

scope Test_W8IB04_Coder_Partner:
  definition result.relationship_group equals GroupIV
  definition result.equivalent_spouse equals true
  definition result.completed_age equals 21
  definition result.personal_obligation equals true
  definition result.taxpayer_disability_level equals None
  definition result.mental_disability equals false
  assertion result.relationship_reduction = $25,000.00
  assertion result.relationship_reduction_exact = 25000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB04_Coder_Physical33:
  output result scope Isd_illes_balears_inheritance_personal.BalearicIslandsIsdInheritancePersonal

scope Test_W8IB04_Coder_Physical33:
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.completed_age equals 21
  definition result.personal_obligation equals true
  definition result.taxpayer_disability_level equals Between33And65
  definition result.mental_disability equals false
  assertion result.relationship_reduction = $25,000.00
  assertion result.relationship_reduction_exact = 25000.0
  assertion result.disability_reduction = $48,000.00
  assertion result.disability_reduction_exact = 48000.0
  assertion (Money.max of $0.00, ($0.00 - result.disability_reduction)) = $0.00
  assertion (Money.max of $0.00, ($47,999.99 - result.disability_reduction)) = $0.00
  assertion (Money.max of $0.00, ($48,000.00 - result.disability_reduction)) = $0.00
  assertion (Money.max of $0.00, ($48,000.01 - result.disability_reduction)) = $0.01
```

```catala
#[test]
declaration scope Test_W8IB04_Coder_Physical65:
  output result scope Isd_illes_balears_inheritance_personal.BalearicIslandsIsdInheritancePersonal

scope Test_W8IB04_Coder_Physical65:
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.completed_age equals 21
  definition result.personal_obligation equals true
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.mental_disability equals false
  assertion result.relationship_reduction = $25,000.00
  assertion result.relationship_reduction_exact = 25000.0
  assertion result.disability_reduction = $300,000.00
  assertion result.disability_reduction_exact = 300000.0
  assertion (Money.max of $0.00, ($0.00 - result.disability_reduction)) = $0.00
  assertion (Money.max of $0.00, ($299,999.99 - result.disability_reduction)) = $0.00
  assertion (Money.max of $0.00, ($300,000.00 - result.disability_reduction)) = $0.00
  assertion (Money.max of $0.00, ($300,000.01 - result.disability_reduction)) = $0.01
```

```catala
#[test]
declaration scope Test_W8IB04_Coder_Mental33:
  output result scope Isd_illes_balears_inheritance_personal.BalearicIslandsIsdInheritancePersonal

scope Test_W8IB04_Coder_Mental33:
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.completed_age equals 21
  definition result.personal_obligation equals true
  definition result.taxpayer_disability_level equals Between33And65
  definition result.mental_disability equals true
  assertion result.relationship_reduction = $25,000.00
  assertion result.relationship_reduction_exact = 25000.0
  assertion result.disability_reduction = $300,000.00
  assertion result.disability_reduction_exact = 300000.0
```

```catala
#[test]
declaration scope Test_W8IB04_Coder_MentalBelow33:
  output result scope Isd_illes_balears_inheritance_personal.BalearicIslandsIsdInheritancePersonal

scope Test_W8IB04_Coder_MentalBelow33:
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.completed_age equals 21
  definition result.personal_obligation equals true
  definition result.taxpayer_disability_level equals None
  definition result.mental_disability equals true
  assertion result.relationship_reduction = $25,000.00
  assertion result.relationship_reduction_exact = 25000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB04_Coder_RealObligation:
  output result scope Isd_illes_balears_inheritance_personal.BalearicIslandsIsdInheritancePersonal

scope Test_W8IB04_Coder_RealObligation:
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.completed_age equals 21
  definition result.personal_obligation equals false
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.mental_disability equals false
  assertion result.relationship_reduction = $25,000.00
  assertion result.relationship_reduction_exact = 25000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
```
