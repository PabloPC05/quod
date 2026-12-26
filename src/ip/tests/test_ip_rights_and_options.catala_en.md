> Using Ip_rights_and_options

# Tests (Coder) — W5-IP-13

```catala
#[test]
declaration scope Test_Rights_Values_Are_Passed_Through:
  output result scope Ip_rights_and_options.IpRightsAndOptionsValue
scope Test_Rights_Values_Are_Passed_Through:
  definition result.usufruct_value_per_itp equals $1,250.00
  definition result.nude_property_value_per_itp equals $2,500.00
  definition result.underlying_asset_value equals $10,000.00
  definition result.option_value_per_itp equals $0.00
  assertion result.rights_value = $3,750.00
  assertion result.options_value = $0.00

#[test]
declaration scope Test_Rights_At_Zero:
  output result scope Ip_rights_and_options.IpRightsAndOptionsValue
scope Test_Rights_At_Zero:
  definition result.usufruct_value_per_itp equals $0.00
  definition result.nude_property_value_per_itp equals $0.00
  definition result.underlying_asset_value equals $0.00
  definition result.option_value_per_itp equals $0.00
  assertion result.rights_value = $0.00
  assertion result.options_value = $0.00

#[test]
declaration scope Test_Rights_Negative_Passthrough:
  output result scope Ip_rights_and_options.IpRightsAndOptionsValue
scope Test_Rights_Negative_Passthrough:
  definition result.usufruct_value_per_itp equals -$0.01
  definition result.nude_property_value_per_itp equals $0.00
  definition result.underlying_asset_value equals $100.00
  definition result.option_value_per_itp equals -$0.01
  assertion result.rights_value = -$0.01
  assertion result.options_value = -$0.01

#[test]
declaration scope Test_Rights_One_Cent_Above_Zero:
  output result scope Ip_rights_and_options.IpRightsAndOptionsValue
scope Test_Rights_One_Cent_Above_Zero:
  definition result.usufruct_value_per_itp equals $0.01
  definition result.nude_property_value_per_itp equals $0.00
  definition result.underlying_asset_value equals $0.01
  definition result.option_value_per_itp equals $0.01
  assertion result.rights_value = $0.01
  assertion result.options_value = $0.01

```
