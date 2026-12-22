> Using Asturias_waiver_rate

# Pruebas de CCAA_ASTURIAS:2026:art-36

```catala
#[test]
declaration scope Test_AsturiasWaiverRate_1:
  output result scope Asturias_waiver_rate.AsturiasWaiverRate

scope Test_AsturiasWaiverRate_1:
  definition result.deed equals true
  definition result.transfer equals true
  definition result.explicit_vat_waiver equals true
  assertion result.applicable = true
  assertion result.applicable_rate = 0.015

#[test]
declaration scope Test_AsturiasWaiverRate_2:
  output result scope Asturias_waiver_rate.AsturiasWaiverRate

scope Test_AsturiasWaiverRate_2:
  definition result.deed equals false
  definition result.transfer equals true
  definition result.explicit_vat_waiver equals true
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_AsturiasWaiverRate_3:
  output result scope Asturias_waiver_rate.AsturiasWaiverRate

scope Test_AsturiasWaiverRate_3:
  definition result.deed equals true
  definition result.transfer equals false
  definition result.explicit_vat_waiver equals true
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_AsturiasWaiverRate_4:
  output result scope Asturias_waiver_rate.AsturiasWaiverRate

scope Test_AsturiasWaiverRate_4:
  definition result.deed equals true
  definition result.transfer equals true
  definition result.explicit_vat_waiver equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_AsturiasWaiverRate_5:
  output result scope Asturias_waiver_rate.AsturiasWaiverRate

scope Test_AsturiasWaiverRate_5:
  definition result.deed equals false
  definition result.transfer equals false
  definition result.explicit_vat_waiver equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0
```
