# Tests Coder para W2-NA-41
> Using Navarre_energy_and_birth_deductions

```catala
#[test]
declaration scope Test_W2NA41_Birth_30000_Zero:
  output result scope Navarre_energy_and_birth_deductions.NavarreBirthAndCareBenefitDeduction
scope Test_W2NA41_Birth_30000_Zero:
  definition result.birth_and_care_benefit_amount equals $1,000.00
  definition result.taxpayer_income_including_exempt equals $0.00
  definition result.maximum_social_security_benefit_per_descendant equals $1,000.00
  definition result.benefit_split_share equals 1.0
  assertion result.birth_and_care_deduction = $250.00
#[test]
declaration scope Test_W2NA41_Birth_30000_Below:
  output result scope Navarre_energy_and_birth_deductions.NavarreBirthAndCareBenefitDeduction
scope Test_W2NA41_Birth_30000_Below:
  definition result.birth_and_care_benefit_amount equals $1,000.00
  definition result.taxpayer_income_including_exempt equals $29,999.99
  definition result.maximum_social_security_benefit_per_descendant equals $1,000.00
  definition result.benefit_split_share equals 1.0
  assertion result.birth_and_care_deduction = $250.00
#[test]
declaration scope Test_W2NA41_Birth_30000_At:
  output result scope Navarre_energy_and_birth_deductions.NavarreBirthAndCareBenefitDeduction
scope Test_W2NA41_Birth_30000_At:
  definition result.birth_and_care_benefit_amount equals $1,000.00
  definition result.taxpayer_income_including_exempt equals $30,000.00
  definition result.maximum_social_security_benefit_per_descendant equals $1,000.00
  definition result.benefit_split_share equals 1.0
  assertion result.birth_and_care_deduction = $250.00
#[test]
declaration scope Test_W2NA41_Birth_30000_Above:
  output result scope Navarre_energy_and_birth_deductions.NavarreBirthAndCareBenefitDeduction
scope Test_W2NA41_Birth_30000_Above:
  definition result.birth_and_care_benefit_amount equals $1,000.00
  definition result.taxpayer_income_including_exempt equals $30,000.01
  definition result.maximum_social_security_benefit_per_descendant equals $1,000.00
  definition result.benefit_split_share equals 1.0
  assertion result.birth_and_care_deduction = $250.00
#[test]
declaration scope Test_W2NA41_NegativeAndZeroShare:
  output result scope Navarre_energy_and_birth_deductions.NavarreIvpeeDeduction
scope Test_W2NA41_NegativeAndZeroShare:
  # negative_money y zero_divisor: importe negativo y cuota de cotitularidad cero.
  definition result.ivpee_quota_paid equals -$1.00
  definition result.installed_capacity_kw equals 100.0
  definition result.other_eligible_ivpee_quotas equals []
  definition result.other_eligible_ivpee_quotas equals []
  definition result.co_ownership_share equals 0.0
  assertion result.ivpee_deduction = $0.00
#[test]
declaration scope Test_W2NA41_Installation_Cap:
  output result scope Navarre_energy_and_birth_deductions.NavarreIvpeeDeduction
scope Test_W2NA41_Installation_Cap:
  definition result.ivpee_quota_paid equals $700.00
  definition result.installed_capacity_kw equals 100.0
  definition result.other_eligible_ivpee_quotas equals []
  definition result.other_eligible_ivpee_quotas equals []
  definition result.co_ownership_share equals 1.0
  assertion result.ivpee_deduction = $500.00
```
```catala
#[test]
declaration scope Test_W2NA41_Multiple_Installations_One_Subject_Cap:
  output result scope Navarre_energy_and_birth_deductions.NavarreIvpeeDeduction
scope Test_W2NA41_Multiple_Installations_One_Subject_Cap:
  definition result.ivpee_quota_paid equals $400.00
  definition result.installed_capacity_kw equals 100.0
  definition result.co_ownership_share equals 1.0
  definition result.other_eligible_ivpee_quotas equals [$400.00]
  assertion result.ivpee_deduction = $500.00
```
