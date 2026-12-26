> Using Navarre_energy_efficiency_deduction

# Oracle ciego — W2-NA-34

Casos calculados desde la DA 65 del texto oficial fijado vigente en 2026: 20 % sobre base anual de 5.000 euros al alcanzar reducción de demanda de 7 %; 40 % con base anual de 7.500 euros al alcanzar reducción primaria de 30 % o calificación A/B; rehabilitación de edificio al 60 %, 5.000 euros anuales y 15.000 acumulados. Las fechas legales de emisión se expresan mediante la entrada booleana congelada `sections_1_and_2_certificate_before_2027` and `section_3_certificate_before_2028`.

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA34_Base_4999_99:
  output result scope Navarre_energy_efficiency_deduction.NavarreEnergyEfficiencyDeduction
scope Test_Oracle_Navarre_W2NA34_Base_4999_99:
  definition result.heating_and_cooling_demand_reduction equals 0.07
  definition result.non_renewable_primary_energy_reduction equals 0.0
  definition result.energy_rating_a_or_b equals false
  definition result.section_1_and_2_work_relationship equals DistinctWorks
  definition result.building_energy_reduction equals 0.0
  definition result.section_1_amounts_paid equals $4,999.99
  definition result.section_2_amounts_paid equals $0.00
  definition result.section_3_amounts_paid equals $0.00
  definition result.sections_1_and_2_certificate_before_2027 equals true
  definition result.section_3_certificate_before_2028 equals true
  definition result.dwelling_affected_to_business_activity equals false
  definition result.prior_years_deducted_amount equals $0.00
  definition result.ownership_share_in_owners_community equals 1.0
  assertion result.energy_efficiency_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA34_Base_5000:
  output result scope Navarre_energy_efficiency_deduction.NavarreEnergyEfficiencyDeduction
scope Test_Oracle_Navarre_W2NA34_Base_5000:
  definition result.heating_and_cooling_demand_reduction equals 0.07
  definition result.non_renewable_primary_energy_reduction equals 0.0
  definition result.energy_rating_a_or_b equals false
  definition result.section_1_and_2_work_relationship equals DistinctWorks
  definition result.building_energy_reduction equals 0.0
  definition result.section_1_amounts_paid equals $5,000.00
  definition result.section_2_amounts_paid equals $0.00
  definition result.section_3_amounts_paid equals $0.00
  definition result.sections_1_and_2_certificate_before_2027 equals true
  definition result.section_3_certificate_before_2028 equals true
  definition result.dwelling_affected_to_business_activity equals false
  definition result.prior_years_deducted_amount equals $0.00
  definition result.ownership_share_in_owners_community equals 1.0
  assertion result.energy_efficiency_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA34_Base_5000_01:
  output result scope Navarre_energy_efficiency_deduction.NavarreEnergyEfficiencyDeduction
scope Test_Oracle_Navarre_W2NA34_Base_5000_01:
  definition result.heating_and_cooling_demand_reduction equals 0.07
  definition result.non_renewable_primary_energy_reduction equals 0.0
  definition result.energy_rating_a_or_b equals false
  definition result.section_1_and_2_work_relationship equals DistinctWorks
  definition result.building_energy_reduction equals 0.0
  definition result.section_1_amounts_paid equals $5,000.01
  definition result.section_2_amounts_paid equals $0.00
  definition result.section_3_amounts_paid equals $0.00
  definition result.sections_1_and_2_certificate_before_2027 equals true
  definition result.section_3_certificate_before_2028 equals true
  definition result.dwelling_affected_to_business_activity equals false
  definition result.prior_years_deducted_amount equals $0.00
  definition result.ownership_share_in_owners_community equals 1.0
  assertion result.energy_efficiency_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA34_Base_7499_99:
  output result scope Navarre_energy_efficiency_deduction.NavarreEnergyEfficiencyDeduction
scope Test_Oracle_Navarre_W2NA34_Base_7499_99:
  definition result.heating_and_cooling_demand_reduction equals 0.0
  definition result.non_renewable_primary_energy_reduction equals 0.30
  definition result.energy_rating_a_or_b equals false
  definition result.section_1_and_2_work_relationship equals DistinctWorks
  definition result.building_energy_reduction equals 0.0
  definition result.section_1_amounts_paid equals $0.00
  definition result.section_2_amounts_paid equals $7,499.99
  definition result.section_3_amounts_paid equals $0.00
  definition result.sections_1_and_2_certificate_before_2027 equals true
  definition result.section_3_certificate_before_2028 equals true
  definition result.dwelling_affected_to_business_activity equals false
  definition result.prior_years_deducted_amount equals $0.00
  definition result.ownership_share_in_owners_community equals 1.0
  assertion result.energy_efficiency_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA34_Base_7500:
  output result scope Navarre_energy_efficiency_deduction.NavarreEnergyEfficiencyDeduction
