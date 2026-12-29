> Using Isd_extremadura_donation_farm

# W8-EX-11 — Pruebas del Coder

```catala
#[test]
declaration scope TestExtremaduraIsdDonationFarmFarmBelow:
  output result scope Isd_extremadura_donation_farm.ExtremaduraIsdDonationFarm

scope TestExtremaduraIsdDonationFarmFarmBelow:
  definition result.regional_farm_or_usufruct equals -$0.01
  definition result.spouse_or_descendant equals true
  definition result.equivalent_spouse equals false
  definition result.state_farm_conditions equals true
  definition result.same_portion_claimed equals false
  definition result.business_option equals false
  definition result.value_preserved equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  assertion result.farm_reduction_exact = 0.00
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationFarmFarmAt:
  output result scope Isd_extremadura_donation_farm.ExtremaduraIsdDonationFarm

scope TestExtremaduraIsdDonationFarmFarmAt:
  definition result.regional_farm_or_usufruct equals $0.00
  definition result.spouse_or_descendant equals true
  definition result.equivalent_spouse equals false
  definition result.state_farm_conditions equals true
  definition result.same_portion_claimed equals false
  definition result.business_option equals false
  definition result.value_preserved equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  assertion result.farm_reduction_exact = 0.00
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationFarmFarmAbove:
  output result scope Isd_extremadura_donation_farm.ExtremaduraIsdDonationFarm

scope TestExtremaduraIsdDonationFarmFarmAbove:
  definition result.regional_farm_or_usufruct equals $0.01
  definition result.spouse_or_descendant equals true
  definition result.equivalent_spouse equals false
  definition result.state_farm_conditions equals true
  definition result.same_portion_claimed equals false
  definition result.business_option equals false
  definition result.value_preserved equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  assertion result.farm_reduction_exact = 0.0099
  assertion result.farm_reduction = $0.01
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationFarmUsufruct:
  output result scope Isd_extremadura_donation_farm.ExtremaduraIsdDonationFarm

scope TestExtremaduraIsdDonationFarmUsufruct:
  definition result.regional_farm_or_usufruct equals $100.01
  definition result.spouse_or_descendant equals false
  definition result.equivalent_spouse equals true
  definition result.state_farm_conditions equals true
  definition result.same_portion_claimed equals false
  definition result.business_option equals false
  definition result.value_preserved equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  assertion result.farm_reduction_exact = 99.0099
  assertion result.farm_reduction = $99.01
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationFarmDeniedSpouseOrDescendant:
  output result scope Isd_extremadura_donation_farm.ExtremaduraIsdDonationFarm

scope TestExtremaduraIsdDonationFarmDeniedSpouseOrDescendant:
  definition result.regional_farm_or_usufruct equals $100.00
  definition result.spouse_or_descendant equals false
  definition result.equivalent_spouse equals false
  definition result.state_farm_conditions equals true
  definition result.same_portion_claimed equals false
  definition result.business_option equals false
  definition result.value_preserved equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  assertion result.farm_reduction_exact = 0.0
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationFarmDeniedStateFarmConditions:
  output result scope Isd_extremadura_donation_farm.ExtremaduraIsdDonationFarm

scope TestExtremaduraIsdDonationFarmDeniedStateFarmConditions:
  definition result.regional_farm_or_usufruct equals $100.00
  definition result.spouse_or_descendant equals true
  definition result.equivalent_spouse equals false
  definition result.state_farm_conditions equals false
  definition result.same_portion_claimed equals false
  definition result.business_option equals false
  definition result.value_preserved equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  assertion result.farm_reduction_exact = 0.0
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationFarmDeniedValuePreserved:
  output result scope Isd_extremadura_donation_farm.ExtremaduraIsdDonationFarm

scope TestExtremaduraIsdDonationFarmDeniedValuePreserved:
  definition result.regional_farm_or_usufruct equals $100.00
  definition result.spouse_or_descendant equals true
  definition result.equivalent_spouse equals false
  definition result.state_farm_conditions equals true
  definition result.same_portion_claimed equals false
  definition result.business_option equals false
  definition result.value_preserved equals false
  definition result.option_valid equals true
  definition result.payment_valid equals true
  assertion result.farm_reduction_exact = 0.0
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationFarmDeniedSamePortionClaimed:
  output result scope Isd_extremadura_donation_farm.ExtremaduraIsdDonationFarm

scope TestExtremaduraIsdDonationFarmDeniedSamePortionClaimed:
  definition result.regional_farm_or_usufruct equals $100.00
  definition result.spouse_or_descendant equals true
  definition result.equivalent_spouse equals false
  definition result.state_farm_conditions equals true
  definition result.same_portion_claimed equals true
  definition result.business_option equals false
  definition result.value_preserved equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  assertion result.farm_reduction_exact = 0.0
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationFarmDeniedBusinessOption:
  output result scope Isd_extremadura_donation_farm.ExtremaduraIsdDonationFarm

scope TestExtremaduraIsdDonationFarmDeniedBusinessOption:
  definition result.regional_farm_or_usufruct equals $100.00
  definition result.spouse_or_descendant equals true
  definition result.equivalent_spouse equals false
  definition result.state_farm_conditions equals true
  definition result.same_portion_claimed equals false
  definition result.business_option equals true
  definition result.value_preserved equals true
  definition result.option_valid equals true
  definition result.payment_valid equals true
  assertion result.farm_reduction_exact = 0.0
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationFarmDeniedOptionValid:
  output result scope Isd_extremadura_donation_farm.ExtremaduraIsdDonationFarm

scope TestExtremaduraIsdDonationFarmDeniedOptionValid:
  definition result.regional_farm_or_usufruct equals $100.00
  definition result.spouse_or_descendant equals true
  definition result.equivalent_spouse equals false
  definition result.state_farm_conditions equals true
  definition result.same_portion_claimed equals false
  definition result.business_option equals false
  definition result.value_preserved equals true
  definition result.option_valid equals false
  definition result.payment_valid equals true
  assertion result.farm_reduction_exact = 0.0
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationFarmDeniedPaymentValid:
  output result scope Isd_extremadura_donation_farm.ExtremaduraIsdDonationFarm

scope TestExtremaduraIsdDonationFarmDeniedPaymentValid:
  definition result.regional_farm_or_usufruct equals $100.00
  definition result.spouse_or_descendant equals true
  definition result.equivalent_spouse equals false
  definition result.state_farm_conditions equals true
  definition result.same_portion_claimed equals false
  definition result.business_option equals false
  definition result.value_preserved equals true
  definition result.option_valid equals true
  definition result.payment_valid equals false
  assertion result.farm_reduction_exact = 0.0
  assertion result.farm_reduction = $0.00
```
