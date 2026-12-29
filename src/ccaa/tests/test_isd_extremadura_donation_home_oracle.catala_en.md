> Using Isd_extremadura_donation_home
> Using Fiscal_types

# W8-EX-08 · ISD 2026 · Extremadura · Donaciones · dinero, vivienda y solar · Oracle

Arts. 21 a 23 y 52. Se distingue el límite de escritura acumulado en tres años del tope del 100 % por vía. La rectificación en un mes y la permanencia de cinco años llegan como hechos acreditados. Se prueban las fechas de adquisición y de obra desde su inicio propio.

```catala
#[test]
declaration scope Test_W8EX08_August4_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_August4_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-04|
  definition result.acquisition_date equals |2026-10-01|
  definition result.deed_date equals Present content |2026-08-04|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-04|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-04|
  assertion result.version_applicable = false
```

```catala
#[test]
declaration scope Test_W8EX08_August5_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_August5_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-05|
  definition result.acquisition_date equals |2026-10-01|
  definition result.deed_date equals Present content |2026-08-05|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-05|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-05|
  assertion result.first_home_reduction = $8,000.00
  assertion result.first_home_reduction_exact = 8000.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_August6_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_August6_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-06|
  definition result.acquisition_date equals |2026-10-01|
  definition result.deed_date equals Present content |2026-08-06|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-06|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-06|
  assertion result.first_home_reduction = $8,000.00
  assertion result.first_home_reduction_exact = 8000.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_Negative_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_Negative_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals (-$0.01)
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-10-01|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_Zero_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_Zero_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $0.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-10-01|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_Cent_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_Cent_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $0.01
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-10-01|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $0.01
  assertion result.first_home_reduction_exact = 0.01
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_Age0_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_Age0_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 0
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-10-01|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $8,000.00
  assertion result.first_home_reduction_exact = 8000.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_Age35_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_Age35_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-10-01|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $8,000.00
  assertion result.first_home_reduction_exact = 8000.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_Age36_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_Age36_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-10-01|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_Age37_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_Age37_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 37
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-10-01|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_IncomeTaxBasesIndividualZero_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_IncomeTaxBasesIndividualZero_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-10-01|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $8,000.00
  assertion result.first_home_reduction_exact = 8000.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_IncomeTaxBasesIndividualBelow_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_IncomeTaxBasesIndividualBelow_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $29,999.99
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-10-01|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $8,000.00
  assertion result.first_home_reduction_exact = 8000.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_IncomeTaxBasesIndividualLimit_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_IncomeTaxBasesIndividualLimit_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $30,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-10-01|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $8,000.00
  assertion result.first_home_reduction_exact = 8000.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_IncomeTaxBasesIndividualAbove_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_IncomeTaxBasesIndividualAbove_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $30,000.01
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-10-01|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_IncomeTaxBasesJointZero_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_IncomeTaxBasesJointZero_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Joint
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-10-01|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $8,000.00
  assertion result.first_home_reduction_exact = 8000.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_IncomeTaxBasesJointBelow_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_IncomeTaxBasesJointBelow_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Joint
  definition result.income_tax_bases equals $54,999.99
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-10-01|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $8,000.00
  assertion result.first_home_reduction_exact = 8000.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_IncomeTaxBasesJointLimit_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_IncomeTaxBasesJointLimit_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Joint
  definition result.income_tax_bases equals $55,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-10-01|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $8,000.00
  assertion result.first_home_reduction_exact = 8000.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_IncomeTaxBasesJointAbove_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_IncomeTaxBasesJointAbove_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Joint
  definition result.income_tax_bases equals $55,000.01
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-10-01|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_PreexistingWealthIndividualZero_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_PreexistingWealthIndividualZero_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-10-01|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $8,000.00
  assertion result.first_home_reduction_exact = 8000.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_PreexistingWealthIndividualBelow_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_PreexistingWealthIndividualBelow_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $402,678.10
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-10-01|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $8,000.00
  assertion result.first_home_reduction_exact = 8000.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_PreexistingWealthIndividualLimit_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_PreexistingWealthIndividualLimit_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $402,678.11
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-10-01|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $8,000.00
  assertion result.first_home_reduction_exact = 8000.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_PreexistingWealthIndividualAbove_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_PreexistingWealthIndividualAbove_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $402,678.12
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-10-01|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_CashZero_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_CashZero_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $0.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-10-01|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_CashBelow_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_CashBelow_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $199,999.99
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-10-01|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $199,999.99
  assertion result.first_home_reduction_exact = 199999.99
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_CashLimit_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_CashLimit_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $200,000.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-10-01|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $200,000.00
  assertion result.first_home_reduction_exact = 200000.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_CashAbove_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_CashAbove_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $200,000.01
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-10-01|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $200,000.00
  assertion result.first_home_reduction_exact = 200000.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_CashNoOwnership_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_CashNoOwnership_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-10-01|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals false
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_CashNotRetained_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_CashNotRetained_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-10-01|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals false
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_CashNoPurpose_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_CashNoPurpose_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-10-01|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals false
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_CashRectified_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_CashRectified_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-10-01|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals true
  definition result.documented_purpose equals false
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $8,000.00
  assertion result.first_home_reduction_exact = 8000.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_HouseZero_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_HouseZero_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $0.00
  definition result.cash_gift equals false
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-08-31|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals false
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_HouseBelow_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_HouseBelow_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $199,999.99
  definition result.cash_gift equals false
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-08-31|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals false
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $199,999.99
  assertion result.first_home_reduction_exact = 199999.99
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_HouseLimit_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_HouseLimit_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $200,000.00
  definition result.cash_gift equals false
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-08-31|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals false
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $200,000.00
  assertion result.first_home_reduction_exact = 200000.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_HouseAbove_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_HouseAbove_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $200,000.01
  definition result.cash_gift equals false
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-08-31|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals false
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $200,000.00
  assertion result.first_home_reduction_exact = 200000.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_HouseNoOwnership_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_HouseNoOwnership_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals false
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-08-31|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals false
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals false
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_HouseNotRetained_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_HouseNotRetained_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals false
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-08-31|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals false
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals false
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_HouseNoPurpose_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_HouseNoPurpose_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals false
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-08-31|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals false
  definition result.transfer_proven equals false
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_HouseRectified_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_HouseRectified_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals false
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-08-31|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals true
  definition result.documented_purpose equals false
  definition result.transfer_proven equals false
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $8,000.00
  assertion result.first_home_reduction_exact = 8000.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_LandZero_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_LandZero_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $0.00
  definition result.cash_gift equals false
  definition result.land_gift equals true
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-08-31|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Present content |2030-08-31|
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals false
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_LandBelow_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_LandBelow_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $119,999.99
  definition result.cash_gift equals false
  definition result.land_gift equals true
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-08-31|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Present content |2030-08-31|
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals false
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $119,999.99
  assertion result.first_home_reduction_exact = 119999.99
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_LandLimit_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_LandLimit_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $120,000.00
  definition result.cash_gift equals false
  definition result.land_gift equals true
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-08-31|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Present content |2030-08-31|
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals false
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $120,000.00
  assertion result.first_home_reduction_exact = 120000.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_LandAbove_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_LandAbove_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $120,000.01
  definition result.cash_gift equals false
  definition result.land_gift equals true
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-08-31|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Present content |2030-08-31|
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals false
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $120,000.00
  assertion result.first_home_reduction_exact = 120000.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_LandNoOwnership_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_LandNoOwnership_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals false
  definition result.land_gift equals true
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-08-31|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Present content |2030-08-31|
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals false
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals false
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_LandNotRetained_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_LandNotRetained_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals false
  definition result.land_gift equals true
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-08-31|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Present content |2030-08-31|
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals false
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals false
  definition result.occupancy_certificate equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_LandNoPurpose_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_LandNoPurpose_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals false
  definition result.land_gift equals true
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-08-31|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Present content |2030-08-31|
  definition result.correction_in_time equals false
  definition result.documented_purpose equals false
  definition result.transfer_proven equals false
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_LandRectified_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_LandRectified_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals false
  definition result.land_gift equals true
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-08-31|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Present content |2030-08-31|
  definition result.correction_in_time equals true
  definition result.documented_purpose equals false
  definition result.transfer_proven equals false
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $8,000.00
  assertion result.first_home_reduction_exact = 8000.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_PrivateBelow_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_PrivateBelow_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $9,999.99
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-10-01|
  definition result.deed_date equals Absent
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $9,999.99
  assertion result.first_home_reduction_exact = 9999.99
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_PrivateEqual_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_PrivateEqual_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $10,000.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-10-01|
  definition result.deed_date equals Absent
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $10,000.00
  assertion result.first_home_reduction_exact = 10000.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_PrivateAbove_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_PrivateAbove_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $10,000.01
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-10-01|
  definition result.deed_date equals Absent
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_CumulativeZero_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_CumulativeZero_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-10-01|
  definition result.deed_date equals Absent
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $8,000.00
  assertion result.first_home_reduction_exact = 8000.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_CumulativeBelow_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_CumulativeBelow_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $1,999.99
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-10-01|
  definition result.deed_date equals Absent
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $8,000.00
  assertion result.first_home_reduction_exact = 8000.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_CumulativeEqual_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_CumulativeEqual_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $2,000.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-10-01|
  definition result.deed_date equals Absent
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $8,000.00
  assertion result.first_home_reduction_exact = 8000.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_CumulativeAbove_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_CumulativeAbove_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $2,000.01
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-10-01|
  definition result.deed_date equals Absent
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_AccumulatedWithDeed_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_AccumulatedWithDeed_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $2,000.01
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-10-01|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $8,000.00
  assertion result.first_home_reduction_exact = 8000.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_Missing_transfer_proven_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_Missing_transfer_proven_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-10-01|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals false
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_Missing_first_home_in_region_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_Missing_first_home_in_region_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-10-01|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals false
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_Missing_descendant_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_Missing_descendant_Oracle:
  definition result.descendant equals false
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-10-01|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_Missing_option_valid_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_Missing_option_valid_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-10-01|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals false
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_Missing_payment_valid_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_Missing_payment_valid_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-10-01|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals false
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_HouseNoCommitment_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_HouseNoCommitment_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals false
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-08-31|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals false
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals false
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_HouseNoDeed_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_HouseNoDeed_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals false
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-08-31|
  definition result.deed_date equals Absent
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals false
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_LandNoCertificate_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_LandNoCertificate_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals false
  definition result.land_gift equals true
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-08-31|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Present content |2030-08-31|
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals false
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_ConstructionImmediate_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_ConstructionImmediate_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals false
  definition result.land_gift equals true
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-08-31|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Present content |2026-08-31|
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals false
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $8,000.00
  assertion result.first_home_reduction_exact = 8000.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_ConstructionBefore_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_ConstructionBefore_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals false
  definition result.land_gift equals true
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-08-31|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Present content |2030-08-30|
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals false
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $8,000.00
  assertion result.first_home_reduction_exact = 8000.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_ConstructionDue_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_ConstructionDue_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals false
  definition result.land_gift equals true
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-08-31|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Present content |2030-08-31|
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals false
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $8,000.00
  assertion result.first_home_reduction_exact = 8000.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_ConstructionLate_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_ConstructionLate_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals false
  definition result.land_gift equals true
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-08-31|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Present content |2030-09-01|
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals false
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_PurchasePrevious_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_PurchasePrevious_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-08-30|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_PurchaseSameDay_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_PurchaseSameDay_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-08-31|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $8,000.00
  assertion result.first_home_reduction_exact = 8000.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_PurchaseBefore_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_PurchaseBefore_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-27|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $8,000.00
  assertion result.first_home_reduction_exact = 8000.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_PurchaseDue_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_PurchaseDue_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $8,000.00
  assertion result.first_home_reduction_exact = 8000.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_PurchaseLate_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_PurchaseLate_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-03-01|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope Test_W8EX08_FirstGiftControls_Oracle:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope Test_W8EX08_FirstGiftControls_Oracle:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $20,000.00
  definition result.preexisting_wealth equals $10,000.00
  definition result.gift_amount equals $8,000.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $500.00
  definition result.first_gift_date equals |2026-08-05|
  definition result.acquisition_date equals |2027-02-06|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Absent
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
  assertion result.version_applicable = true
```
