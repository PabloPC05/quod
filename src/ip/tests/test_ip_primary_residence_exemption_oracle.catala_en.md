> Using Ip_primary_residence_exemption

# W5-IP-05 · Oracle · art. 4.9 LIP

```catala
#[test]
declaration scope Test_Ip_W5IP05_Oracle_Zero:
  home scope Ip_primary_residence_exemption.IpPrimaryResidenceExemption

scope Test_Ip_W5IP05_Oracle_Zero:
  definition home.primary_residence_value equals $0.00
  definition home.qualifies_as_primary_residence equals true
  assertion home.exempt_value = $0.00
  assertion home.taxable_value = $0.00
```

```catala
#[test]
declaration scope Test_Ip_W5IP05_Oracle_FirstCent:
  home scope Ip_primary_residence_exemption.IpPrimaryResidenceExemption

scope Test_Ip_W5IP05_Oracle_FirstCent:
  definition home.primary_residence_value equals $0.01
  definition home.qualifies_as_primary_residence equals true
  assertion home.exempt_value = $0.01
  assertion home.taxable_value = $0.00
```

```catala
#[test]
declaration scope Test_Ip_W5IP05_Oracle_Below:
  home scope Ip_primary_residence_exemption.IpPrimaryResidenceExemption

scope Test_Ip_W5IP05_Oracle_Below:
  definition home.primary_residence_value equals $299,999.99
  definition home.qualifies_as_primary_residence equals true
  assertion home.exempt_value = $299,999.99
  assertion home.taxable_value = $0.00
```

```catala
#[test]
declaration scope Test_Ip_W5IP05_Oracle_At:
  home scope Ip_primary_residence_exemption.IpPrimaryResidenceExemption

scope Test_Ip_W5IP05_Oracle_At:
  definition home.primary_residence_value equals $300,000.00
  definition home.qualifies_as_primary_residence equals true
  assertion home.exempt_value = $300,000.00
  assertion home.taxable_value = $0.00
```

```catala
#[test]
declaration scope Test_Ip_W5IP05_Oracle_Above:
  home scope Ip_primary_residence_exemption.IpPrimaryResidenceExemption

scope Test_Ip_W5IP05_Oracle_Above:
  definition home.primary_residence_value equals $300,000.01
  definition home.qualifies_as_primary_residence equals true
  assertion home.exempt_value = $300,000.00
  assertion home.taxable_value = $0.01
```

```catala
#[test]
declaration scope Test_Ip_W5IP05_Oracle_Excess:
  home scope Ip_primary_residence_exemption.IpPrimaryResidenceExemption

scope Test_Ip_W5IP05_Oracle_Excess:
  definition home.primary_residence_value equals $731,045.39
  definition home.qualifies_as_primary_residence equals true
  assertion home.exempt_value = $300,000.00
  assertion home.taxable_value = $431,045.39
```

```catala
#[test]
declaration scope Test_Ip_W5IP05_Oracle_OtherFirstCent:
  home scope Ip_primary_residence_exemption.IpPrimaryResidenceExemption

scope Test_Ip_W5IP05_Oracle_OtherFirstCent:
  definition home.primary_residence_value equals $0.01
  definition home.qualifies_as_primary_residence equals false
  assertion home.exempt_value = $0.00
  assertion home.taxable_value = $0.01
```

```catala
#[test]
declaration scope Test_Ip_W5IP05_Oracle_OtherBelow:
  home scope Ip_primary_residence_exemption.IpPrimaryResidenceExemption

scope Test_Ip_W5IP05_Oracle_OtherBelow:
  definition home.primary_residence_value equals $299,999.99
  definition home.qualifies_as_primary_residence equals false
  assertion home.exempt_value = $0.00
  assertion home.taxable_value = $299,999.99
```

```catala
#[test]
declaration scope Test_Ip_W5IP05_Oracle_OtherAt:
  home scope Ip_primary_residence_exemption.IpPrimaryResidenceExemption

scope Test_Ip_W5IP05_Oracle_OtherAt:
  definition home.primary_residence_value equals $300,000.00
  definition home.qualifies_as_primary_residence equals false
  assertion home.exempt_value = $0.00
  assertion home.taxable_value = $300,000.00
```

```catala
#[test]
declaration scope Test_Ip_W5IP05_Oracle_OtherAbove:
  home scope Ip_primary_residence_exemption.IpPrimaryResidenceExemption

scope Test_Ip_W5IP05_Oracle_OtherAbove:
  definition home.primary_residence_value equals $300,000.01
  definition home.qualifies_as_primary_residence equals false
  assertion home.exempt_value = $0.00
  assertion home.taxable_value = $300,000.01
```
