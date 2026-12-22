> Using Navarre_unions_and_parties_deduction

# W2-NA-29 · Oracle · arts. 62.6 y 62.8

```catala
#[test]
declaration scope Test_Navarre_W2NA29_Oracle_Zero:
  amount scope Navarre_unions_and_parties_deduction.NavarreUnionAndPartyDeduction

scope Test_Navarre_W2NA29_Oracle_Zero:
  definition amount.union_dues equals $0.00
  definition amount.dues_declared_by_the_organization equals true
  definition amount.political_party_contributions equals $0.00
  definition amount.contributions_declared_by_the_party equals true
  assertion amount.union_dues_deduction = $0.00
  assertion amount.political_party_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Navarre_W2NA29_Oracle_FirstCent:
  amount scope Navarre_unions_and_parties_deduction.NavarreUnionAndPartyDeduction

scope Test_Navarre_W2NA29_Oracle_FirstCent:
  definition amount.union_dues equals $0.01
  definition amount.dues_declared_by_the_organization equals true
  definition amount.political_party_contributions equals $0.01
  definition amount.contributions_declared_by_the_party equals true
  assertion amount.union_dues_deduction = $0.00
  assertion amount.political_party_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Navarre_W2NA29_Oracle_Below:
  amount scope Navarre_unions_and_parties_deduction.NavarreUnionAndPartyDeduction

scope Test_Navarre_W2NA29_Oracle_Below:
  definition amount.union_dues equals $599.99
  definition amount.dues_declared_by_the_organization equals true
  definition amount.political_party_contributions equals $599.99
  definition amount.contributions_declared_by_the_party equals true
  assertion amount.union_dues_deduction = $90.00
  assertion amount.political_party_deduction = $90.00
```

```catala
#[test]
declaration scope Test_Navarre_W2NA29_Oracle_At:
  amount scope Navarre_unions_and_parties_deduction.NavarreUnionAndPartyDeduction

scope Test_Navarre_W2NA29_Oracle_At:
  definition amount.union_dues equals $600.00
  definition amount.dues_declared_by_the_organization equals true
  definition amount.political_party_contributions equals $600.00
  definition amount.contributions_declared_by_the_party equals true
  assertion amount.union_dues_deduction = $90.00
  assertion amount.political_party_deduction = $90.00
```

```catala
#[test]
declaration scope Test_Navarre_W2NA29_Oracle_Above:
  amount scope Navarre_unions_and_parties_deduction.NavarreUnionAndPartyDeduction

scope Test_Navarre_W2NA29_Oracle_Above:
  definition amount.union_dues equals $600.01
  definition amount.dues_declared_by_the_organization equals true
  definition amount.political_party_contributions equals $600.01
  definition amount.contributions_declared_by_the_party equals true
  assertion amount.union_dues_deduction = $90.00
  assertion amount.political_party_deduction = $90.00
```

```catala
#[test]
declaration scope Test_Navarre_W2NA29_Oracle_Separate:
  amount scope Navarre_unions_and_parties_deduction.NavarreUnionAndPartyDeduction

scope Test_Navarre_W2NA29_Oracle_Separate:
  definition amount.union_dues equals $810.00
  definition amount.dues_declared_by_the_organization equals true
  definition amount.political_party_contributions equals $250.00
  definition amount.contributions_declared_by_the_party equals true
  assertion amount.union_dues_deduction = $90.00
  assertion amount.political_party_deduction = $37.50
```

```catala
#[test]
declaration scope Test_Navarre_W2NA29_Oracle_SeparateParty:
  amount scope Navarre_unions_and_parties_deduction.NavarreUnionAndPartyDeduction

scope Test_Navarre_W2NA29_Oracle_SeparateParty:
  definition amount.union_dues equals $119.96
  definition amount.dues_declared_by_the_organization equals true
  definition amount.political_party_contributions equals $980.00
  definition amount.contributions_declared_by_the_party equals true
  assertion amount.union_dues_deduction = $17.99
  assertion amount.political_party_deduction = $90.00
```

