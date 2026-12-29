> Using Isd_extremadura_donation_base

# W8-EX-13 · ISD 2026 · Extremadura · Donaciones · base liquidable y acumulación · Oracle

Art. 32. Los tres años del art. 30 LISD se filtran antes de formar la lista. Se contrasta el saldo individual con signo frente al estatal y se suman los antecedentes admisibles y el incremento por desmembración solo a la base teórica.

```catala
#[test]
declaration scope Test_W8EX13_Negative_Oracle:
  output result scope Isd_extremadura_donation_base.ExtremaduraIsdDonationBase

scope Test_W8EX13_Negative_Oracle:
  definition result.taxable_base equals (-$0.01)
  definition result.state_comparator equals $0.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.first_home_reduction_exact equals 0.0
  definition result.investment_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.sponsorship_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.state_difference = $0.00
```

```catala
#[test]
declaration scope Test_W8EX13_Zero_Oracle:
  output result scope Isd_extremadura_donation_base.ExtremaduraIsdDonationBase

scope Test_W8EX13_Zero_Oracle:
  definition result.taxable_base equals $0.00
  definition result.state_comparator equals $0.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.first_home_reduction_exact equals 0.0
  definition result.investment_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.sponsorship_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.state_difference = $0.00
```

```catala
#[test]
declaration scope Test_W8EX13_Cent_Oracle:
  output result scope Isd_extremadura_donation_base.ExtremaduraIsdDonationBase

scope Test_W8EX13_Cent_Oracle:
  definition result.taxable_base equals $0.01
  definition result.state_comparator equals $0.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.first_home_reduction_exact equals 0.0
  definition result.investment_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.sponsorship_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $0.01
  assertion result.state_difference = $0.01
```

```catala
#[test]
declaration scope Test_W8EX13_NoHistory_Oracle:
  output result scope Isd_extremadura_donation_base.ExtremaduraIsdDonationBase

scope Test_W8EX13_NoHistory_Oracle:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $100.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.first_home_reduction_exact equals 0.0
  definition result.investment_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.sponsorship_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $100.00
  assertion result.theoretical_taxable_base = $100.00
  assertion result.state_difference = $0.00
```

```catala
#[test]
declaration scope Test_W8EX13_Outside_Oracle:
  output result scope Isd_extremadura_donation_base.ExtremaduraIsdDonationBase

scope Test_W8EX13_Outside_Oracle:
  # Devengo el 31-08-2026. El llamador filtra la adquisición del 2023-08-30 por la ventana de 3 años.
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $100.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.first_home_reduction_exact equals 0.0
  definition result.investment_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.sponsorship_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $100.00
  assertion result.theoretical_taxable_base = $100.00
  assertion result.state_difference = $0.00
```

```catala
#[test]
declaration scope Test_W8EX13_WindowEnd_Oracle:
  output result scope Isd_extremadura_donation_base.ExtremaduraIsdDonationBase

scope Test_W8EX13_WindowEnd_Oracle:
  # Devengo el 31-08-2026. El llamador filtra la adquisición del 2023-08-31 por la ventana de 3 años.
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $100.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals [$25.00]
  definition result.split_ownership_increment equals $0.00
  definition result.first_home_reduction_exact equals 0.0
  definition result.investment_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.sponsorship_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $100.00
  assertion result.theoretical_taxable_base = $125.00
  assertion result.state_difference = $0.00
```

```catala
#[test]
declaration scope Test_W8EX13_Inside_Oracle:
  output result scope Isd_extremadura_donation_base.ExtremaduraIsdDonationBase

scope Test_W8EX13_Inside_Oracle:
  # Devengo el 31-08-2026. El llamador filtra la adquisición del 2023-09-01 por la ventana de 3 años.
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $100.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals [$25.00]
  definition result.split_ownership_increment equals $0.00
  definition result.first_home_reduction_exact equals 0.0
  definition result.investment_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.sponsorship_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $100.00
  assertion result.theoretical_taxable_base = $125.00
  assertion result.state_difference = $0.00
```

