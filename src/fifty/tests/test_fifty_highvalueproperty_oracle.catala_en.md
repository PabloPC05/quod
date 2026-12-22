> Using Fifty_highvalueproperty

```catala
#[test]
declaration scope OracleFiftyHighValuePropertyCase1:
  result scope Fifty_highvalueproperty.FiftyHighValueProperty

scope OracleFiftyHighValuePropertyCase1:
  definition result.taxable_base equals $12,345.67
  definition result.first_copy equals true
  definition result.qualifying_property_right equals true
  definition result.real_value equals $0.00
  definition result.declared_value equals $0.01
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyHighValuePropertyCase2:
  result scope Fifty_highvalueproperty.FiftyHighValueProperty

scope OracleFiftyHighValuePropertyCase2:
  definition result.taxable_base equals $12,345.67
  definition result.first_copy equals true
  definition result.qualifying_property_right equals true
  definition result.real_value equals $0.01
  definition result.declared_value equals $0.00
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyHighValuePropertyCase3:
  result scope Fifty_highvalueproperty.FiftyHighValueProperty

scope OracleFiftyHighValuePropertyCase3:
  definition result.taxable_base equals $12,345.67
  definition result.first_copy equals true
  definition result.qualifying_property_right equals true
  definition result.real_value equals $999,999.99
  definition result.declared_value equals $0.01
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyHighValuePropertyCase4:
  result scope Fifty_highvalueproperty.FiftyHighValueProperty

scope OracleFiftyHighValuePropertyCase4:
  definition result.taxable_base equals $12,345.67
  definition result.first_copy equals true
  definition result.qualifying_property_right equals true
  definition result.real_value equals $0.01
  definition result.declared_value equals $999,999.99
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyHighValuePropertyCase5:
  result scope Fifty_highvalueproperty.FiftyHighValueProperty

scope OracleFiftyHighValuePropertyCase5:
  definition result.taxable_base equals $12,345.67
  definition result.first_copy equals true
  definition result.qualifying_property_right equals true
  definition result.real_value equals $1,000,000.00
  definition result.declared_value equals $0.01
  assertion result.tax_amount = $246.91

#[test]
declaration scope OracleFiftyHighValuePropertyCase6:
  result scope Fifty_highvalueproperty.FiftyHighValueProperty

scope OracleFiftyHighValuePropertyCase6:
  definition result.taxable_base equals $12,345.67
  definition result.first_copy equals true
  definition result.qualifying_property_right equals true
  definition result.real_value equals $0.01
  definition result.declared_value equals $1,000,000.00
  assertion result.tax_amount = $246.91

#[test]
declaration scope OracleFiftyHighValuePropertyCase7:
  result scope Fifty_highvalueproperty.FiftyHighValueProperty

scope OracleFiftyHighValuePropertyCase7:
  definition result.taxable_base equals $12,345.67
  definition result.first_copy equals true
  definition result.qualifying_property_right equals true
  definition result.real_value equals $1,000,000.01
  definition result.declared_value equals $0.01
  assertion result.tax_amount = $246.91

#[test]
declaration scope OracleFiftyHighValuePropertyCase8:
  result scope Fifty_highvalueproperty.FiftyHighValueProperty

scope OracleFiftyHighValuePropertyCase8:
  definition result.taxable_base equals $12,345.67
  definition result.first_copy equals true
  definition result.qualifying_property_right equals true
  definition result.real_value equals $0.01
  definition result.declared_value equals $1,000,000.01
  assertion result.tax_amount = $246.91

#[test]
declaration scope OracleFiftyHighValuePropertyCase9:
  result scope Fifty_highvalueproperty.FiftyHighValueProperty

scope OracleFiftyHighValuePropertyCase9:
  definition result.taxable_base equals $12,345.67
  definition result.first_copy equals true
  definition result.qualifying_property_right equals true
  definition result.real_value equals $1,000,000.00
  definition result.declared_value equals $1,000,000.00
  assertion result.tax_amount = $246.91

#[test]
declaration scope OracleFiftyHighValuePropertyCase10:
  result scope Fifty_highvalueproperty.FiftyHighValueProperty

scope OracleFiftyHighValuePropertyCase10:
  definition result.taxable_base equals $12,345.67
  definition result.first_copy equals false
  definition result.qualifying_property_right equals true
  definition result.real_value equals $1,000,000.00
  definition result.declared_value equals $1,000,000.00
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyHighValuePropertyCase11:
  result scope Fifty_highvalueproperty.FiftyHighValueProperty

scope OracleFiftyHighValuePropertyCase11:
  definition result.taxable_base equals $12,345.67
  definition result.first_copy equals true
  definition result.qualifying_property_right equals false
  definition result.real_value equals $1,000,000.00
  definition result.declared_value equals $1,000,000.00
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyHighValuePropertyCase12:
  result scope Fifty_highvalueproperty.FiftyHighValueProperty

scope OracleFiftyHighValuePropertyCase12:
  definition result.taxable_base equals $0.00
  definition result.first_copy equals true
  definition result.qualifying_property_right equals true
  definition result.real_value equals $1,000,000.00
  definition result.declared_value equals $0.01
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyHighValuePropertyCase13:
  result scope Fifty_highvalueproperty.FiftyHighValueProperty

scope OracleFiftyHighValuePropertyCase13:
  definition result.taxable_base equals $0.01
  definition result.first_copy equals true
  definition result.qualifying_property_right equals true
  definition result.real_value equals $1,000,000.00
  definition result.declared_value equals $0.01
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyHighValuePropertyCase14:
  result scope Fifty_highvalueproperty.FiftyHighValueProperty

scope OracleFiftyHighValuePropertyCase14:
  definition result.taxable_base equals $0.24
  definition result.first_copy equals true
  definition result.qualifying_property_right equals true
  definition result.real_value equals $1,000,000.00
  definition result.declared_value equals $0.01
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyHighValuePropertyCase15:
  result scope Fifty_highvalueproperty.FiftyHighValueProperty

scope OracleFiftyHighValuePropertyCase15:
  definition result.taxable_base equals $0.25
  definition result.first_copy equals true
  definition result.qualifying_property_right equals true
  definition result.real_value equals $1,000,000.00
  definition result.declared_value equals $0.01
  assertion result.tax_amount = $0.01

#[test]
declaration scope OracleFiftyHighValuePropertyCase16:
  result scope Fifty_highvalueproperty.FiftyHighValueProperty

scope OracleFiftyHighValuePropertyCase16:
  definition result.taxable_base equals $0.26
  definition result.first_copy equals true
  definition result.qualifying_property_right equals true
  definition result.real_value equals $1,000,000.00
  definition result.declared_value equals $0.01
  assertion result.tax_amount = $0.01

#[test]
declaration scope OracleFiftyHighValuePropertyCase17:
  result scope Fifty_highvalueproperty.FiftyHighValueProperty

scope OracleFiftyHighValuePropertyCase17:
  definition result.taxable_base equals $100.00
  definition result.first_copy equals true
  definition result.qualifying_property_right equals true
  definition result.real_value equals $1,000,000.00
  definition result.declared_value equals $0.01
  assertion result.tax_amount = $2.00

```
