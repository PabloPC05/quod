> Using Navarre_energy_and_birth_deductions

# Oracle ciego — W2-NA-41

Casos calculados desde los arts. 68 ter y 68 quater del texto oficial fijado de Navarra. El umbral de rentas del art. 68 quater es $30,000.00; la cuota IVPEE se limita a $500.00 y se distribuye según la participación declarada.

```catala
#[test]
declaration scope Test_W2NA41_Navarre_Birth_Income_Zero:
  output result scope Navarre_energy_and_birth_deductions.NavarreBirthAndCareBenefitDeduction
scope Test_W2NA41_Navarre_Birth_Income_Zero:
  definition result.birth_and_care_benefit_amount equals $10,000.00
  definition result.taxpayer_income_including_exempt equals $0.00
  definition result.maximum_social_security_benefit_per_descendant equals $10,000.00
  definition result.benefit_split_share equals 1.0
  assertion result.birth_and_care_deduction = $2,500.00
  assertion result.deduction_percentage = 0.25

#[test]
declaration scope Test_W2NA41_Navarre_Birth_Income_29999_99:
  output result scope Navarre_energy_and_birth_deductions.NavarreBirthAndCareBenefitDeduction
scope Test_W2NA41_Navarre_Birth_Income_29999_99:
  definition result.birth_and_care_benefit_amount equals $10,000.00
  definition result.taxpayer_income_including_exempt equals $29,999.99
  definition result.maximum_social_security_benefit_per_descendant equals $10,000.00
  definition result.benefit_split_share equals 1.0
  assertion result.birth_and_care_deduction = $2,500.00
  assertion result.deduction_percentage = 0.25

#[test]
declaration scope Test_W2NA41_Navarre_Birth_Income_30000_00:
  output result scope Navarre_energy_and_birth_deductions.NavarreBirthAndCareBenefitDeduction
scope Test_W2NA41_Navarre_Birth_Income_30000_00:
  definition result.birth_and_care_benefit_amount equals $10,000.00
  definition result.taxpayer_income_including_exempt equals $30,000.00
  definition result.maximum_social_security_benefit_per_descendant equals $10,000.00
  definition result.benefit_split_share equals 1.0
  assertion result.birth_and_care_deduction = $2,500.00
  assertion result.deduction_percentage = 0.25

#[test]
declaration scope Test_W2NA41_Navarre_Birth_Income_30000_01:
  output result scope Navarre_energy_and_birth_deductions.NavarreBirthAndCareBenefitDeduction
scope Test_W2NA41_Navarre_Birth_Income_30000_01:
  definition result.birth_and_care_benefit_amount equals $10,000.00
  definition result.taxpayer_income_including_exempt equals $30,000.01
  definition result.maximum_social_security_benefit_per_descendant equals $10,000.00
  definition result.benefit_split_share equals 1.0
  assertion result.birth_and_care_deduction = $2,500.00
  assertion result.deduction_percentage = 0.25

#[test]
declaration scope Test_W2NA41_Navarre_Birth_Income_60000_00:
  output result scope Navarre_energy_and_birth_deductions.NavarreBirthAndCareBenefitDeduction
scope Test_W2NA41_Navarre_Birth_Income_60000_00:
  definition result.birth_and_care_benefit_amount equals $10,000.00
  definition result.taxpayer_income_including_exempt equals $60,000.00
  definition result.maximum_social_security_benefit_per_descendant equals $10,000.00
  definition result.benefit_split_share equals 1.0
  assertion result.birth_and_care_deduction = $0.00
  assertion result.deduction_percentage = 0.0

#[test]
declaration scope Test_W2NA41_Navarre_Ivpee_Cap_And_Share:
  output result scope Navarre_energy_and_birth_deductions.NavarreIvpeeDeduction
scope Test_W2NA41_Navarre_Ivpee_Cap_And_Share:
  definition result.ivpee_quota_paid equals $800.00
  definition result.installed_capacity_kw equals 100.0
  definition result.other_eligible_ivpee_quotas equals []
  definition result.other_eligible_ivpee_quotas equals []
  definition result.co_ownership_share equals 0.5
  assertion result.installation_eligible = true
  assertion result.ivpee_deduction = $400.00

#[test]
declaration scope Test_W2NA41_Navarre_Ivpee_Cap_At_Threshold:
  output result scope Navarre_energy_and_birth_deductions.NavarreIvpeeDeduction
scope Test_W2NA41_Navarre_Ivpee_Cap_At_Threshold:
  definition result.ivpee_quota_paid equals $800.00
  definition result.installed_capacity_kw equals 100.0
  definition result.other_eligible_ivpee_quotas equals []
  definition result.other_eligible_ivpee_quotas equals []
  definition result.co_ownership_share equals 1.0
  assertion result.installation_eligible = true
  assertion result.ivpee_deduction = $500.00

#[test]
declaration scope Test_W2NA41_Navarre_Ivpee_Over_Capacity:
  output result scope Navarre_energy_and_birth_deductions.NavarreIvpeeDeduction
scope Test_W2NA41_Navarre_Ivpee_Over_Capacity:
  definition result.ivpee_quota_paid equals $500.00
  definition result.installed_capacity_kw equals 100.01
  definition result.other_eligible_ivpee_quotas equals []
  definition result.other_eligible_ivpee_quotas equals []
  definition result.co_ownership_share equals 1.0
  assertion result.installation_eligible = false
  assertion result.ivpee_deduction = $0.00

#[test]
declaration scope Test_W2NA41_Navarre_Ivpee_Negative_Quota:
  output result scope Navarre_energy_and_birth_deductions.NavarreIvpeeDeduction
scope Test_W2NA41_Navarre_Ivpee_Negative_Quota:
  definition result.ivpee_quota_paid equals -$100.00
  definition result.installed_capacity_kw equals 50.0
  definition result.other_eligible_ivpee_quotas equals []
  definition result.other_eligible_ivpee_quotas equals []
  definition result.co_ownership_share equals 1.0
  assertion result.ivpee_deduction = $0.00

#[test]
declaration scope Test_W2NA41_Navarre_Ivpee_Zero_Share:
  output result scope Navarre_energy_and_birth_deductions.NavarreIvpeeDeduction
scope Test_W2NA41_Navarre_Ivpee_Zero_Share:
  definition result.ivpee_quota_paid equals $500.00
  definition result.installed_capacity_kw equals 50.0
  definition result.other_eligible_ivpee_quotas equals []
  definition result.other_eligible_ivpee_quotas equals []
  definition result.co_ownership_share equals 0.0
  assertion result.ivpee_deduction = $0.00

#[test]
declaration scope Test_W2NA41_Navarre_Birth_Negative_Income:
  output result scope Navarre_energy_and_birth_deductions.NavarreBirthAndCareBenefitDeduction
scope Test_W2NA41_Navarre_Birth_Negative_Income:
  definition result.birth_and_care_benefit_amount equals $4,000.00
  definition result.taxpayer_income_including_exempt equals -$1,000.00
  definition result.maximum_social_security_benefit_per_descendant equals $4,000.00
  definition result.benefit_split_share equals 1.0
  assertion result.birth_and_care_deduction = $1,000.00
  assertion result.deduction_percentage = 0.25
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA41_Multiple_Installations_One_Subject_Cap:
  output result scope Navarre_energy_and_birth_deductions.NavarreIvpeeDeduction
scope Test_Oracle_Navarre_W2NA41_Multiple_Installations_One_Subject_Cap:
  definition result.ivpee_quota_paid equals $400.00
  definition result.installed_capacity_kw equals 100.0
  definition result.co_ownership_share equals 1.0
  definition result.other_eligible_ivpee_quotas equals [$400.00]
  assertion result.ivpee_deduction = $500.00
```
