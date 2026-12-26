> Using Ip_concessions_and_intangible_rights

# Tests (Coder) — W5-IP-14

```catala
#[test]
declaration scope Test_Concession_Value_Passed_Through:
  output result scope Ip_concessions_and_intangible_rights.IpConcessionsValue
scope Test_Concession_Value_Passed_Through:
  definition result.concession_value_per_itp equals $0.00
  assertion result.concessions_value = $0.00

#[test]
declaration scope Test_Concession_Negative_Value_Passed_Through:
  output result scope Ip_concessions_and_intangible_rights.IpConcessionsValue
scope Test_Concession_Negative_Value_Passed_Through:
  definition result.concession_value_per_itp equals -$0.01
  assertion result.concessions_value = -$0.01

#[test]
declaration scope Test_Acquired_Intangible_Rights_Not_Business_Affected:
  output result scope Ip_concessions_and_intangible_rights.IpAcquiredIntangibleRightsValue
scope Test_Acquired_Intangible_Rights_Not_Business_Affected:
  definition result.acquisition_value equals $250.00
  definition result.rights_affected_to_business equals false
  assertion result.acquired_intangible_rights_value = $250.00

#[test]
declaration scope Test_Acquired_Intangible_Rights_Business_Affected:
  output result scope Ip_concessions_and_intangible_rights.IpAcquiredIntangibleRightsValue
scope Test_Acquired_Intangible_Rights_Business_Affected:
  definition result.acquisition_value equals $250.00
  definition result.rights_affected_to_business equals true
  assertion result.acquired_intangible_rights_value = $0.00

#[test]
declaration scope Test_Concession_One_Cent_Above_Zero:
  output result scope Ip_concessions_and_intangible_rights.IpConcessionsValue
scope Test_Concession_One_Cent_Above_Zero:
  definition result.concession_value_per_itp equals $0.01
  assertion result.concessions_value = $0.01

```
