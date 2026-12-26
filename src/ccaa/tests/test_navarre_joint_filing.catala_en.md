> Using Navarre_joint_filing

# W2-NA-44 — Cuota, umbral de renta y mínimo monoparental

```catala
#[test]
declaration scope Test_NA44_Empty_Member_List:
  output result scope Navarre_joint_filing.NavarreJointFiling
scope Test_NA44_Empty_Member_List:
  definition result.member_general_taxable_base equals []
  definition result.member_savings_taxable_base equals []
  definition result.member_negative_balances equals []
  definition result.member_gross_tax equals []
  definition result.family_unit_income equals $0.00
  definition result.single_parent_family_unit equals false
  definition result.both_parents_cohabit equals false
  definition result.shared_custody equals false
  assertion result.family_unit_gross_tax = $0.00
  assertion result.article_62_2_income_limit = $60,000.00
  assertion result.article_75_minimum_personal_increment = $0.00
```

```catala
#[test]
declaration scope Test_NA44_Singleton_List:
  output result scope Navarre_joint_filing.NavarreJointFiling
scope Test_NA44_Singleton_List:
  definition result.member_general_taxable_base equals [$100.00]
  definition result.member_savings_taxable_base equals []
  definition result.member_negative_balances equals []
  definition result.member_gross_tax equals [$100.00]
  definition result.family_unit_income equals $60,000.00
  definition result.single_parent_family_unit equals true
  definition result.both_parents_cohabit equals false
  definition result.shared_custody equals false
  assertion result.family_unit_gross_tax = $100.00
  assertion result.article_62_2_income_limit = $60,000.00
  assertion result.article_75_minimum_personal_increment = $668.00
```

```catala
#[test]
declaration scope Test_NA44_Income_60000_Below:
  output result scope Navarre_joint_filing.NavarreJointFiling
scope Test_NA44_Income_60000_Below:
  definition result.member_general_taxable_base equals []
  definition result.member_savings_taxable_base equals []
  definition result.member_negative_balances equals []
  definition result.member_gross_tax equals []
  definition result.family_unit_income equals $59,999.99
  definition result.single_parent_family_unit equals true
  definition result.both_parents_cohabit equals true
  definition result.shared_custody equals false
  assertion result.article_62_2_income_limit = $60,000.00
  assertion result.article_75_minimum_personal_increment = $0.00
```

```catala
#[test]
declaration scope Test_NA44_Income_60000_At:
  output result scope Navarre_joint_filing.NavarreJointFiling
scope Test_NA44_Income_60000_At:
  definition result.member_general_taxable_base equals []
  definition result.member_savings_taxable_base equals []
  definition result.member_negative_balances equals []
  definition result.member_gross_tax equals []
  definition result.family_unit_income equals $60,000.00
  definition result.single_parent_family_unit equals false
  definition result.both_parents_cohabit equals false
  definition result.shared_custody equals true
  assertion result.article_62_2_income_limit = $60,000.00
  assertion result.article_75_minimum_personal_increment = $0.00
```

```catala
#[test]
declaration scope Test_NA44_Income_60000_Above:
  output result scope Navarre_joint_filing.NavarreJointFiling
scope Test_NA44_Income_60000_Above:
  definition result.member_general_taxable_base equals []
  definition result.member_savings_taxable_base equals []
  definition result.member_negative_balances equals []
  definition result.member_gross_tax equals []
  definition result.family_unit_income equals $60,000.01
  definition result.single_parent_family_unit equals false
  definition result.both_parents_cohabit equals false
  definition result.shared_custody equals false
  assertion result.article_62_2_income_limit = $60,000.00
```

```catala
#[test]
declaration scope Test_NA44_Negative_Member_Tax_Is_Preserved:
  output result scope Navarre_joint_filing.NavarreJointFiling
scope Test_NA44_Negative_Member_Tax_Is_Preserved:
  definition result.member_general_taxable_base equals [$0.00]
  definition result.member_savings_taxable_base equals []
  definition result.member_negative_balances equals [$0.00]
  definition result.member_gross_tax equals [-$1.00]
  definition result.family_unit_income equals $0.00
  definition result.single_parent_family_unit equals false
  definition result.both_parents_cohabit equals false
  definition result.shared_custody equals false
  assertion result.family_unit_gross_tax = -$1.00
```
