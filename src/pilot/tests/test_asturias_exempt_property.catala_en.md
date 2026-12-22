> Using Asturias_exempt_property

# Pruebas de CCAA_ASTURIAS:2026:art-29

```catala
#[test]
declaration scope Test_AsturiasExemptProperty_1:
  output result scope Asturias_exempt_property.AsturiasExemptProperty

scope Test_AsturiasExemptProperty_1:
  definition result.property_transfer equals true
  definition result.acquirer_vat_taxpayer equals true
  definition result.exemption_20 equals true
  definition result.exemption_21 equals false
  definition result.exemption_22 equals false
  definition result.waiver equals false
  assertion result.applicable = true
  assertion result.applicable_rate = 0.02

#[test]
declaration scope Test_AsturiasExemptProperty_2:
  output result scope Asturias_exempt_property.AsturiasExemptProperty

scope Test_AsturiasExemptProperty_2:
  definition result.property_transfer equals true
  definition result.acquirer_vat_taxpayer equals true
  definition result.exemption_20 equals false
  definition result.exemption_21 equals true
  definition result.exemption_22 equals false
  definition result.waiver equals false
  assertion result.applicable = true
  assertion result.applicable_rate = 0.02

#[test]
declaration scope Test_AsturiasExemptProperty_3:
  output result scope Asturias_exempt_property.AsturiasExemptProperty

scope Test_AsturiasExemptProperty_3:
  definition result.property_transfer equals true
  definition result.acquirer_vat_taxpayer equals true
  definition result.exemption_20 equals false
  definition result.exemption_21 equals false
  definition result.exemption_22 equals true
  definition result.waiver equals false
  assertion result.applicable = true
  assertion result.applicable_rate = 0.02

#[test]
declaration scope Test_AsturiasExemptProperty_4:
  output result scope Asturias_exempt_property.AsturiasExemptProperty

scope Test_AsturiasExemptProperty_4:
  definition result.property_transfer equals true
  definition result.acquirer_vat_taxpayer equals true
  definition result.exemption_20 equals true
  definition result.exemption_21 equals false
  definition result.exemption_22 equals false
  definition result.waiver equals true
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_AsturiasExemptProperty_5:
  output result scope Asturias_exempt_property.AsturiasExemptProperty

scope Test_AsturiasExemptProperty_5:
  definition result.property_transfer equals true
  definition result.acquirer_vat_taxpayer equals true
  definition result.exemption_20 equals false
  definition result.exemption_21 equals true
  definition result.exemption_22 equals false
  definition result.waiver equals true
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_AsturiasExemptProperty_6:
  output result scope Asturias_exempt_property.AsturiasExemptProperty

scope Test_AsturiasExemptProperty_6:
  definition result.property_transfer equals true
  definition result.acquirer_vat_taxpayer equals true
  definition result.exemption_20 equals false
  definition result.exemption_21 equals false
  definition result.exemption_22 equals true
  definition result.waiver equals true
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_AsturiasExemptProperty_7:
  output result scope Asturias_exempt_property.AsturiasExemptProperty

scope Test_AsturiasExemptProperty_7:
  definition result.property_transfer equals false
  definition result.acquirer_vat_taxpayer equals true
  definition result.exemption_20 equals true
  definition result.exemption_21 equals false
  definition result.exemption_22 equals false
  definition result.waiver equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_AsturiasExemptProperty_8:
  output result scope Asturias_exempt_property.AsturiasExemptProperty

scope Test_AsturiasExemptProperty_8:
  definition result.property_transfer equals true
  definition result.acquirer_vat_taxpayer equals false
  definition result.exemption_20 equals true
  definition result.exemption_21 equals false
  definition result.exemption_22 equals false
  definition result.waiver equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_AsturiasExemptProperty_9:
  output result scope Asturias_exempt_property.AsturiasExemptProperty

scope Test_AsturiasExemptProperty_9:
  definition result.property_transfer equals true
  definition result.acquirer_vat_taxpayer equals true
  definition result.exemption_20 equals false
  definition result.exemption_21 equals false
  definition result.exemption_22 equals false
  definition result.waiver equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_AsturiasExemptProperty_10:
  output result scope Asturias_exempt_property.AsturiasExemptProperty

scope Test_AsturiasExemptProperty_10:
  definition result.property_transfer equals false
  definition result.acquirer_vat_taxpayer equals false
  definition result.exemption_20 equals false
  definition result.exemption_21 equals false
  definition result.exemption_22 equals false
  definition result.waiver equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0
```
