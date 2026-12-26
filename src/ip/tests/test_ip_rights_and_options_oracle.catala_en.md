> Using Ip_rights_and_options

```catala
#[test]
declaration scope TestIpRightsZeroBoundary_Oracle:
  output computation content Ip_rights_and_options.IpRightsAndOptionsValue
scope TestIpRightsZeroBoundary_Oracle:
  definition computation equals output of Ip_rights_and_options.IpRightsAndOptionsValue with {
    -- usufruct_value_per_itp: $0
    -- nude_property_value_per_itp: $0
    -- underlying_asset_value: $0
    -- option_value_per_itp: $0
  }
  assertion (computation.rights_value = $0)
  assertion (computation.options_value = $0)

#[test]
declaration scope TestIpRightsNegativeCentBoundary_Oracle:
  output computation content Ip_rights_and_options.IpRightsAndOptionsValue
scope TestIpRightsNegativeCentBoundary_Oracle:
  definition computation equals output of Ip_rights_and_options.IpRightsAndOptionsValue with {
    -- usufruct_value_per_itp: -$0.01
    -- nude_property_value_per_itp: $0
    -- underlying_asset_value: $0
    -- option_value_per_itp: -$0.01
  }
  assertion (computation.rights_value = -$0.01)
  assertion (computation.options_value = -$0.01)

#[test]
declaration scope TestIpRightsPositiveCentBoundary_Oracle:
  output computation content Ip_rights_and_options.IpRightsAndOptionsValue
scope TestIpRightsPositiveCentBoundary_Oracle:
  definition computation equals output of Ip_rights_and_options.IpRightsAndOptionsValue with {
    -- usufruct_value_per_itp: $0.01
    -- nude_property_value_per_itp: $0
    -- underlying_asset_value: $0
    -- option_value_per_itp: $0.01
  }
  assertion (computation.rights_value = $0.01)
  assertion (computation.options_value = $0.01)

#[test]
declaration scope TestIpRightsZeroThresholdExact_Oracle:
  output computation content Ip_rights_and_options.IpRightsAndOptionsValue
scope TestIpRightsZeroThresholdExact_Oracle:
  definition computation equals output of Ip_rights_and_options.IpRightsAndOptionsValue with {
    -- usufruct_value_per_itp: $0
    -- nude_property_value_per_itp: $0
    -- underlying_asset_value: $0
    -- option_value_per_itp: $0
  }
  assertion (computation.rights_value = $0)
  assertion (computation.options_value = $0)

#[test]
declaration scope TestIpContractOptionValue_Oracle:
  output computation content Ip_rights_and_options.IpRightsAndOptionsValue
scope TestIpContractOptionValue_Oracle:
  definition computation equals output of Ip_rights_and_options.IpRightsAndOptionsValue with {
    -- usufruct_value_per_itp: $250
    -- nude_property_value_per_itp: $500
    -- underlying_asset_value: $10,000
    -- option_value_per_itp: $750.25
  }
  assertion (computation.options_value = $750.25)
```
