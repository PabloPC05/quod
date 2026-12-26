> Using Navarre_unions_and_parties_deduction

# Tests (Oracle) — W2-NA-29 Cuotas sindicales y aportaciones a partidos (Navarra)

```catala
#[test]
declaration scope Test_W2NA_29_Bases_1_Oracle:
  output result scope Navarre_unions_and_parties_deduction.NavarreUnionAndPartyDeduction


scope Test_W2NA_29_Bases_1_Oracle:
  # Frontera del tope de base de 600 euros del art. 62.6 y 62.8: base $0.00; el 15 por 100 da $0.00 tras aplicar el límite.
  definition result.union_dues equals $0.00
  definition result.earns_employment_income equals true
  definition result.dues_declared_by_the_organization equals true
  definition result.political_party_contributions equals $0.00
  definition result.contributions_declared_by_the_party equals true
  assertion result.union_dues_deduction = $0.00
  assertion result.political_party_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA_29_Bases_2_Oracle:
  output result scope Navarre_unions_and_parties_deduction.NavarreUnionAndPartyDeduction


scope Test_W2NA_29_Bases_2_Oracle:
  # Frontera del tope de base de 600 euros del art. 62.6 y 62.8: base $599.99; el 15 por 100 da $90.00 tras aplicar el límite.
  definition result.union_dues equals $599.99
  definition result.earns_employment_income equals true
  definition result.dues_declared_by_the_organization equals true
  definition result.political_party_contributions equals $599.99
  definition result.contributions_declared_by_the_party equals true
  assertion result.union_dues_deduction = $90.00
  assertion result.political_party_deduction = $90.00
```

```catala
#[test]
declaration scope Test_W2NA_29_Bases_3_Oracle:
  output result scope Navarre_unions_and_parties_deduction.NavarreUnionAndPartyDeduction


scope Test_W2NA_29_Bases_3_Oracle:
  # Frontera del tope de base de 600 euros del art. 62.6 y 62.8: base $600.00; el 15 por 100 da $90.00 tras aplicar el límite.
  definition result.union_dues equals $600.00
  definition result.earns_employment_income equals true
  definition result.dues_declared_by_the_organization equals true
  definition result.political_party_contributions equals $600.00
  definition result.contributions_declared_by_the_party equals true
  assertion result.union_dues_deduction = $90.00
  assertion result.political_party_deduction = $90.00
```

```catala
#[test]
declaration scope Test_W2NA_29_Bases_4_Oracle:
  output result scope Navarre_unions_and_parties_deduction.NavarreUnionAndPartyDeduction


scope Test_W2NA_29_Bases_4_Oracle:
  # Frontera del tope de base de 600 euros del art. 62.6 y 62.8: base $600.01; el 15 por 100 da $90.00 tras aplicar el límite.
  definition result.union_dues equals $600.01
  definition result.earns_employment_income equals true
  definition result.dues_declared_by_the_organization equals true
  definition result.political_party_contributions equals $600.01
  definition result.contributions_declared_by_the_party equals true
  assertion result.union_dues_deduction = $90.00
  assertion result.political_party_deduction = $90.00
```

```catala
#[test]
declaration scope Test_W2NA_29_Declaration_Not_Provided_Oracle:
  output result scope Navarre_unions_and_parties_deduction.NavarreUnionAndPartyDeduction


scope Test_W2NA_29_Declaration_Not_Provided_Oracle:
  # Arts. 62.6 y 62.8 condicionan ambas deducciones a que las cuotas consten en las declaraciones presentadas por la organización.
  definition result.union_dues equals $600.00
  definition result.earns_employment_income equals true
  definition result.dues_declared_by_the_organization equals false
  definition result.political_party_contributions equals $600.00
  definition result.contributions_declared_by_the_party equals false
  assertion result.union_dues_deduction = $0.00
  assertion result.political_party_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA_29_Negative_Amounts_Oracle:
  output result scope Navarre_unions_and_parties_deduction.NavarreUnionAndPartyDeduction


scope Test_W2NA_29_Negative_Amounts_Oracle:
  # Clase negative_money: una cuota o aportación negativa no es un importe satisfecho y no genera base deducible.
  definition result.union_dues equals -$1.00
  definition result.earns_employment_income equals true
  definition result.dues_declared_by_the_organization equals true
  definition result.political_party_contributions equals -$1.00
  definition result.contributions_declared_by_the_party equals true
  assertion result.union_dues_deduction = $0.00
  assertion result.political_party_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA29_No_Employment_Income_Oracle:
  output result scope Navarre_unions_and_parties_deduction.NavarreUnionAndPartyDeduction
scope Test_Oracle_Navarre_W2NA29_No_Employment_Income_Oracle:
  # Art. 62.6: sin rendimientos del trabajo no nace la deducción sindical, aunque la cuota conste declarada.
  definition result.union_dues equals $599.99
  definition result.earns_employment_income equals false
  definition result.dues_declared_by_the_organization equals true
  definition result.political_party_contributions equals $0.00
  definition result.contributions_declared_by_the_party equals false
  assertion result.union_dues_deduction = $0.00
  assertion result.political_party_deduction = $0.00
```
