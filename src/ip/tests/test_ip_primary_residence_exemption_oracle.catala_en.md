> Using Ip_primary_residence_exemption

# Oracle — W5-IP-05 (art. 4.9 LIP)

```catala
#[test]
declaration scope IpPrimaryResidenceExemption_zero_Oracle:
  output result scope Ip_primary_residence_exemption.IpPrimaryResidenceExemption

scope IpPrimaryResidenceExemption_zero_Oracle:
  definition result.primary_residence_value equals $0.00
  definition result.qualifies_as_primary_residence equals true
  assertion result.exempt_value = $0.00
  assertion result.taxable_value = $0.00

#[test]
declaration scope IpPrimaryResidenceExemption_cap_minus_cent_Oracle:
  output result scope Ip_primary_residence_exemption.IpPrimaryResidenceExemption

scope IpPrimaryResidenceExemption_cap_minus_cent_Oracle:
  definition result.primary_residence_value equals $299999.99
  definition result.qualifies_as_primary_residence equals true
  assertion result.exempt_value = $299999.99
  assertion result.taxable_value = $0.00

#[test]
declaration scope IpPrimaryResidenceExemption_at_cap_Oracle:
  output result scope Ip_primary_residence_exemption.IpPrimaryResidenceExemption

scope IpPrimaryResidenceExemption_at_cap_Oracle:
  definition result.primary_residence_value equals $300000.00
  definition result.qualifies_as_primary_residence equals true
  assertion result.exempt_value = $300000.00
  assertion result.taxable_value = $0.00

#[test]
declaration scope IpPrimaryResidenceExemption_cap_plus_cent_Oracle:
  output result scope Ip_primary_residence_exemption.IpPrimaryResidenceExemption

scope IpPrimaryResidenceExemption_cap_plus_cent_Oracle:
  definition result.primary_residence_value equals $300000.01
  definition result.qualifies_as_primary_residence equals true
  assertion result.exempt_value = $300000.00
  assertion result.taxable_value = $0.01

#[test]
declaration scope IpPrimaryResidenceExemption_nonqualifying_below_cap_Oracle:
  output result scope Ip_primary_residence_exemption.IpPrimaryResidenceExemption

scope IpPrimaryResidenceExemption_nonqualifying_below_cap_Oracle:
  definition result.primary_residence_value equals $299999.99
  definition result.qualifies_as_primary_residence equals false
  assertion result.exempt_value = $0.00
  assertion result.taxable_value = $299999.99

#[test]
declaration scope IpPrimaryResidenceExemption_nonqualifying_at_cap_Oracle:
  output result scope Ip_primary_residence_exemption.IpPrimaryResidenceExemption

scope IpPrimaryResidenceExemption_nonqualifying_at_cap_Oracle:
  definition result.primary_residence_value equals $300000.00
  definition result.qualifies_as_primary_residence equals false
  assertion result.exempt_value = $0.00
  assertion result.taxable_value = $300000.00

#[test]
declaration scope IpPrimaryResidenceExemption_nonqualifying_above_cap_Oracle:
  output result scope Ip_primary_residence_exemption.IpPrimaryResidenceExemption

scope IpPrimaryResidenceExemption_nonqualifying_above_cap_Oracle:
  definition result.primary_residence_value equals $300000.01
  definition result.qualifies_as_primary_residence equals false
  assertion result.exempt_value = $0.00
  assertion result.taxable_value = $300000.01

#[test]
declaration scope IpPrimaryResidenceExemption_negative_cent_Oracle:
  output result scope Ip_primary_residence_exemption.IpPrimaryResidenceExemption

scope IpPrimaryResidenceExemption_negative_cent_Oracle:
  definition result.primary_residence_value equals -$0.01
  definition result.qualifies_as_primary_residence equals true
  assertion result.exempt_value = -$0.01
  assertion result.taxable_value = $0.00

#[test]
declaration scope IpPrimaryResidenceExemption_positive_cent_Oracle:
  output result scope Ip_primary_residence_exemption.IpPrimaryResidenceExemption

scope IpPrimaryResidenceExemption_positive_cent_Oracle:
  definition result.primary_residence_value equals $0.01
  definition result.qualifies_as_primary_residence equals true
  assertion result.exempt_value = $0.01
  assertion result.taxable_value = $0.00
```
