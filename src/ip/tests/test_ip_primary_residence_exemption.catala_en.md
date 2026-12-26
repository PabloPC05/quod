> Module Test_Ip_primary_residence_exemption
> Using Ip_primary_residence_exemption

# Tests (Coder) — W5-IP-05 Exención de la vivienda habitual hasta 300.000 euros (art. 4.9)

```catala
#[test]
declaration scope Test_W5IP05_Zero_Boundary_0:
  output result scope Ip_primary_residence_exemption.IpPrimaryResidenceExemption

scope Test_W5IP05_Zero_Boundary_0:
  definition result.primary_residence_value equals -$0.01
  definition result.qualifies_as_primary_residence equals true
  assertion result.exempt_value = -$0.01
  assertion result.taxable_value = $0.00

#[test]
declaration scope Test_W5IP05_Zero_Boundary_1:
  output result scope Ip_primary_residence_exemption.IpPrimaryResidenceExemption

scope Test_W5IP05_Zero_Boundary_1:
  definition result.primary_residence_value equals $0.00
  definition result.qualifies_as_primary_residence equals true
  assertion result.exempt_value = $0.00
  assertion result.taxable_value = $0.00

#[test]
declaration scope Test_W5IP05_Zero_Boundary_2:
  output result scope Ip_primary_residence_exemption.IpPrimaryResidenceExemption

scope Test_W5IP05_Zero_Boundary_2:
  definition result.primary_residence_value equals $0.01
  definition result.qualifies_as_primary_residence equals true
  assertion result.exempt_value = $0.01
  assertion result.taxable_value = $0.00

#[test]
declaration scope Test_W5IP05_Residence_Cap_0:
  output result scope Ip_primary_residence_exemption.IpPrimaryResidenceExemption

scope Test_W5IP05_Residence_Cap_0:
  definition result.primary_residence_value equals $299,999.99
  definition result.qualifies_as_primary_residence equals true
  assertion result.exempt_value = $299,999.99
  assertion result.taxable_value = $0.00

#[test]
declaration scope Test_W5IP05_Residence_Cap_1:
  output result scope Ip_primary_residence_exemption.IpPrimaryResidenceExemption

scope Test_W5IP05_Residence_Cap_1:
  definition result.primary_residence_value equals $300,000.00
  definition result.qualifies_as_primary_residence equals true
  assertion result.exempt_value = $300,000.00
  assertion result.taxable_value = $0.00

#[test]
declaration scope Test_W5IP05_Residence_Cap_2:
  output result scope Ip_primary_residence_exemption.IpPrimaryResidenceExemption

scope Test_W5IP05_Residence_Cap_2:
  definition result.primary_residence_value equals $300,000.01
  definition result.qualifies_as_primary_residence equals true
  assertion result.exempt_value = $300,000.00
  assertion result.taxable_value = $0.01

#[test]
declaration scope Test_W5IP05_Not_Qualifying:
  output result scope Ip_primary_residence_exemption.IpPrimaryResidenceExemption

scope Test_W5IP05_Not_Qualifying:
  definition result.primary_residence_value equals $300,000.00
  definition result.qualifies_as_primary_residence equals false
  assertion result.exempt_value = $0.00
  assertion result.taxable_value = $300,000.00
```
