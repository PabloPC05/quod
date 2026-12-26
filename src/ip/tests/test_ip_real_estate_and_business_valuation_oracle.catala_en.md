> Module Test_ip_real_estate_and_business_valuation_oracle
> Using Ip_real_estate_and_business_valuation

```catala
#[test]
declaration scope Test_EstateZero_Oracle:
  output result scope Ip_real_estate_and_business_valuation.IpRealEstateValue

scope Test_EstateZero_Oracle:
  definition result.cadastral_value equals $0
  definition result.administrative_checked_value equals $0
  definition result.acquisition_price_value equals $0
  definition result.under_construction equals false
  definition result.construction_investment_value equals $0
  definition result.land_value equals $0
  definition result.timeshare_gives_partial_ownership equals true
  definition result.timeshare_acquisition_price equals $0
  assertion result.real_estate_value = $0

#[test]
declaration scope Test_EstateBelow_Oracle:
  output result scope Ip_real_estate_and_business_valuation.IpRealEstateValue

scope Test_EstateBelow_Oracle:
  definition result.cadastral_value equals -$0.01
  definition result.administrative_checked_value equals -$0.01
  definition result.acquisition_price_value equals -$0.01
  definition result.under_construction equals false
  definition result.construction_investment_value equals $0
  definition result.land_value equals $0
  definition result.timeshare_gives_partial_ownership equals true
  definition result.timeshare_acquisition_price equals $0
  assertion result.real_estate_value = -$0.01

#[test]
declaration scope Test_EstateAt_Oracle:
  output result scope Ip_real_estate_and_business_valuation.IpRealEstateValue

scope Test_EstateAt_Oracle:
  definition result.cadastral_value equals $0
  definition result.administrative_checked_value equals $0
  definition result.acquisition_price_value equals $0
  definition result.under_construction equals false
  definition result.construction_investment_value equals $0
  definition result.land_value equals $0
  definition result.timeshare_gives_partial_ownership equals true
  definition result.timeshare_acquisition_price equals $0
  assertion result.real_estate_value = $0

#[test]
declaration scope Test_EstateAbove_Oracle:
  output result scope Ip_real_estate_and_business_valuation.IpRealEstateValue

scope Test_EstateAbove_Oracle:
  definition result.cadastral_value equals $0.01
  definition result.administrative_checked_value equals $0.01
  definition result.acquisition_price_value equals $0.01
  definition result.under_construction equals false
  definition result.construction_investment_value equals $0
  definition result.land_value equals $0
  definition result.timeshare_gives_partial_ownership equals true
  definition result.timeshare_acquisition_price equals $0
  assertion result.real_estate_value = $0.01

#[test]
declaration scope Test_Construction_Oracle:
  output result scope Ip_real_estate_and_business_valuation.IpRealEstateValue

scope Test_Construction_Oracle:
  definition result.cadastral_value equals $100
  definition result.administrative_checked_value equals $120
  definition result.acquisition_price_value equals $110
  definition result.under_construction equals true
  definition result.construction_investment_value equals $50
  definition result.land_value equals $60
  definition result.timeshare_gives_partial_ownership equals true
  definition result.timeshare_acquisition_price equals $0
  assertion result.real_estate_value = $110

#[test]
declaration scope Test_BusinessBooks_Oracle:
  output result scope Ip_real_estate_and_business_valuation.IpBusinessAssetsValue

scope Test_BusinessBooks_Oracle:
  definition result.accounting_net_equity_value equals $800
  definition result.has_accounting_records equals true
  definition result.business_real_estate_value equals $900
  definition result.real_estate_is_current_assets_of_developer equals true
  definition result.other_rules_value equals $700
  assertion result.business_assets_value = $800

#[test]
declaration scope Test_BusinessNoBooks_Oracle:
  output result scope Ip_real_estate_and_business_valuation.IpBusinessAssetsValue

scope Test_BusinessNoBooks_Oracle:
  definition result.accounting_net_equity_value equals $800
  definition result.has_accounting_records equals false
  definition result.business_real_estate_value equals $900
  definition result.real_estate_is_current_assets_of_developer equals true
  definition result.other_rules_value equals $700
  assertion result.business_assets_value = $700
```