```catala
#[test]
declaration scope Test_W8EX13_EarlierTransfers_Oracle:
  output result scope Isd_extremadura_donation_base.ExtremaduraIsdDonationBase

scope Test_W8EX13_EarlierTransfers_Oracle:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $100.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals [$20.00; $30.00]
  definition result.split_ownership_increment equals $15.00
  definition result.first_home_reduction_exact equals 0.0
  definition result.investment_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.sponsorship_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $100.00
  assertion result.theoretical_taxable_base = $165.00
  assertion result.state_difference = $0.00
```

```catala
#[test]
declaration scope Test_W8EX13_HigherThanState_Oracle:
  output result scope Isd_extremadura_donation_base.ExtremaduraIsdDonationBase

scope Test_W8EX13_HigherThanState_Oracle:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.first_home_reduction_exact equals 0.0
  definition result.investment_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.sponsorship_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $100.00
  assertion result.theoretical_taxable_base = $100.00
  assertion result.state_difference = $20.00
```

```catala
#[test]
declaration scope Test_W8EX13_Exhausted_Oracle:
  output result scope Isd_extremadura_donation_base.ExtremaduraIsdDonationBase

scope Test_W8EX13_Exhausted_Oracle:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $100.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals [$30.00]
  definition result.split_ownership_increment equals $0.00
  definition result.first_home_reduction_exact equals 0.0
  definition result.investment_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.sponsorship_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 101.0
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $30.00
  assertion result.state_difference = (-$100.00)
```

```catala
#[test]
declaration scope Test_W8EX13_OnlyState_Oracle:
  output result scope Isd_extremadura_donation_base.ExtremaduraIsdDonationBase

scope Test_W8EX13_OnlyState_Oracle:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $75.00
  definition result.retained_state_reductions equals 25.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.first_home_reduction_exact equals 0.0
  definition result.investment_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.sponsorship_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $75.00
  assertion result.theoretical_taxable_base = $75.00
  assertion result.state_difference = $0.00
```

```catala
#[test]
declaration scope Test_W8EX13_FractionalBalance_Oracle:
  output result scope Isd_extremadura_donation_base.ExtremaduraIsdDonationBase

scope Test_W8EX13_FractionalBalance_Oracle:
  # 100 − 0,004 − 0,014 = 99,982. Las dos reducciones no se redondean por separado.
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $100.00
  definition result.retained_state_reductions equals 0.004
  definition result.prior_reduced_bases equals [$20.00]
  definition result.split_ownership_increment equals $0.00
  definition result.first_home_reduction_exact equals 0.0
  definition result.investment_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.sponsorship_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.014
  assertion result.reduced_taxable_base = $99.98
  assertion result.theoretical_taxable_base = $119.98
  assertion result.state_difference = (-$0.02)
```

```catala
#[test]
declaration scope Test_W8EX13_SeparateGifts_Oracle:
  output result scope Isd_extremadura_donation_base.ExtremaduraIsdDonationBase

scope Test_W8EX13_SeparateGifts_Oracle:
  # 100 − 10 − 20 − 30 − 5 − 5 = 30. Porciones independientes.
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $100.00
  definition result.retained_state_reductions equals 10.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.first_home_reduction_exact equals 20.0
  definition result.investment_reduction_exact equals 30.0
  definition result.farm_reduction_exact equals 0.0
  definition result.sponsorship_reduction_exact equals 5.0
  definition result.family_business_reduction_exact equals 5.0
  assertion result.reduced_taxable_base = $30.00
  assertion result.theoretical_taxable_base = $30.00
  assertion result.state_difference = (-$70.00)
```

```catala
#[test]
declaration scope Test_W8EX13_FarmOnly_Oracle:
  output result scope Isd_extremadura_donation_base.ExtremaduraIsdDonationBase

scope Test_W8EX13_FarmOnly_Oracle:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $100.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.first_home_reduction_exact equals 0.0
  definition result.investment_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 99.0
  definition result.sponsorship_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $1.00
  assertion result.theoretical_taxable_base = $1.00
  assertion result.state_difference = (-$99.00)
```
