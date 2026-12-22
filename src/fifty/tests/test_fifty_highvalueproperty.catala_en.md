> Using Fifty_highvalueproperty

```catala
#[test]
declaration scope Test_FiftyHighValueProperty_0:
  output result scope Fifty_highvalueproperty.FiftyHighValueProperty
scope Test_FiftyHighValueProperty_0:
  definition result.taxable_base equals $0.00
  definition result.first_copy equals true
  definition result.qualifying_property_right equals true
  definition result.real_value equals $1,000,000.00
  definition result.declared_value equals $0.00
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyHighValueProperty_1:
  output result scope Fifty_highvalueproperty.FiftyHighValueProperty
scope Test_FiftyHighValueProperty_1:
  definition result.taxable_base equals $0.01
  definition result.first_copy equals true
  definition result.qualifying_property_right equals true
  definition result.real_value equals $1,000,000.00
  definition result.declared_value equals $0.00
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyHighValueProperty_2:
  output result scope Fifty_highvalueproperty.FiftyHighValueProperty
scope Test_FiftyHighValueProperty_2:
  definition result.taxable_base equals $100.50
  definition result.first_copy equals true
  definition result.qualifying_property_right equals true
  definition result.real_value equals $1,000,000.00
  definition result.declared_value equals $0.00
  assertion result.tax_amount = $2.01
```

```catala
#[test]
declaration scope Test_FiftyHighValueProperty_3:
  output result scope Fifty_highvalueproperty.FiftyHighValueProperty
scope Test_FiftyHighValueProperty_3:
  definition result.taxable_base equals $1,234.56
  definition result.first_copy equals true
  definition result.qualifying_property_right equals true
  definition result.real_value equals $1,000,000.00
  definition result.declared_value equals $0.00
  assertion result.tax_amount = $24.69
```

```catala
#[test]
declaration scope Test_FiftyHighValueProperty_4:
  output result scope Fifty_highvalueproperty.FiftyHighValueProperty
scope Test_FiftyHighValueProperty_4:
  definition result.taxable_base equals $100.00
  definition result.first_copy equals false
  definition result.qualifying_property_right equals false
  definition result.real_value equals $1,000,000.00
  definition result.declared_value equals $0.00
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyHighValueProperty_5:
  output result scope Fifty_highvalueproperty.FiftyHighValueProperty
scope Test_FiftyHighValueProperty_5:
  definition result.taxable_base equals $100.00
  definition result.first_copy equals true
  definition result.qualifying_property_right equals true
  definition result.real_value equals $0.00
  definition result.declared_value equals $0.00
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyHighValueProperty_6:
  output result scope Fifty_highvalueproperty.FiftyHighValueProperty
scope Test_FiftyHighValueProperty_6:
  definition result.taxable_base equals $100.00
  definition result.first_copy equals true
  definition result.qualifying_property_right equals true
  definition result.real_value equals $999,999.99
  definition result.declared_value equals $0.00
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyHighValueProperty_7:
  output result scope Fifty_highvalueproperty.FiftyHighValueProperty
scope Test_FiftyHighValueProperty_7:
  definition result.taxable_base equals $100.00
  definition result.first_copy equals true
  definition result.qualifying_property_right equals true
  definition result.real_value equals $1,000,000.00
  definition result.declared_value equals $0.00
  assertion result.tax_amount = $2.00
```

```catala
#[test]
declaration scope Test_FiftyHighValueProperty_8:
  output result scope Fifty_highvalueproperty.FiftyHighValueProperty
scope Test_FiftyHighValueProperty_8:
  definition result.taxable_base equals $100.00
  definition result.first_copy equals true
  definition result.qualifying_property_right equals true
  definition result.real_value equals $1,000,000.01
  definition result.declared_value equals $0.00
  assertion result.tax_amount = $2.00
```

```catala
#[test]
declaration scope Test_FiftyHighValueProperty_9:
  output result scope Fifty_highvalueproperty.FiftyHighValueProperty
scope Test_FiftyHighValueProperty_9:
  definition result.taxable_base equals $100.00
  definition result.first_copy equals true
  definition result.qualifying_property_right equals true
  definition result.real_value equals $0.00
  definition result.declared_value equals $0.00
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyHighValueProperty_10:
  output result scope Fifty_highvalueproperty.FiftyHighValueProperty
scope Test_FiftyHighValueProperty_10:
  definition result.taxable_base equals $100.00
  definition result.first_copy equals true
  definition result.qualifying_property_right equals true
  definition result.real_value equals $0.00
  definition result.declared_value equals $999,999.99
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyHighValueProperty_11:
  output result scope Fifty_highvalueproperty.FiftyHighValueProperty
scope Test_FiftyHighValueProperty_11:
  definition result.taxable_base equals $100.00
  definition result.first_copy equals true
  definition result.qualifying_property_right equals true
  definition result.real_value equals $0.00
  definition result.declared_value equals $1,000,000.00
  assertion result.tax_amount = $2.00
```

```catala
#[test]
declaration scope Test_FiftyHighValueProperty_12:
  output result scope Fifty_highvalueproperty.FiftyHighValueProperty
scope Test_FiftyHighValueProperty_12:
  definition result.taxable_base equals $100.00
  definition result.first_copy equals true
  definition result.qualifying_property_right equals true
  definition result.real_value equals $0.00
  definition result.declared_value equals $1,000,000.01
  assertion result.tax_amount = $2.00
```
