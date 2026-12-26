> Using Navarre_joint_filing

# Oracle ciego W2-NA-44 — arts. 73, 74 y 75

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA44_Income_59999_99:
  output result scope Navarre_joint_filing.NavarreJointFiling
scope Test_Oracle_Navarre_W2NA44_Income_59999_99:
  definition result.member_general_taxable_base equals [$100.00; $200.00]
  definition result.member_savings_taxable_base equals [$0.00; $0.00]
  definition result.member_negative_balances equals [$0.00; $0.00]
  definition result.member_gross_tax equals [$10.00; $20.00]
  definition result.family_unit_income equals $59,999.99
  definition result.single_parent_family_unit equals true
  definition result.both_parents_cohabit equals false
  definition result.shared_custody equals false
  assertion result.family_unit_gross_tax = $30.00
  assertion result.article_75_minimum_personal_increment = $668.00
  assertion result.article_62_2_income_limit = $60,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA44_Income_60000_Exact:
  output result scope Navarre_joint_filing.NavarreJointFiling
scope Test_Oracle_Navarre_W2NA44_Income_60000_Exact:
  definition result.member_general_taxable_base equals [$100.00; $200.00]
  definition result.member_savings_taxable_base equals [$0.00; $0.00]
  definition result.member_negative_balances equals [$0.00; $0.00]
  definition result.member_gross_tax equals [$10.00; $20.00]
  definition result.family_unit_income equals $60,000.00
  definition result.single_parent_family_unit equals true
  definition result.both_parents_cohabit equals false
  definition result.shared_custody equals false
  assertion result.family_unit_gross_tax = $30.00
  assertion result.article_75_minimum_personal_increment = $668.00
  assertion result.article_62_2_income_limit = $60,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA44_Income_60000_01:
  output result scope Navarre_joint_filing.NavarreJointFiling
scope Test_Oracle_Navarre_W2NA44_Income_60000_01:
  definition result.member_general_taxable_base equals [$100.00]
  definition result.member_savings_taxable_base equals [$0.00]
  definition result.member_negative_balances equals [$0.00]
  definition result.member_gross_tax equals [$10.00]
  definition result.family_unit_income equals $60,000.01
  definition result.single_parent_family_unit equals true
  definition result.both_parents_cohabit equals false
  definition result.shared_custody equals false
  assertion result.family_unit_gross_tax = $10.00
  assertion result.article_75_minimum_personal_increment = $668.00
  assertion result.article_62_2_income_limit = $60,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA44_Empty_Lists:
  output result scope Navarre_joint_filing.NavarreJointFiling
scope Test_Oracle_Navarre_W2NA44_Empty_Lists:
  definition result.member_general_taxable_base equals []
  definition result.member_savings_taxable_base equals []
  definition result.member_negative_balances equals []
  definition result.member_gross_tax equals []
  definition result.family_unit_income equals $0.00
  definition result.single_parent_family_unit equals false
  definition result.both_parents_cohabit equals false
  definition result.shared_custody equals false
  assertion result.family_unit_gross_tax = $0.00
  assertion result.article_75_minimum_personal_increment = $0.00
  assertion result.article_62_2_income_limit = $60,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA44_Singleton_Lists:
  output result scope Navarre_joint_filing.NavarreJointFiling
scope Test_Oracle_Navarre_W2NA44_Singleton_Lists:
  definition result.member_general_taxable_base equals [$100.00]
  definition result.member_savings_taxable_base equals [$0.00]
  definition result.member_negative_balances equals [$0.00]
  definition result.member_gross_tax equals [$10.00]
  definition result.family_unit_income equals $1,000.00
  definition result.single_parent_family_unit equals false
  definition result.both_parents_cohabit equals false
  definition result.shared_custody equals false
  assertion result.family_unit_gross_tax = $10.00
  assertion result.article_75_minimum_personal_increment = $0.00
  assertion result.article_62_2_income_limit = $60,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA44_Negative_Member_Money:
  output result scope Navarre_joint_filing.NavarreJointFiling
scope Test_Oracle_Navarre_W2NA44_Negative_Member_Money:
  definition result.member_general_taxable_base equals [-$1.00]
  definition result.member_savings_taxable_base equals [$0.00]
  definition result.member_negative_balances equals [$0.00]
  definition result.member_gross_tax equals [$0.00]
  definition result.family_unit_income equals $1,000.00
  definition result.single_parent_family_unit equals false
  definition result.both_parents_cohabit equals false
  definition result.shared_custody equals false
  assertion result.family_unit_gross_tax = $0.00
  assertion result.article_75_minimum_personal_increment = $0.00
  assertion result.article_62_2_income_limit = $60,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA44_Single_Parent_Cohabiting_No_Increment:
  output result scope Navarre_joint_filing.NavarreJointFiling
scope Test_Oracle_Navarre_W2NA44_Single_Parent_Cohabiting_No_Increment:
  definition result.member_general_taxable_base equals [$0.00]
  definition result.member_savings_taxable_base equals [$0.00]
  definition result.member_negative_balances equals [$0.00]
  definition result.member_gross_tax equals [$0.00]
  definition result.family_unit_income equals $0.00
  definition result.single_parent_family_unit equals true
  definition result.both_parents_cohabit equals true
  definition result.shared_custody equals false
  assertion result.family_unit_gross_tax = $0.00
  assertion result.article_75_minimum_personal_increment = $0.00
  assertion result.article_62_2_income_limit = $60,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA44_Shared_Custody_No_Increment:
  output result scope Navarre_joint_filing.NavarreJointFiling
scope Test_Oracle_Navarre_W2NA44_Shared_Custody_No_Increment:
  definition result.member_general_taxable_base equals [$0.00]
  definition result.member_savings_taxable_base equals [$0.00]
  definition result.member_negative_balances equals [$0.00]
  definition result.member_gross_tax equals [$0.00]
  definition result.family_unit_income equals $0.00
  definition result.single_parent_family_unit equals true
  definition result.both_parents_cohabit equals false
  definition result.shared_custody equals true
  assertion result.family_unit_gross_tax = $0.00
  assertion result.article_75_minimum_personal_increment = $0.00
  assertion result.article_62_2_income_limit = $60,000.00
```
