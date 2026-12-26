> Using Navarre_energy_efficiency_deduction

# Tests de frontera — W2-NA-34

Se prueban `$0.00`, `u-0.01`, `u` y `u+0.01` por cada umbral congelado.

```catala
#[test]
declaration scope Test_W2NA34_Coder_01_Section1_AnnualCap_5000_0:
  output result scope Navarre_energy_efficiency_deduction.NavarreEnergyEfficiencyDeduction
scope Test_W2NA34_Coder_01_Section1_AnnualCap_5000_0:
  definition result.heating_and_cooling_demand_reduction equals 7%
  definition result.non_renewable_primary_energy_reduction equals 0%
  definition result.energy_rating_a_or_b equals false
  definition result.section_1_and_2_work_relationship equals DistinctWorks
  definition result.building_energy_reduction equals 0%
  definition result.section_1_amounts_paid equals $0.00
  definition result.section_2_amounts_paid equals $0.00
  definition result.section_3_amounts_paid equals $0.00
  definition result.sections_1_and_2_certificate_before_2027 equals true
  definition result.section_3_certificate_before_2028 equals true
  definition result.dwelling_affected_to_business_activity equals false
  definition result.prior_years_deducted_amount equals $0.00
  definition result.ownership_share_in_owners_community equals 1.00
  assertion result.energy_efficiency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA34_Coder_02_Section1_AnnualCap_5000_1:
  output result scope Navarre_energy_efficiency_deduction.NavarreEnergyEfficiencyDeduction
scope Test_W2NA34_Coder_02_Section1_AnnualCap_5000_1:
  definition result.heating_and_cooling_demand_reduction equals 7%
  definition result.non_renewable_primary_energy_reduction equals 0%
  definition result.energy_rating_a_or_b equals false
  definition result.section_1_and_2_work_relationship equals DistinctWorks
  definition result.building_energy_reduction equals 0%
  definition result.section_1_amounts_paid equals $4,999.99
  definition result.section_2_amounts_paid equals $0.00
  definition result.section_3_amounts_paid equals $0.00
  definition result.sections_1_and_2_certificate_before_2027 equals true
  definition result.section_3_certificate_before_2028 equals true
  definition result.dwelling_affected_to_business_activity equals false
  definition result.prior_years_deducted_amount equals $0.00
  definition result.ownership_share_in_owners_community equals 1.00
  assertion result.energy_efficiency_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2NA34_Coder_03_Section1_AnnualCap_5000_2:
  output result scope Navarre_energy_efficiency_deduction.NavarreEnergyEfficiencyDeduction
scope Test_W2NA34_Coder_03_Section1_AnnualCap_5000_2:
  definition result.heating_and_cooling_demand_reduction equals 7%
  definition result.non_renewable_primary_energy_reduction equals 0%
  definition result.energy_rating_a_or_b equals false
  definition result.section_1_and_2_work_relationship equals DistinctWorks
  definition result.building_energy_reduction equals 0%
  definition result.section_1_amounts_paid equals $5,000.00
  definition result.section_2_amounts_paid equals $0.00
  definition result.section_3_amounts_paid equals $0.00
  definition result.sections_1_and_2_certificate_before_2027 equals true
  definition result.section_3_certificate_before_2028 equals true
  definition result.dwelling_affected_to_business_activity equals false
  definition result.prior_years_deducted_amount equals $0.00
  definition result.ownership_share_in_owners_community equals 1.00
  assertion result.energy_efficiency_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2NA34_Coder_04_Section1_AnnualCap_5000_3:
  output result scope Navarre_energy_efficiency_deduction.NavarreEnergyEfficiencyDeduction
scope Test_W2NA34_Coder_04_Section1_AnnualCap_5000_3:
  definition result.heating_and_cooling_demand_reduction equals 7%
  definition result.non_renewable_primary_energy_reduction equals 0%
  definition result.energy_rating_a_or_b equals false
  definition result.section_1_and_2_work_relationship equals DistinctWorks
  definition result.building_energy_reduction equals 0%
  definition result.section_1_amounts_paid equals $5,000.01
  definition result.section_2_amounts_paid equals $0.00
  definition result.section_3_amounts_paid equals $0.00
  definition result.sections_1_and_2_certificate_before_2027 equals true
  definition result.section_3_certificate_before_2028 equals true
  definition result.dwelling_affected_to_business_activity equals false
  definition result.prior_years_deducted_amount equals $0.00
  definition result.ownership_share_in_owners_community equals 1.00
  assertion result.energy_efficiency_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2NA34_Coder_05_Section2_AnnualCap_7500_0:
  output result scope Navarre_energy_efficiency_deduction.NavarreEnergyEfficiencyDeduction
scope Test_W2NA34_Coder_05_Section2_AnnualCap_7500_0:
  definition result.heating_and_cooling_demand_reduction equals 0%
  definition result.non_renewable_primary_energy_reduction equals 30%
  definition result.energy_rating_a_or_b equals false
  definition result.section_1_and_2_work_relationship equals DistinctWorks
  definition result.building_energy_reduction equals 0%
  definition result.section_1_amounts_paid equals $0.00
  definition result.section_2_amounts_paid equals $0.00
  definition result.section_3_amounts_paid equals $0.00
  definition result.sections_1_and_2_certificate_before_2027 equals true
  definition result.section_3_certificate_before_2028 equals true
  definition result.dwelling_affected_to_business_activity equals false
  definition result.prior_years_deducted_amount equals $0.00
  definition result.ownership_share_in_owners_community equals 1.00
  assertion result.energy_efficiency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA34_Coder_06_Section2_AnnualCap_7500_1:
  output result scope Navarre_energy_efficiency_deduction.NavarreEnergyEfficiencyDeduction
scope Test_W2NA34_Coder_06_Section2_AnnualCap_7500_1:
  definition result.heating_and_cooling_demand_reduction equals 0%
  definition result.non_renewable_primary_energy_reduction equals 30%
  definition result.energy_rating_a_or_b equals false
  definition result.section_1_and_2_work_relationship equals DistinctWorks
  definition result.building_energy_reduction equals 0%
  definition result.section_1_amounts_paid equals $0.00
  definition result.section_2_amounts_paid equals $7,499.99
  definition result.section_3_amounts_paid equals $0.00
  definition result.sections_1_and_2_certificate_before_2027 equals true
  definition result.section_3_certificate_before_2028 equals true
  definition result.dwelling_affected_to_business_activity equals false
  definition result.prior_years_deducted_amount equals $0.00
  definition result.ownership_share_in_owners_community equals 1.00
  assertion result.energy_efficiency_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_W2NA34_Coder_07_Section2_AnnualCap_7500_2:
  output result scope Navarre_energy_efficiency_deduction.NavarreEnergyEfficiencyDeduction
scope Test_W2NA34_Coder_07_Section2_AnnualCap_7500_2:
  definition result.heating_and_cooling_demand_reduction equals 0%
  definition result.non_renewable_primary_energy_reduction equals 30%
  definition result.energy_rating_a_or_b equals false
  definition result.section_1_and_2_work_relationship equals DistinctWorks
  definition result.building_energy_reduction equals 0%
  definition result.section_1_amounts_paid equals $0.00
  definition result.section_2_amounts_paid equals $7,500.00
  definition result.section_3_amounts_paid equals $0.00
  definition result.sections_1_and_2_certificate_before_2027 equals true
  definition result.section_3_certificate_before_2028 equals true
  definition result.dwelling_affected_to_business_activity equals false
  definition result.prior_years_deducted_amount equals $0.00
  definition result.ownership_share_in_owners_community equals 1.00
  assertion result.energy_efficiency_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_W2NA34_Coder_08_Section2_AnnualCap_7500_3:
  output result scope Navarre_energy_efficiency_deduction.NavarreEnergyEfficiencyDeduction
scope Test_W2NA34_Coder_08_Section2_AnnualCap_7500_3:
  definition result.heating_and_cooling_demand_reduction equals 0%
  definition result.non_renewable_primary_energy_reduction equals 30%
  definition result.energy_rating_a_or_b equals false
  definition result.section_1_and_2_work_relationship equals DistinctWorks
  definition result.building_energy_reduction equals 0%
  definition result.section_1_amounts_paid equals $0.00
  definition result.section_2_amounts_paid equals $7,500.01
  definition result.section_3_amounts_paid equals $0.00
  definition result.sections_1_and_2_certificate_before_2027 equals true
  definition result.section_3_certificate_before_2028 equals true
  definition result.dwelling_affected_to_business_activity equals false
  definition result.prior_years_deducted_amount equals $0.00
  definition result.ownership_share_in_owners_community equals 1.00
  assertion result.energy_efficiency_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_W2NA34_Coder_09_Section3_AnnualCap_5000_0:
  output result scope Navarre_energy_efficiency_deduction.NavarreEnergyEfficiencyDeduction
scope Test_W2NA34_Coder_09_Section3_AnnualCap_5000_0:
  definition result.heating_and_cooling_demand_reduction equals 0%
  definition result.non_renewable_primary_energy_reduction equals 0%
  definition result.energy_rating_a_or_b equals false
  definition result.section_1_and_2_work_relationship equals DistinctWorks
  definition result.building_energy_reduction equals 30%
  definition result.section_1_amounts_paid equals $0.00
  definition result.section_2_amounts_paid equals $0.00
  definition result.section_3_amounts_paid equals $0.00
  definition result.sections_1_and_2_certificate_before_2027 equals true
  definition result.section_3_certificate_before_2028 equals true
  definition result.dwelling_affected_to_business_activity equals false
  definition result.prior_years_deducted_amount equals $0.00
  definition result.ownership_share_in_owners_community equals 1.00
  assertion result.energy_efficiency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA34_Coder_10_Section3_AnnualCap_5000_1:
  output result scope Navarre_energy_efficiency_deduction.NavarreEnergyEfficiencyDeduction
scope Test_W2NA34_Coder_10_Section3_AnnualCap_5000_1:
  definition result.heating_and_cooling_demand_reduction equals 0%
  definition result.non_renewable_primary_energy_reduction equals 0%
  definition result.energy_rating_a_or_b equals false
  definition result.section_1_and_2_work_relationship equals DistinctWorks
  definition result.building_energy_reduction equals 30%
  definition result.section_1_amounts_paid equals $0.00
  definition result.section_2_amounts_paid equals $0.00
  definition result.section_3_amounts_paid equals $4,999.99
  definition result.sections_1_and_2_certificate_before_2027 equals true
  definition result.section_3_certificate_before_2028 equals true
  definition result.dwelling_affected_to_business_activity equals false
  definition result.prior_years_deducted_amount equals $0.00
  definition result.ownership_share_in_owners_community equals 1.00
  assertion result.energy_efficiency_deduction = $2,999.99
```

