> Using Isd_extremadura_donation_farm

# W8-EX-11 · ISD 2026 · Extremadura · Donaciones · mejora agraria · Oracle

Arts. 28 y 32. Se aplica el 99 % al valor agrario admisible, incluido el usufructo. Se comprueban por separado la exclusión de la misma porción, la opción del art. 25 y la conservación del valor. EX-14 comprueba la incompatibilidad en cuota.

```catala
#[test]
declaration scope Test_W8EX11_Negative_Oracle:
  output result scope Isd_extremadura_donation_farm.ExtremaduraIsdDonationFarm

scope Test_W8EX11_Negative_Oracle:
  definition result.regional_farm_or_usufruct equals (-$0.01)
  definition result.spouse_or_descendant equals true
  definition result.equivalent_spouse equals false
  definition result.state_farm_conditions equals true
  definition result.same_portion_claimed equals false
  definition result.business_option equals false
  definition result.value_preserved equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX11_Zero_Oracle:
  output result scope Isd_extremadura_donation_farm.ExtremaduraIsdDonationFarm

scope Test_W8EX11_Zero_Oracle:
  definition result.regional_farm_or_usufruct equals $0.00
  definition result.spouse_or_descendant equals true
  definition result.equivalent_spouse equals false
  definition result.state_farm_conditions equals true
  definition result.same_portion_claimed equals false
  definition result.business_option equals false
  definition result.value_preserved equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX11_Cent_Oracle:
  output result scope Isd_extremadura_donation_farm.ExtremaduraIsdDonationFarm

scope Test_W8EX11_Cent_Oracle:
  definition result.regional_farm_or_usufruct equals $0.01
  definition result.spouse_or_descendant equals true
  definition result.equivalent_spouse equals false
  definition result.state_farm_conditions equals true
  definition result.same_portion_claimed equals false
  definition result.business_option equals false
  definition result.value_preserved equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  assertion result.farm_reduction = $0.01
  assertion result.farm_reduction_exact = 0.0099
```

```catala
#[test]
declaration scope Test_W8EX11_Whole_Oracle:
  output result scope Isd_extremadura_donation_farm.ExtremaduraIsdDonationFarm

scope Test_W8EX11_Whole_Oracle:
  definition result.regional_farm_or_usufruct equals $100.00
  definition result.spouse_or_descendant equals true
  definition result.equivalent_spouse equals false
  definition result.state_farm_conditions equals true
  definition result.same_portion_claimed equals false
  definition result.business_option equals false
  definition result.value_preserved equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  assertion result.farm_reduction = $99.00
  assertion result.farm_reduction_exact = 99.0
```

```catala
#[test]
declaration scope Test_W8EX11_Fraction_Oracle:
  output result scope Isd_extremadura_donation_farm.ExtremaduraIsdDonationFarm

scope Test_W8EX11_Fraction_Oracle:
  definition result.regional_farm_or_usufruct equals $100.51
  definition result.spouse_or_descendant equals true
  definition result.equivalent_spouse equals false
  definition result.state_farm_conditions equals true
  definition result.same_portion_claimed equals false
  definition result.business_option equals false
  definition result.value_preserved equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  assertion result.farm_reduction = $99.50
  assertion result.farm_reduction_exact = 99.5049
```

```catala
#[test]
declaration scope Test_W8EX11_EquivalentPartner_Oracle:
  output result scope Isd_extremadura_donation_farm.ExtremaduraIsdDonationFarm

scope Test_W8EX11_EquivalentPartner_Oracle:
  definition result.regional_farm_or_usufruct equals $100.00
  definition result.spouse_or_descendant equals false
  definition result.equivalent_spouse equals true
  definition result.state_farm_conditions equals true
  definition result.same_portion_claimed equals false
  definition result.business_option equals false
  definition result.value_preserved equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  assertion result.farm_reduction = $99.00
  assertion result.farm_reduction_exact = 99.0
```

