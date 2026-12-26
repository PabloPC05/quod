> Using Ip_concessions_and_intangible_rights

```catala
#[test]
declaration scope TestIpConcessionZeroBoundary_Oracle:
  output computation content Ip_concessions_and_intangible_rights.IpConcessionsValue
scope TestIpConcessionZeroBoundary_Oracle:
  definition computation equals output of Ip_concessions_and_intangible_rights.IpConcessionsValue with {
    -- concession_value_per_itp: $0
  }
  assertion (computation.concessions_value = $0)

#[test]
declaration scope TestIpConcessionNegativeCentBoundary_Oracle:
  output computation content Ip_concessions_and_intangible_rights.IpConcessionsValue
scope TestIpConcessionNegativeCentBoundary_Oracle:
  definition computation equals output of Ip_concessions_and_intangible_rights.IpConcessionsValue with {
    -- concession_value_per_itp: -$0.01
  }
  assertion (computation.concessions_value = -$0.01)

#[test]
declaration scope TestIpConcessionPositiveCentBoundary_Oracle:
  output computation content Ip_concessions_and_intangible_rights.IpConcessionsValue
scope TestIpConcessionPositiveCentBoundary_Oracle:
  definition computation equals output of Ip_concessions_and_intangible_rights.IpConcessionsValue with {
    -- concession_value_per_itp: $0.01
  }
  assertion (computation.concessions_value = $0.01)

#[test]
declaration scope TestIpConcessionZeroThresholdExact_Oracle:
  output computation content Ip_concessions_and_intangible_rights.IpConcessionsValue
scope TestIpConcessionZeroThresholdExact_Oracle:
  definition computation equals output of Ip_concessions_and_intangible_rights.IpConcessionsValue with {
    -- concession_value_per_itp: $0
  }
  assertion (computation.concessions_value = $0)

#[test]
declaration scope TestIpAcquiredIntangibleRightsValue_Oracle:
  output computation content Ip_concessions_and_intangible_rights.IpAcquiredIntangibleRightsValue
scope TestIpAcquiredIntangibleRightsValue_Oracle:
  definition computation equals output of Ip_concessions_and_intangible_rights.IpAcquiredIntangibleRightsValue with {
    -- acquisition_value: $2,345.67
    -- rights_affected_to_business: false
  }
  assertion (computation.acquired_intangible_rights_value = $2,345.67)
```