```catala
#[test]
declaration scope Test_W2NA34_Coder_11_Section3_AnnualCap_5000_2:
  output result scope Navarre_energy_efficiency_deduction.NavarreEnergyEfficiencyDeduction
scope Test_W2NA34_Coder_11_Section3_AnnualCap_5000_2:
  definition result.heating_and_cooling_demand_reduction equals 0%
  definition result.non_renewable_primary_energy_reduction equals 0%
  definition result.energy_rating_a_or_b equals false
  definition result.section_1_and_2_work_relationship equals DistinctWorks
  definition result.building_energy_reduction equals 30%
  definition result.section_1_amounts_paid equals $0.00
  definition result.section_2_amounts_paid equals $0.00
  definition result.section_3_amounts_paid equals $5,000.00
  definition result.sections_1_and_2_certificate_before_2027 equals true
  definition result.section_3_certificate_before_2028 equals true
  definition result.dwelling_affected_to_business_activity equals false
  definition result.prior_years_deducted_amount equals $0.00
  definition result.ownership_share_in_owners_community equals 1.00
  assertion result.energy_efficiency_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_W2NA34_Coder_12_Section3_AnnualCap_5000_3:
  output result scope Navarre_energy_efficiency_deduction.NavarreEnergyEfficiencyDeduction
scope Test_W2NA34_Coder_12_Section3_AnnualCap_5000_3:
  definition result.heating_and_cooling_demand_reduction equals 0%
  definition result.non_renewable_primary_energy_reduction equals 0%
  definition result.energy_rating_a_or_b equals false
  definition result.section_1_and_2_work_relationship equals DistinctWorks
  definition result.building_energy_reduction equals 30%
  definition result.section_1_amounts_paid equals $0.00
  definition result.section_2_amounts_paid equals $0.00
  definition result.section_3_amounts_paid equals $5,000.01
  definition result.sections_1_and_2_certificate_before_2027 equals true
  definition result.section_3_certificate_before_2028 equals true
  definition result.dwelling_affected_to_business_activity equals false
  definition result.prior_years_deducted_amount equals $0.00
  definition result.ownership_share_in_owners_community equals 1.00
  assertion result.energy_efficiency_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_W2NA34_Coder_13_Section3_AccumulatedCap_15000_0:
  output result scope Navarre_energy_efficiency_deduction.NavarreEnergyEfficiencyDeduction
scope Test_W2NA34_Coder_13_Section3_AccumulatedCap_15000_0:
  definition result.heating_and_cooling_demand_reduction equals 0%
  definition result.non_renewable_primary_energy_reduction equals 0%
  definition result.energy_rating_a_or_b equals false
  definition result.section_1_and_2_work_relationship equals DistinctWorks
  definition result.building_energy_reduction equals 30%
  definition result.section_1_amounts_paid equals $0.00
  definition result.section_2_amounts_paid equals $0.00
  definition result.section_3_amounts_paid equals $5,000.00
  definition result.sections_1_and_2_certificate_before_2027 equals true
  definition result.section_3_certificate_before_2028 equals true
  definition result.dwelling_affected_to_business_activity equals false
  definition result.prior_years_deducted_amount equals $0.00
  definition result.ownership_share_in_owners_community equals 1.00
  assertion result.energy_efficiency_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_W2NA34_Coder_14_Section3_AccumulatedCap_15000_1:
  output result scope Navarre_energy_efficiency_deduction.NavarreEnergyEfficiencyDeduction
scope Test_W2NA34_Coder_14_Section3_AccumulatedCap_15000_1:
  definition result.heating_and_cooling_demand_reduction equals 0%
  definition result.non_renewable_primary_energy_reduction equals 0%
  definition result.energy_rating_a_or_b equals false
  definition result.section_1_and_2_work_relationship equals DistinctWorks
  definition result.building_energy_reduction equals 30%
  definition result.section_1_amounts_paid equals $0.00
  definition result.section_2_amounts_paid equals $0.00
  definition result.section_3_amounts_paid equals $5,000.00
  definition result.sections_1_and_2_certificate_before_2027 equals true
  definition result.section_3_certificate_before_2028 equals true
  definition result.dwelling_affected_to_business_activity equals false
  definition result.prior_years_deducted_amount equals $14,999.99
  definition result.ownership_share_in_owners_community equals 1.00
  assertion result.energy_efficiency_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2NA34_Coder_15_Section3_AccumulatedCap_15000_2:
  output result scope Navarre_energy_efficiency_deduction.NavarreEnergyEfficiencyDeduction
scope Test_W2NA34_Coder_15_Section3_AccumulatedCap_15000_2:
  definition result.heating_and_cooling_demand_reduction equals 0%
  definition result.non_renewable_primary_energy_reduction equals 0%
  definition result.energy_rating_a_or_b equals false
  definition result.section_1_and_2_work_relationship equals DistinctWorks
  definition result.building_energy_reduction equals 30%
  definition result.section_1_amounts_paid equals $0.00
  definition result.section_2_amounts_paid equals $0.00
  definition result.section_3_amounts_paid equals $5,000.00
  definition result.sections_1_and_2_certificate_before_2027 equals true
  definition result.section_3_certificate_before_2028 equals true
  definition result.dwelling_affected_to_business_activity equals false
  definition result.prior_years_deducted_amount equals $15,000.00
  definition result.ownership_share_in_owners_community equals 1.00
  assertion result.energy_efficiency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA34_Coder_16_Section3_AccumulatedCap_15000_3:
  output result scope Navarre_energy_efficiency_deduction.NavarreEnergyEfficiencyDeduction
scope Test_W2NA34_Coder_16_Section3_AccumulatedCap_15000_3:
  definition result.heating_and_cooling_demand_reduction equals 0%
  definition result.non_renewable_primary_energy_reduction equals 0%
  definition result.energy_rating_a_or_b equals false
  definition result.section_1_and_2_work_relationship equals DistinctWorks
  definition result.building_energy_reduction equals 30%
  definition result.section_1_amounts_paid equals $0.00
  definition result.section_2_amounts_paid equals $0.00
  definition result.section_3_amounts_paid equals $5,000.00
  definition result.sections_1_and_2_certificate_before_2027 equals true
  definition result.section_3_certificate_before_2028 equals true
  definition result.dwelling_affected_to_business_activity equals false
  definition result.prior_years_deducted_amount equals $15,000.01
  definition result.ownership_share_in_owners_community equals 1.00
  assertion result.energy_efficiency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA34_Coder_17_Section2_EnergyRating_A_Alternative:
  output result scope Navarre_energy_efficiency_deduction.NavarreEnergyEfficiencyDeduction
scope Test_W2NA34_Coder_17_Section2_EnergyRating_A_Alternative:
  definition result.heating_and_cooling_demand_reduction equals 0%
  definition result.non_renewable_primary_energy_reduction equals 0%
  definition result.energy_rating_a_or_b equals true
  definition result.section_1_and_2_work_relationship equals DistinctWorks
  definition result.building_energy_reduction equals 0%
  definition result.section_1_amounts_paid equals $0.00
  definition result.section_2_amounts_paid equals $1,000.00
  definition result.section_3_amounts_paid equals $0.00
  definition result.sections_1_and_2_certificate_before_2027 equals true
  definition result.section_3_certificate_before_2028 equals true
  definition result.dwelling_affected_to_business_activity equals false
  definition result.prior_years_deducted_amount equals $0.00
  definition result.ownership_share_in_owners_community equals 1.00
  assertion result.energy_efficiency_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2NA34_Coder_18_Negative_Money_Edge:
  output result scope Navarre_energy_efficiency_deduction.NavarreEnergyEfficiencyDeduction
scope Test_W2NA34_Coder_18_Negative_Money_Edge:
  definition result.heating_and_cooling_demand_reduction equals 0%
  definition result.non_renewable_primary_energy_reduction equals 0%
  definition result.energy_rating_a_or_b equals false
  definition result.section_1_and_2_work_relationship equals DistinctWorks
  definition result.building_energy_reduction equals 0%
  definition result.section_1_amounts_paid equals $0.00
  definition result.section_2_amounts_paid equals $0.00
  definition result.section_3_amounts_paid equals $0.00
  definition result.sections_1_and_2_certificate_before_2027 equals true
  definition result.section_3_certificate_before_2028 equals true
  definition result.dwelling_affected_to_business_activity equals false
  definition result.prior_years_deducted_amount equals -$1.00
  definition result.ownership_share_in_owners_community equals 1.00
  assertion result.energy_efficiency_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_W2NA34_Same_Work_Section1_Selected:
  output result scope Navarre_energy_efficiency_deduction.NavarreEnergyEfficiencyDeduction
scope Test_W2NA34_Same_Work_Section1_Selected:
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
declaration scope Test_W2NA34_Same_Work_Section2_Selected:
  output result scope Navarre_energy_efficiency_deduction.NavarreEnergyEfficiencyDeduction
scope Test_W2NA34_Same_Work_Section2_Selected:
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
