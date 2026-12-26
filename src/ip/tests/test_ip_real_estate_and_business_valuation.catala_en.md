> Using Ip_real_estate_and_business_valuation

# Tests (Coder) — W5-IP-08 — Valoración de los bienes inmuebles y de los bienes afectos a actividades empresariales

```catala
#[test]
declaration scope Test_Zero_Boundary_Below:
  output result scope Ip_real_estate_and_business_valuation.IpRealEstateValue

scope Test_Zero_Boundary_Below:
  definition result.cadastral_value equals -$0.01
  definition result.administrative_checked_value equals $0.00
  definition result.acquisition_price_value equals $0.00
  definition result.under_construction equals false
  definition result.construction_investment_value equals $0.00
  definition result.land_value equals $0.00
  definition result.timeshare_gives_partial_ownership equals true
  definition result.timeshare_acquisition_price equals $0.00
  assertion result.real_estate_value = $0.00

#[test]
declaration scope Test_Zero_Boundary_At:
  output result scope Ip_real_estate_and_business_valuation.IpRealEstateValue

scope Test_Zero_Boundary_At:
  definition result.cadastral_value equals $0.00
  definition result.administrative_checked_value equals $0.00
  definition result.acquisition_price_value equals $0.00
  definition result.under_construction equals false
  definition result.construction_investment_value equals $0.00
  definition result.land_value equals $0.00
  definition result.timeshare_gives_partial_ownership equals true
  definition result.timeshare_acquisition_price equals $0.00
  assertion result.real_estate_value = $0.00

#[test]
declaration scope Test_Zero_Boundary_Above:
  output result scope Ip_real_estate_and_business_valuation.IpRealEstateValue

scope Test_Zero_Boundary_Above:
  definition result.cadastral_value equals $0.01
  definition result.administrative_checked_value equals $0.00
  definition result.acquisition_price_value equals $0.00
  definition result.under_construction equals false
  definition result.construction_investment_value equals $0.00
  definition result.land_value equals $0.00
  definition result.timeshare_gives_partial_ownership equals true
  definition result.timeshare_acquisition_price equals $0.00
  assertion result.real_estate_value = $0.01

#[test]
declaration scope Test_Zero_Boundary_Zero:
  output result scope Ip_real_estate_and_business_valuation.IpRealEstateValue

scope Test_Zero_Boundary_Zero:
  definition result.cadastral_value equals $0.00
  definition result.administrative_checked_value equals $0.00
  definition result.acquisition_price_value equals $0.00
  definition result.under_construction equals false
  definition result.construction_investment_value equals $0.00
  definition result.land_value equals $0.00
  definition result.timeshare_gives_partial_ownership equals true
  definition result.timeshare_acquisition_price equals $0.00
  assertion result.real_estate_value = $0.00

#[test]
declaration scope Test_Under_Construction:
  output result scope Ip_real_estate_and_business_valuation.IpRealEstateValue

scope Test_Under_Construction:
  definition result.cadastral_value equals $5.00
  definition result.administrative_checked_value equals $6.00
  definition result.acquisition_price_value equals $7.00
  definition result.under_construction equals true
  definition result.construction_investment_value equals $20.00
  definition result.land_value equals $30.00
  definition result.timeshare_gives_partial_ownership equals true
  definition result.timeshare_acquisition_price equals $9.00
  assertion result.real_estate_value = $50.00

#[test]
declaration scope Test_Empty_Business_Accounting:
  output result scope Ip_real_estate_and_business_valuation.IpBusinessAssetsValue

scope Test_Empty_Business_Accounting:
  definition result.accounting_net_equity_value equals $0.00
  definition result.has_accounting_records equals false
  definition result.business_real_estate_value equals $0.00
  definition result.real_estate_is_current_assets_of_developer equals false
  definition result.other_rules_value equals $0.00
  assertion result.business_assets_value = $0.00

```
