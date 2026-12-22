> Using Asturias_general_notarial

# Pruebas de CCAA_ASTURIAS:2026:art-34

```catala
#[test]
declaration scope Test_AsturiasGeneralNotarial_1:
  output result scope Asturias_general_notarial.AsturiasGeneralNotarial

scope Test_AsturiasGeneralNotarial_1:
  definition result.first_copy equals true
  definition result.deed equals true
  definition result.notarial_record equals false
  definition result.taxed_as_notarial equals true
  definition result.general_regime equals true
  assertion result.applicable = true
  assertion result.applicable_rate = 0.012

#[test]
declaration scope Test_AsturiasGeneralNotarial_2:
  output result scope Asturias_general_notarial.AsturiasGeneralNotarial

scope Test_AsturiasGeneralNotarial_2:
  definition result.first_copy equals true
  definition result.deed equals false
  definition result.notarial_record equals true
  definition result.taxed_as_notarial equals true
  definition result.general_regime equals true
  assertion result.applicable = true
  assertion result.applicable_rate = 0.012

#[test]
declaration scope Test_AsturiasGeneralNotarial_3:
  output result scope Asturias_general_notarial.AsturiasGeneralNotarial

scope Test_AsturiasGeneralNotarial_3:
  definition result.first_copy equals false
  definition result.deed equals true
  definition result.notarial_record equals false
  definition result.taxed_as_notarial equals true
  definition result.general_regime equals true
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_AsturiasGeneralNotarial_4:
  output result scope Asturias_general_notarial.AsturiasGeneralNotarial

scope Test_AsturiasGeneralNotarial_4:
  definition result.first_copy equals true
  definition result.deed equals false
  definition result.notarial_record equals false
  definition result.taxed_as_notarial equals true
  definition result.general_regime equals true
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_AsturiasGeneralNotarial_5:
  output result scope Asturias_general_notarial.AsturiasGeneralNotarial

scope Test_AsturiasGeneralNotarial_5:
  definition result.first_copy equals true
  definition result.deed equals true
  definition result.notarial_record equals false
  definition result.taxed_as_notarial equals false
  definition result.general_regime equals true
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_AsturiasGeneralNotarial_6:
  output result scope Asturias_general_notarial.AsturiasGeneralNotarial

scope Test_AsturiasGeneralNotarial_6:
  definition result.first_copy equals true
  definition result.deed equals true
  definition result.notarial_record equals false
  definition result.taxed_as_notarial equals true
  definition result.general_regime equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_AsturiasGeneralNotarial_7:
  output result scope Asturias_general_notarial.AsturiasGeneralNotarial

scope Test_AsturiasGeneralNotarial_7:
  definition result.first_copy equals false
  definition result.deed equals false
  definition result.notarial_record equals false
  definition result.taxed_as_notarial equals false
  definition result.general_regime equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0
```