```catala
#[test]
declaration scope Test_Navarre_W2NA29_Oracle_UnionOnly:
  amount scope Navarre_unions_and_parties_deduction.NavarreUnionAndPartyDeduction

scope Test_Navarre_W2NA29_Oracle_UnionOnly:
  definition amount.union_dues equals $200.00
  definition amount.dues_declared_by_the_organization equals true
  definition amount.political_party_contributions equals $300.00
  definition amount.contributions_declared_by_the_party equals false
  assertion amount.union_dues_deduction = $30.00
  assertion amount.political_party_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Navarre_W2NA29_Oracle_PartyOnly:
  amount scope Navarre_unions_and_parties_deduction.NavarreUnionAndPartyDeduction

scope Test_Navarre_W2NA29_Oracle_PartyOnly:
  definition amount.union_dues equals $200.00
  definition amount.dues_declared_by_the_organization equals false
  definition amount.political_party_contributions equals $300.00
  definition amount.contributions_declared_by_the_party equals true
  assertion amount.union_dues_deduction = $0.00
  assertion amount.political_party_deduction = $45.00
```

```catala
#[test]
declaration scope Test_Navarre_W2NA29_Oracle_Neither:
  amount scope Navarre_unions_and_parties_deduction.NavarreUnionAndPartyDeduction

scope Test_Navarre_W2NA29_Oracle_Neither:
  definition amount.union_dues equals $900.00
  definition amount.dues_declared_by_the_organization equals false
  definition amount.political_party_contributions equals $900.00
  definition amount.contributions_declared_by_the_party equals false
  assertion amount.union_dues_deduction = $0.00
  assertion amount.political_party_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Navarre_W2NA29_Oracle_NegativeUnion:
  amount scope Navarre_unions_and_parties_deduction.NavarreUnionAndPartyDeduction

scope Test_Navarre_W2NA29_Oracle_NegativeUnion:
  definition amount.union_dues equals -$100.00
  definition amount.dues_declared_by_the_organization equals true
  definition amount.political_party_contributions equals $150.00
  definition amount.contributions_declared_by_the_party equals true
  assertion amount.union_dues_deduction = $0.00
  assertion amount.political_party_deduction = $22.50
```

```catala
#[test]
declaration scope Test_Navarre_W2NA29_Oracle_NegativeParty:
  amount scope Navarre_unions_and_parties_deduction.NavarreUnionAndPartyDeduction

scope Test_Navarre_W2NA29_Oracle_NegativeParty:
  definition amount.union_dues equals $80.00
  definition amount.dues_declared_by_the_organization equals true
  definition amount.political_party_contributions equals -$17.00
  definition amount.contributions_declared_by_the_party equals true
  assertion amount.union_dues_deduction = $12.00
  assertion amount.political_party_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Navarre_W2NA29_Oracle_HalfCent:
  amount scope Navarre_unions_and_parties_deduction.NavarreUnionAndPartyDeduction

scope Test_Navarre_W2NA29_Oracle_HalfCent:
  definition amount.union_dues equals $0.30
  definition amount.dues_declared_by_the_organization equals true
  definition amount.political_party_contributions equals $0.10
  definition amount.contributions_declared_by_the_party equals true
  assertion amount.union_dues_deduction = $0.05
  assertion amount.political_party_deduction = $0.02
```

```catala
#[test]
declaration scope Test_Navarre_W2NA29_Oracle_NearCap:
  amount scope Navarre_unions_and_parties_deduction.NavarreUnionAndPartyDeduction

scope Test_Navarre_W2NA29_Oracle_NearCap:
  definition amount.union_dues equals $599.96
  definition amount.dues_declared_by_the_organization equals true
  definition amount.political_party_contributions equals $599.97
  definition amount.contributions_declared_by_the_party equals true
  assertion amount.union_dues_deduction = $89.99
  assertion amount.political_party_deduction = $90.00
```
