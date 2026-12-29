> Using Isd_extremadura_donation_home
> Using Fiscal_types

# W8-EX-08 — Pruebas del Coder

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeBeforeReform:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeBeforeReform:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $100.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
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
  definition result.accrual_date equals |2026-08-04|
  definition result.recorded_maintenance_commitment equals false
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 0.0
  assertion result.first_home_reduction = $0.00
  assertion result.version_applicable = false
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeFromReform:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeFromReform:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $100.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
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
  definition result.accrual_date equals |2026-08-05|
  definition result.recorded_maintenance_commitment equals false
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 100.0
  assertion result.first_home_reduction = $100.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeAfterReform:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeAfterReform:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $100.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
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
  definition result.accrual_date equals |2026-08-06|
  definition result.recorded_maintenance_commitment equals false
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 100.0
  assertion result.first_home_reduction = $100.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeAge0:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeAge0:
  definition result.descendant equals true
  definition result.completed_age equals 0
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $100.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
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
  definition result.recorded_maintenance_commitment equals false
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 100.0
  assertion result.first_home_reduction = $100.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeAge35:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeAge35:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $100.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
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
  definition result.recorded_maintenance_commitment equals false
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 100.0
  assertion result.first_home_reduction = $100.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeAge36:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeAge36:
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $100.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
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
  definition result.recorded_maintenance_commitment equals false
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 0.0
  assertion result.first_home_reduction = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeAge37:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeAge37:
  definition result.descendant equals true
  definition result.completed_age equals 37
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $100.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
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
  definition result.recorded_maintenance_commitment equals false
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 0.0
  assertion result.first_home_reduction = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeIncomeTaxBases30000Zero:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeIncomeTaxBases30000Zero:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $100.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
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
  definition result.recorded_maintenance_commitment equals false
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 100.0
  assertion result.first_home_reduction = $100.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeIncomeTaxBases30000Below:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeIncomeTaxBases30000Below:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $29,999.99
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $100.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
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
  definition result.recorded_maintenance_commitment equals false
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 100.0
  assertion result.first_home_reduction = $100.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeIncomeTaxBases30000At:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeIncomeTaxBases30000At:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $30,000.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $100.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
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
  definition result.recorded_maintenance_commitment equals false
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 100.0
  assertion result.first_home_reduction = $100.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeIncomeTaxBases30000Above:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeIncomeTaxBases30000Above:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $30,000.01
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $100.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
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
  definition result.recorded_maintenance_commitment equals false
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 0.0
  assertion result.first_home_reduction = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeIncomeTaxBases55000Zero:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeIncomeTaxBases55000Zero:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Joint
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $100.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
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
  definition result.recorded_maintenance_commitment equals false
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 100.0
  assertion result.first_home_reduction = $100.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeIncomeTaxBases55000Below:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeIncomeTaxBases55000Below:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Joint
  definition result.income_tax_bases equals $54,999.99
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $100.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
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
  definition result.recorded_maintenance_commitment equals false
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 100.0
  assertion result.first_home_reduction = $100.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeIncomeTaxBases55000At:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeIncomeTaxBases55000At:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Joint
  definition result.income_tax_bases equals $55,000.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $100.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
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
  definition result.recorded_maintenance_commitment equals false
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 100.0
  assertion result.first_home_reduction = $100.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeIncomeTaxBases55000Above:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeIncomeTaxBases55000Above:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Joint
  definition result.income_tax_bases equals $55,000.01
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $100.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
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
  definition result.recorded_maintenance_commitment equals false
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 0.0
  assertion result.first_home_reduction = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomePreexistingWealth402678Zero:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomePreexistingWealth402678Zero:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $100.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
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
  definition result.recorded_maintenance_commitment equals false
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 100.0
  assertion result.first_home_reduction = $100.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomePreexistingWealth402678Below:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomePreexistingWealth402678Below:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $402,678.10
  definition result.gift_amount equals $100.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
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
  definition result.recorded_maintenance_commitment equals false
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 100.0
  assertion result.first_home_reduction = $100.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomePreexistingWealth402678At:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomePreexistingWealth402678At:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $402,678.11
  definition result.gift_amount equals $100.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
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
  definition result.recorded_maintenance_commitment equals false
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 100.0
  assertion result.first_home_reduction = $100.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomePreexistingWealth402678Above:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomePreexistingWealth402678Above:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $402,678.12
  definition result.gift_amount equals $100.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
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
  definition result.recorded_maintenance_commitment equals false
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 0.0
  assertion result.first_home_reduction = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeCashBelow:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeCashBelow:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals -$0.01
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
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
  definition result.recorded_maintenance_commitment equals false
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 0.0
  assertion result.first_home_reduction = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeCashAt:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeCashAt:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $0.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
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
  definition result.recorded_maintenance_commitment equals false
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 0.0
  assertion result.first_home_reduction = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeCashAbove:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeCashAbove:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $0.01
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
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
  definition result.recorded_maintenance_commitment equals false
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 0.01
  assertion result.first_home_reduction = $0.01
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeCashBelowDeed:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeCashBelowDeed:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $9,999.99
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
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
  definition result.recorded_maintenance_commitment equals false
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 9999.99
  assertion result.first_home_reduction = $9,999.99
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeCashAtDeed:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeCashAtDeed:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $10,000.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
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
  definition result.recorded_maintenance_commitment equals false
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 10000.0
  assertion result.first_home_reduction = $10,000.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeCashAboveDeed:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeCashAboveDeed:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $10,000.01
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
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
  definition result.recorded_maintenance_commitment equals false
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 0.0
  assertion result.first_home_reduction = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomePriorBelow:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomePriorBelow:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $100.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $9,899.99
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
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
  definition result.recorded_maintenance_commitment equals false
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 100.0
  assertion result.first_home_reduction = $100.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomePriorAt:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomePriorAt:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $100.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $9,900.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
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
  definition result.recorded_maintenance_commitment equals false
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 100.0
  assertion result.first_home_reduction = $100.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomePriorAbove:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomePriorAbove:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $100.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $9,900.01
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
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
  definition result.recorded_maintenance_commitment equals false
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 0.0
  assertion result.first_home_reduction = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomePurchaseBefore:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomePurchaseBefore:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $100.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-27|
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
  definition result.recorded_maintenance_commitment equals false
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 100.0
  assertion result.first_home_reduction = $100.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomePurchaseAt:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomePurchaseAt:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $100.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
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
  definition result.recorded_maintenance_commitment equals false
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 100.0
  assertion result.first_home_reduction = $100.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomePurchaseLate:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomePurchaseLate:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $100.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-03-01|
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
  definition result.recorded_maintenance_commitment equals false
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 0.0
  assertion result.first_home_reduction = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomePurchaseAlreadyBought:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomePurchaseAlreadyBought:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $100.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2026-08-30|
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
  definition result.recorded_maintenance_commitment equals false
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 0.0
  assertion result.first_home_reduction = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeSuccessive:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeSuccessive:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $100.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-07-31|
  definition result.acquisition_date equals |2027-02-28|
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
  definition result.recorded_maintenance_commitment equals false
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 0.0
  assertion result.first_home_reduction = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeCorrected:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeCorrected:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $100.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
  definition result.deed_date equals Absent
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
  definition result.recorded_maintenance_commitment equals false
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 100.0
  assertion result.first_home_reduction = $100.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeDeniedDescendant:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeDeniedDescendant:
  definition result.descendant equals false
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $100.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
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
  definition result.recorded_maintenance_commitment equals false
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 0.0
  assertion result.first_home_reduction = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeDeniedDocumentedPurpose:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeDeniedDocumentedPurpose:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $100.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
  definition result.deed_date equals Absent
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
  definition result.recorded_maintenance_commitment equals false
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 0.0
  assertion result.first_home_reduction = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeDeniedTransferProven:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeDeniedTransferProven:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $100.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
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
  definition result.recorded_maintenance_commitment equals false
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 0.0
  assertion result.first_home_reduction = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeDeniedOptionValid:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeDeniedOptionValid:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $100.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
  definition result.deed_date equals Absent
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
  definition result.recorded_maintenance_commitment equals false
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 0.0
  assertion result.first_home_reduction = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeDeniedPaymentValid:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeDeniedPaymentValid:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $100.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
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
  definition result.payment_valid equals false
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals false
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 0.0
  assertion result.first_home_reduction = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeDeniedRetainedOrDeath:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeDeniedRetainedOrDeath:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $100.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
  definition result.deed_date equals Absent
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
  definition result.recorded_maintenance_commitment equals false
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 0.0
  assertion result.first_home_reduction = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeDeniedOwnershipCompliant:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeDeniedOwnershipCompliant:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $100.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
  definition result.deed_date equals Absent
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
  definition result.recorded_maintenance_commitment equals false
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 0.0
  assertion result.first_home_reduction = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeDeniedFirstHomeInRegion:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeDeniedFirstHomeInRegion:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $100.00
  definition result.cash_gift equals true
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
  definition result.deed_date equals Absent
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
  definition result.recorded_maintenance_commitment equals false
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 0.0
  assertion result.first_home_reduction = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeCashLimitBelow:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeCashLimitBelow:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $199,999.99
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
  definition result.recorded_maintenance_commitment equals false
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 199999.99
  assertion result.first_home_reduction = $199,999.99
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeCashLimitAt:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeCashLimitAt:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $200,000.00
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
  definition result.recorded_maintenance_commitment equals false
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 200000.0
  assertion result.first_home_reduction = $200,000.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeCashLimitAbove:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeCashLimitAbove:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $200,000.01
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
  definition result.recorded_maintenance_commitment equals false
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 200000.0
  assertion result.first_home_reduction = $200,000.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeHouseLimitZero:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeHouseLimitZero:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $0.00
  definition result.cash_gift equals false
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
  assertion result.first_home_reduction_exact = 0.0
  assertion result.first_home_reduction = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeHouseLimitBelow:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeHouseLimitBelow:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $199,999.99
  definition result.cash_gift equals false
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
  assertion result.first_home_reduction_exact = 199999.99
  assertion result.first_home_reduction = $199,999.99
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeHouseLimitAt:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeHouseLimitAt:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $200,000.00
  definition result.cash_gift equals false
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
  assertion result.first_home_reduction_exact = 200000.0
  assertion result.first_home_reduction = $200,000.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeHouseLimitAbove:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeHouseLimitAbove:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $200,000.01
  definition result.cash_gift equals false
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
  assertion result.first_home_reduction_exact = 200000.0
  assertion result.first_home_reduction = $200,000.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeDeniedDeedDate:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeDeniedDeedDate:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $100.00
  definition result.cash_gift equals false
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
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
  assertion result.first_home_reduction_exact = 0.0
  assertion result.first_home_reduction = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeDeniedRecordedMaintenanceCommitment:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeDeniedRecordedMaintenanceCommitment:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $100.00
  definition result.cash_gift equals false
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
  definition result.recorded_maintenance_commitment equals false
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 0.0
  assertion result.first_home_reduction = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeCorrectedHouse:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeCorrectedHouse:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $100.00
  definition result.cash_gift equals false
  definition result.land_gift equals false
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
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
  assertion result.first_home_reduction_exact = 100.0
  assertion result.first_home_reduction = $100.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeLandLimitZero:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeLandLimitZero:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $0.00
  definition result.cash_gift equals false
  definition result.land_gift equals true
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Present content |2030-08-31|
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 0.0
  assertion result.first_home_reduction = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeLandLimitBelow:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeLandLimitBelow:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $119,999.99
  definition result.cash_gift equals false
  definition result.land_gift equals true
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Present content |2030-08-31|
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 119999.99
  assertion result.first_home_reduction = $119,999.99
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeLandLimitAt:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeLandLimitAt:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $120,000.00
  definition result.cash_gift equals false
  definition result.land_gift equals true
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Present content |2030-08-31|
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 120000.0
  assertion result.first_home_reduction = $120,000.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeLandLimitAbove:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeLandLimitAbove:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $120,000.01
  definition result.cash_gift equals false
  definition result.land_gift equals true
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Present content |2030-08-31|
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 120000.0
  assertion result.first_home_reduction = $120,000.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeBuildBefore:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeBuildBefore:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $100.00
  definition result.cash_gift equals false
  definition result.land_gift equals true
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Present content |2030-08-30|
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 100.0
  assertion result.first_home_reduction = $100.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeBuildAt:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeBuildAt:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $100.00
  definition result.cash_gift equals false
  definition result.land_gift equals true
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Present content |2030-08-31|
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 100.0
  assertion result.first_home_reduction = $100.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeBuildLate:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeBuildLate:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $100.00
  definition result.cash_gift equals false
  definition result.land_gift equals true
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Present content |2030-09-01|
  definition result.correction_in_time equals false
  definition result.documented_purpose equals true
  definition result.transfer_proven equals true
  definition result.first_home_in_region equals true
  definition result.ownership_compliant equals true
  definition result.retained_or_death equals true
  definition result.occupancy_certificate equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 0.0
  assertion result.first_home_reduction = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeDeniedOccupancyCertificate:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeDeniedOccupancyCertificate:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $100.00
  definition result.cash_gift equals false
  definition result.land_gift equals true
  definition result.previous_same_donor_gifts equals $0.00
  definition result.first_gift_date equals |2026-08-31|
  definition result.acquisition_date equals |2027-02-28|
  definition result.deed_date equals Present content |2026-08-31|
  definition result.completion_date equals Present content |2030-08-31|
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
  assertion result.first_home_reduction_exact = 0.0
  assertion result.first_home_reduction = $0.00
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationHomeDeniedCompletionDate:
  output result scope Isd_extremadura_donation_home.ExtremaduraIsdDonationHome

scope TestExtremaduraIsdDonationHomeDeniedCompletionDate:
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.filing_mode equals Individual
  definition result.income_tax_bases equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.gift_amount equals $100.00
  definition result.cash_gift equals false
  definition result.land_gift equals true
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
  definition result.occupancy_certificate equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.recorded_maintenance_commitment equals true
  definition result.donation_date equals |2026-08-31|
  assertion result.first_home_reduction_exact = 0.0
  assertion result.first_home_reduction = $0.00
  assertion result.version_applicable = true
```