scope Test_Oracle_Navarre_W2NA34_Base_7500:
  definition result.heating_and_cooling_demand_reduction equals 0.0
  definition result.non_renewable_primary_energy_reduction equals 0.30
  definition result.energy_rating_a_or_b equals false
  definition result.section_1_and_2_work_relationship equals DistinctWorks
  definition result.building_energy_reduction equals 0.0
  definition result.section_1_amounts_paid equals $0.00
  definition result.section_2_amounts_paid equals $7,500.00
  definition result.section_3_amounts_paid equals $0.00
  definition result.sections_1_and_2_certificate_before_2027 equals true
  definition result.section_3_certificate_before_2028 equals true
  definition result.dwelling_affected_to_business_activity equals false
  definition result.prior_years_deducted_amount equals $0.00
  definition result.ownership_share_in_owners_community equals 1.0
  assertion result.energy_efficiency_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA34_Base_7500_01:
  output result scope Navarre_energy_efficiency_deduction.NavarreEnergyEfficiencyDeduction
scope Test_Oracle_Navarre_W2NA34_Base_7500_01:
  definition result.heating_and_cooling_demand_reduction equals 0.0
  definition result.non_renewable_primary_energy_reduction equals 0.30
  definition result.energy_rating_a_or_b equals false
  definition result.section_1_and_2_work_relationship equals DistinctWorks
  definition result.building_energy_reduction equals 0.0
  definition result.section_1_amounts_paid equals $0.00
  definition result.section_2_amounts_paid equals $7,500.01
  definition result.section_3_amounts_paid equals $0.00
  definition result.sections_1_and_2_certificate_before_2027 equals true
  definition result.section_3_certificate_before_2028 equals true
  definition result.dwelling_affected_to_business_activity equals false
  definition result.prior_years_deducted_amount equals $0.00
  definition result.ownership_share_in_owners_community equals 1.0
  assertion result.energy_efficiency_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA34_Accum_14999_99:
  output result scope Navarre_energy_efficiency_deduction.NavarreEnergyEfficiencyDeduction
scope Test_Oracle_Navarre_W2NA34_Accum_14999_99:
  definition result.heating_and_cooling_demand_reduction equals 0.0
  definition result.non_renewable_primary_energy_reduction equals 0.0
  definition result.energy_rating_a_or_b equals false
  definition result.section_1_and_2_work_relationship equals DistinctWorks
  definition result.building_energy_reduction equals 0.30
  definition result.section_1_amounts_paid equals $0.00
  definition result.section_2_amounts_paid equals $0.00
  definition result.section_3_amounts_paid equals $5,000.00
  definition result.sections_1_and_2_certificate_before_2027 equals true
  definition result.section_3_certificate_before_2028 equals true
  definition result.dwelling_affected_to_business_activity equals false
  definition result.prior_years_deducted_amount equals $9,999.99
  definition result.ownership_share_in_owners_community equals 1.0
  assertion result.energy_efficiency_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA34_Accum_15000:
  output result scope Navarre_energy_efficiency_deduction.NavarreEnergyEfficiencyDeduction
scope Test_Oracle_Navarre_W2NA34_Accum_15000:
  definition result.heating_and_cooling_demand_reduction equals 0.0
  definition result.non_renewable_primary_energy_reduction equals 0.0
  definition result.energy_rating_a_or_b equals false
  definition result.section_1_and_2_work_relationship equals DistinctWorks
  definition result.building_energy_reduction equals 0.30
  definition result.section_1_amounts_paid equals $0.00
  definition result.section_2_amounts_paid equals $0.00
  definition result.section_3_amounts_paid equals $5,000.00
  definition result.sections_1_and_2_certificate_before_2027 equals true
  definition result.section_3_certificate_before_2028 equals true
  definition result.dwelling_affected_to_business_activity equals false
  definition result.prior_years_deducted_amount equals $10,000.00
  definition result.ownership_share_in_owners_community equals 1.0
  assertion result.energy_efficiency_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA34_Accum_15000_01:
  output result scope Navarre_energy_efficiency_deduction.NavarreEnergyEfficiencyDeduction
