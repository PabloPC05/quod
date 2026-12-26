> Using Navarre_unions_and_parties_deduction

# Tests coder W2-NA-29

```catala
#[test]
declaration scope Test_NA29_Threshold:
  output result scope Navarre_unions_and_parties_deduction.NavarreUnionAndPartyDeduction
scope Test_NA29_Threshold:
  definition result.union_dues equals $600.00
  definition result.earns_employment_income equals true
  definition result.dues_declared_by_the_organization equals true
  definition result.political_party_contributions equals $600.01
  definition result.contributions_declared_by_the_party equals true
  assertion result.union_dues_deduction = $90.00
  assertion result.political_party_deduction = $90.00

#[test]
declaration scope Test_NA29_Negative:
  output result scope Navarre_unions_and_parties_deduction.NavarreUnionAndPartyDeduction
scope Test_NA29_Negative:
  definition result.union_dues equals -$1.00
  definition result.earns_employment_income equals true
  definition result.dues_declared_by_the_organization equals true
  definition result.political_party_contributions equals $0.00
  definition result.contributions_declared_by_the_party equals false
  assertion result.union_dues_deduction = $0.00
  assertion result.political_party_deduction = $0.00
```

```catala
#[test]
declaration scope Test_NA29_No_Employment_Income:
  output result scope Navarre_unions_and_parties_deduction.NavarreUnionAndPartyDeduction
scope Test_NA29_No_Employment_Income:
  definition result.union_dues equals $599.99
  definition result.earns_employment_income equals false
  definition result.dues_declared_by_the_organization equals true
  definition result.political_party_contributions equals $0.00
  definition result.contributions_declared_by_the_party equals false
  assertion result.union_dues_deduction = $0.00
  assertion result.political_party_deduction = $0.00
```
