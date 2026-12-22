> Using Ip_primary_residence_exemption

```catala
#[test]
declaration scope Test_W5IP05_Lab_0:
  output result scope Ip_primary_residence_exemption.IpPrimaryResidenceExemption
scope Test_W5IP05_Lab_0:
  definition result.primary_residence_value equals $0.00
  definition result.qualifies_as_primary_residence equals true
  assertion result.exempt_value = $0.00
  assertion result.taxable_value = $0.00
```

```catala
#[test]
declaration scope Test_W5IP05_Lab_1:
  output result scope Ip_primary_residence_exemption.IpPrimaryResidenceExemption
scope Test_W5IP05_Lab_1:
  definition result.primary_residence_value equals $299,999.99
  definition result.qualifies_as_primary_residence equals true
  assertion result.exempt_value = $299,999.99
  assertion result.taxable_value = $0.00
```

```catala
#[test]
declaration scope Test_W5IP05_Lab_2:
  output result scope Ip_primary_residence_exemption.IpPrimaryResidenceExemption
scope Test_W5IP05_Lab_2:
  definition result.primary_residence_value equals $300,000.00
  definition result.qualifies_as_primary_residence equals true
  assertion result.exempt_value = $300,000.00
  assertion result.taxable_value = $0.00
```

```catala
#[test]
declaration scope Test_W5IP05_Lab_3:
  output result scope Ip_primary_residence_exemption.IpPrimaryResidenceExemption
scope Test_W5IP05_Lab_3:
  definition result.primary_residence_value equals $300,000.01
  definition result.qualifies_as_primary_residence equals true
  assertion result.exempt_value = $300,000.00
  assertion result.taxable_value = $0.01
```

```catala
#[test]
declaration scope Test_W5IP05_Lab_4:
  output result scope Ip_primary_residence_exemption.IpPrimaryResidenceExemption
scope Test_W5IP05_Lab_4:
  definition result.primary_residence_value equals -$0.01
  definition result.qualifies_as_primary_residence equals true
  assertion result.exempt_value = $0.00
  assertion result.taxable_value = -$0.01
```

```catala
#[test]
declaration scope Test_W5IP05_Lab_5:
  output result scope Ip_primary_residence_exemption.IpPrimaryResidenceExemption
scope Test_W5IP05_Lab_5:
  definition result.primary_residence_value equals $0.01
  definition result.qualifies_as_primary_residence equals true
  assertion result.exempt_value = $0.01
  assertion result.taxable_value = $0.00
```

```catala
#[test]
declaration scope Test_W5IP05_Lab_6:
  output result scope Ip_primary_residence_exemption.IpPrimaryResidenceExemption
scope Test_W5IP05_Lab_6:
  definition result.primary_residence_value equals $300,001.00
  definition result.qualifies_as_primary_residence equals false
  assertion result.exempt_value = $0.00
  assertion result.taxable_value = $300,001.00
```