```catala
#[test]
declaration scope Test_W8EX11_Exclusion_spouse_or_descendant_Oracle:
  output result scope Isd_extremadura_donation_farm.ExtremaduraIsdDonationFarm

scope Test_W8EX11_Exclusion_spouse_or_descendant_Oracle:
  definition result.regional_farm_or_usufruct equals $100.00
  definition result.spouse_or_descendant equals false
  definition result.equivalent_spouse equals false
  definition result.state_farm_conditions equals true
  definition result.same_portion_claimed equals false
  definition result.business_option equals false
  definition result.value_preserved equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX11_Exclusion_state_farm_conditions_Oracle:
  output result scope Isd_extremadura_donation_farm.ExtremaduraIsdDonationFarm

scope Test_W8EX11_Exclusion_state_farm_conditions_Oracle:
  definition result.regional_farm_or_usufruct equals $100.00
  definition result.spouse_or_descendant equals true
  definition result.equivalent_spouse equals false
  definition result.state_farm_conditions equals false
  definition result.same_portion_claimed equals false
  definition result.business_option equals false
  definition result.value_preserved equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX11_Exclusion_same_portion_claimed_Oracle:
  output result scope Isd_extremadura_donation_farm.ExtremaduraIsdDonationFarm

scope Test_W8EX11_Exclusion_same_portion_claimed_Oracle:
  definition result.regional_farm_or_usufruct equals $100.00
  definition result.spouse_or_descendant equals true
  definition result.equivalent_spouse equals false
  definition result.state_farm_conditions equals true
  definition result.same_portion_claimed equals true
  definition result.business_option equals false
  definition result.value_preserved equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX11_Exclusion_business_option_Oracle:
  output result scope Isd_extremadura_donation_farm.ExtremaduraIsdDonationFarm

scope Test_W8EX11_Exclusion_business_option_Oracle:
  definition result.regional_farm_or_usufruct equals $100.00
  definition result.spouse_or_descendant equals true
  definition result.equivalent_spouse equals false
  definition result.state_farm_conditions equals true
  definition result.same_portion_claimed equals false
  definition result.business_option equals true
  definition result.value_preserved equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX11_Exclusion_value_preserved_Oracle:
  output result scope Isd_extremadura_donation_farm.ExtremaduraIsdDonationFarm

scope Test_W8EX11_Exclusion_value_preserved_Oracle:
  definition result.regional_farm_or_usufruct equals $100.00
  definition result.spouse_or_descendant equals true
  definition result.equivalent_spouse equals false
  definition result.state_farm_conditions equals true
  definition result.same_portion_claimed equals false
  definition result.business_option equals false
  definition result.value_preserved equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX11_Exclusion_option_valid_Oracle:
  output result scope Isd_extremadura_donation_farm.ExtremaduraIsdDonationFarm

scope Test_W8EX11_Exclusion_option_valid_Oracle:
  definition result.regional_farm_or_usufruct equals $100.00
  definition result.spouse_or_descendant equals true
  definition result.equivalent_spouse equals false
  definition result.state_farm_conditions equals true
  definition result.same_portion_claimed equals false
  definition result.business_option equals false
  definition result.value_preserved equals true
  definition result.option_valid equals false
  definition result.payment_valid equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX11_Exclusion_payment_valid_Oracle:
  output result scope Isd_extremadura_donation_farm.ExtremaduraIsdDonationFarm

scope Test_W8EX11_Exclusion_payment_valid_Oracle:
  definition result.regional_farm_or_usufruct equals $100.00
  definition result.spouse_or_descendant equals true
  definition result.equivalent_spouse equals false
  definition result.state_farm_conditions equals true
  definition result.same_portion_claimed equals false
  definition result.business_option equals false
  definition result.value_preserved equals true
  definition result.option_valid equals true
  definition result.payment_valid equals false
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
```
