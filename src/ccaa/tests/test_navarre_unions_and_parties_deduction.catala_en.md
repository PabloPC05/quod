> Using Navarre_unions_and_parties_deduction

```catala
#[test]
declaration scope Test_W2NA29_Lab_0:
  output result scope Navarre_unions_and_parties_deduction.NavarreUnionAndPartyDeduction
scope Test_W2NA29_Lab_0:
  definition result.union_dues equals $0.00
  definition result.political_party_contributions equals $0.00
  definition result.dues_declared_by_the_organization equals true
  definition result.contributions_declared_by_the_party equals true
  assertion result.union_dues_deduction = $0.00
  assertion result.political_party_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA29_Lab_1:
  output result scope Navarre_unions_and_parties_deduction.NavarreUnionAndPartyDeduction
scope Test_W2NA29_Lab_1:
  definition result.union_dues equals $599.99
  definition result.political_party_contributions equals $599.99
  definition result.dues_declared_by_the_organization equals true
  definition result.contributions_declared_by_the_party equals true
  assertion result.union_dues_deduction = $90.00
  assertion result.political_party_deduction = $90.00
```

```catala
#[test]
declaration scope Test_W2NA29_Lab_2:
  output result scope Navarre_unions_and_parties_deduction.NavarreUnionAndPartyDeduction
scope Test_W2NA29_Lab_2:
  definition result.union_dues equals $600.00
  definition result.political_party_contributions equals $600.00
  definition result.dues_declared_by_the_organization equals true
  definition result.contributions_declared_by_the_party equals true
  assertion result.union_dues_deduction = $90.00
  assertion result.political_party_deduction = $90.00
```

```catala
#[test]
declaration scope Test_W2NA29_Lab_3:
  output result scope Navarre_unions_and_parties_deduction.NavarreUnionAndPartyDeduction
scope Test_W2NA29_Lab_3:
  definition result.union_dues equals $600.01
  definition result.political_party_contributions equals $600.01
  definition result.dues_declared_by_the_organization equals true
  definition result.contributions_declared_by_the_party equals true
  assertion result.union_dues_deduction = $90.00
  assertion result.political_party_deduction = $90.00
```

```catala
#[test]
declaration scope Test_W2NA29_Lab_4:
  output result scope Navarre_unions_and_parties_deduction.NavarreUnionAndPartyDeduction
scope Test_W2NA29_Lab_4:
  definition result.union_dues equals -$0.01
  definition result.political_party_contributions equals -$0.01
  definition result.dues_declared_by_the_organization equals true
  definition result.contributions_declared_by_the_party equals true
  assertion result.union_dues_deduction = $0.00
  assertion result.political_party_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA29_Lab_5:
  output result scope Navarre_unions_and_parties_deduction.NavarreUnionAndPartyDeduction
scope Test_W2NA29_Lab_5:
  definition result.union_dues equals $0.01
  definition result.political_party_contributions equals $0.01
  definition result.dues_declared_by_the_organization equals true
  definition result.contributions_declared_by_the_party equals true
  assertion result.union_dues_deduction = $0.00
  assertion result.political_party_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA29_Lab_6:
  output result scope Navarre_unions_and_parties_deduction.NavarreUnionAndPartyDeduction
scope Test_W2NA29_Lab_6:
  definition result.union_dues equals $601.00
  definition result.political_party_contributions equals $601.00
  definition result.dues_declared_by_the_organization equals true
  definition result.contributions_declared_by_the_party equals false
  assertion result.union_dues_deduction = $90.00
  assertion result.political_party_deduction = $0.00
```