scope Test_Oracle_Navarre_W2NA34_Accum_15000_01:
  definition result.heating_and_cooling_demand_reduction equals 0.0
  definition result.non_renewable_primary_energy_reduction equals 0.0
  definition result.energy_rating_a_or_b equals false
  definition result.section_1_and_2_work_relationship equals DistinctWorks
  definition result.building_energy_reduction equals 0.30
  definition result.section_1_amounts_paid equals $0.00
  definition result.section_2_amounts_paid equals $0.00
  definition result.section_3_amounts_paid equals $5,000.00
  definition result.sections_1_and_2_certificate_before_2027 equals true
  definition result.section_3_certificate_before_2028 equals true
  definition result.dwelling_affected_to_business_activity equals false
  definition result.prior_years_deducted_amount equals $10,000.01
  definition result.ownership_share_in_owners_community equals 1.0
  assertion result.energy_efficiency_deduction = $2,999.99
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA34_Negative_Amounts:
  output result scope Navarre_energy_efficiency_deduction.NavarreEnergyEfficiencyDeduction
scope Test_Oracle_Navarre_W2NA34_Negative_Amounts:
  definition result.heating_and_cooling_demand_reduction equals 0.07
  definition result.non_renewable_primary_energy_reduction equals 0.0
  definition result.energy_rating_a_or_b equals false
  definition result.section_1_and_2_work_relationship equals DistinctWorks
  definition result.building_energy_reduction equals 0.0
  definition result.section_1_amounts_paid equals $0.00
  definition result.section_2_amounts_paid equals $0.00
  definition result.section_3_amounts_paid equals $0.00
  definition result.sections_1_and_2_certificate_before_2027 equals true
  definition result.section_3_certificate_before_2028 equals true
  definition result.dwelling_affected_to_business_activity equals false
  definition result.prior_years_deducted_amount equals -$1.00
  definition result.ownership_share_in_owners_community equals 1.0
  assertion result.energy_efficiency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA34_Ineligible_Business_Affected:
  output result scope Navarre_energy_efficiency_deduction.NavarreEnergyEfficiencyDeduction
scope Test_Oracle_Navarre_W2NA34_Ineligible_Business_Affected:
  definition result.heating_and_cooling_demand_reduction equals 0.07
  definition result.non_renewable_primary_energy_reduction equals 0.0
  definition result.energy_rating_a_or_b equals false
  definition result.section_1_and_2_work_relationship equals DistinctWorks
  definition result.building_energy_reduction equals 0.0
  definition result.section_1_amounts_paid equals $5,000.00
  definition result.section_2_amounts_paid equals $0.00
  definition result.section_3_amounts_paid equals $0.00
  definition result.sections_1_and_2_certificate_before_2027 equals true
  definition result.section_3_certificate_before_2028 equals true
  definition result.dwelling_affected_to_business_activity equals true
  definition result.prior_years_deducted_amount equals $0.00
  definition result.ownership_share_in_owners_community equals 1.0
  assertion result.energy_efficiency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA34_Same_Work_Section1_Selected:
  output result scope Navarre_energy_efficiency_deduction.NavarreEnergyEfficiencyDeduction
scope Test_Oracle_Navarre_W2NA34_Same_Work_Section1_Selected:
  definition result.heating_and_cooling_demand_reduction equals 7%
  definition result.non_renewable_primary_energy_reduction equals 30%
  definition result.energy_rating_a_or_b equals false
  definition result.section_1_and_2_work_relationship equals SameWorkSection1Selected
  definition result.building_energy_reduction equals 0%
  definition result.section_1_amounts_paid equals $1,000.00
  definition result.section_2_amounts_paid equals $1,000.00
  definition result.section_3_amounts_paid equals $0.00
  definition result.sections_1_and_2_certificate_before_2027 equals true
  definition result.section_3_certificate_before_2028 equals true
  definition result.dwelling_affected_to_business_activity equals false
  definition result.prior_years_deducted_amount equals $0.00
  definition result.ownership_share_in_owners_community equals 1.00
  assertion result.energy_efficiency_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA34_Same_Work_Section2_Selected:
  output result scope Navarre_energy_efficiency_deduction.NavarreEnergyEfficiencyDeduction
scope Test_Oracle_Navarre_W2NA34_Same_Work_Section2_Selected:
  definition result.heating_and_cooling_demand_reduction equals 7%
  definition result.non_renewable_primary_energy_reduction equals 30%
  definition result.energy_rating_a_or_b equals false
  definition result.section_1_and_2_work_relationship equals SameWorkSection2Selected
  definition result.building_energy_reduction equals 0%
  definition result.section_1_amounts_paid equals $1,000.00
  definition result.section_2_amounts_paid equals $1,000.00
  definition result.section_3_amounts_paid equals $0.00
  definition result.sections_1_and_2_certificate_before_2027 equals true
  definition result.section_3_certificate_before_2028 equals true
  definition result.dwelling_affected_to_business_activity equals false
  definition result.prior_years_deducted_amount equals $0.00
  definition result.ownership_share_in_owners_community equals 1.00
  assertion result.energy_efficiency_deduction = $400.00
```
