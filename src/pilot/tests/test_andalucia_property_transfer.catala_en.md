> Using Andalucia_property_transfer

# Pruebas de CCAA_ANDALUCIA:2026:art-41

```catala
#[test]
declaration scope Test_AndaluciaPropertyTransfer_1:
  output result scope Andalucia_property_transfer.AndaluciaPropertyTransfer

scope Test_AndaluciaPropertyTransfer_1:
  definition result.property_transfer equals true
  definition result.right_creation equals false
  definition result.right_assignment equals false
  definition result.security_right equals false
  definition result.special_regime equals false
  definition result.liquidable_base equals $100,000.00
  assertion result.applicable = true
  assertion result.tax_charge = $7,000.00

#[test]
declaration scope Test_AndaluciaPropertyTransfer_2:
  output result scope Andalucia_property_transfer.AndaluciaPropertyTransfer

scope Test_AndaluciaPropertyTransfer_2:
  definition result.property_transfer equals false
  definition result.right_creation equals true
  definition result.right_assignment equals false
  definition result.security_right equals false
  definition result.special_regime equals false
  definition result.liquidable_base equals $1,000.00
  assertion result.applicable = true
  assertion result.tax_charge = $70.00

#[test]
declaration scope Test_AndaluciaPropertyTransfer_3:
  output result scope Andalucia_property_transfer.AndaluciaPropertyTransfer

scope Test_AndaluciaPropertyTransfer_3:
  definition result.property_transfer equals false
  definition result.right_creation equals false
  definition result.right_assignment equals true
  definition result.security_right equals false
  definition result.special_regime equals false
  definition result.liquidable_base equals $200.00
  assertion result.applicable = true
  assertion result.tax_charge = $14.00

#[test]
declaration scope Test_AndaluciaPropertyTransfer_4:
  output result scope Andalucia_property_transfer.AndaluciaPropertyTransfer

scope Test_AndaluciaPropertyTransfer_4:
  definition result.property_transfer equals false
  definition result.right_creation equals true
  definition result.right_assignment equals false
  definition result.security_right equals true
  definition result.special_regime equals false
  definition result.liquidable_base equals $100.00
  assertion result.applicable = false
  assertion result.tax_charge = $0.00

#[test]
declaration scope Test_AndaluciaPropertyTransfer_5:
  output result scope Andalucia_property_transfer.AndaluciaPropertyTransfer

scope Test_AndaluciaPropertyTransfer_5:
  definition result.property_transfer equals false
  definition result.right_creation equals false
  definition result.right_assignment equals true
  definition result.security_right equals true
  definition result.special_regime equals false
  definition result.liquidable_base equals $100.00
  assertion result.applicable = false
  assertion result.tax_charge = $0.00

#[test]
declaration scope Test_AndaluciaPropertyTransfer_6:
  output result scope Andalucia_property_transfer.AndaluciaPropertyTransfer

scope Test_AndaluciaPropertyTransfer_6:
  definition result.property_transfer equals true
  definition result.right_creation equals false
  definition result.right_assignment equals false
  definition result.security_right equals false
  definition result.special_regime equals true
  definition result.liquidable_base equals $100.00
  assertion result.applicable = false
  assertion result.tax_charge = $0.00

#[test]
declaration scope Test_AndaluciaPropertyTransfer_7:
  output result scope Andalucia_property_transfer.AndaluciaPropertyTransfer

scope Test_AndaluciaPropertyTransfer_7:
  definition result.property_transfer equals false
  definition result.right_creation equals false
  definition result.right_assignment equals false
  definition result.security_right equals false
  definition result.special_regime equals false
  definition result.liquidable_base equals $100.00
  assertion result.applicable = false
  assertion result.tax_charge = $0.00

#[test]
declaration scope Test_AndaluciaPropertyTransfer_8:
  output result scope Andalucia_property_transfer.AndaluciaPropertyTransfer

scope Test_AndaluciaPropertyTransfer_8:
  definition result.property_transfer equals true
  definition result.right_creation equals false
  definition result.right_assignment equals false
  definition result.security_right equals false
  definition result.special_regime equals false
  definition result.liquidable_base equals $0.00
  assertion result.applicable = true
  assertion result.tax_charge = $0.00
```
