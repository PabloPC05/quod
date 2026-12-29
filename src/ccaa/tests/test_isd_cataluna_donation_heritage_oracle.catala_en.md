> Using Isd_cataluna_donation_heritage

# W8-CT-26 · ISD 2026 · Cataluña · Donaciones · patrimonio cultural · Oracle

El 95 % exige bien calificado y parentesco. La transmisión gratuita a la Generalitat o a un ente local territorial catalán excepciona los cinco años de mantenimiento, sin dispensar los demás requisitos.

```catala

#[test]
declaration scope Test_W8CT26_heritage_value_0_below_Oracle:
  result scope Isd_cataluna_donation_heritage.CataloniaIsdDonationHeritage

scope Test_W8CT26_heritage_value_0_below_Oracle:
  definition result.heritage_value equals -$0.01
  definition result.eligible_relative equals true
  definition result.registered_or_exempt_asset equals true
  definition result.retention_met equals true
  definition result.gratuitous_public_transfer equals false
  assertion (result.historical_heritage_reduction = $0.00)
  assertion (result.historical_heritage_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT26_heritage_value_0_at_Oracle:
  result scope Isd_cataluna_donation_heritage.CataloniaIsdDonationHeritage

scope Test_W8CT26_heritage_value_0_at_Oracle:
  definition result.heritage_value equals $0.00
  definition result.eligible_relative equals true
  definition result.registered_or_exempt_asset equals true
  definition result.retention_met equals true
  definition result.gratuitous_public_transfer equals false
  assertion (result.historical_heritage_reduction = $0.00)
  assertion (result.historical_heritage_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT26_heritage_value_0_above_Oracle:
  result scope Isd_cataluna_donation_heritage.CataloniaIsdDonationHeritage

scope Test_W8CT26_heritage_value_0_above_Oracle:
  definition result.heritage_value equals $0.01
  definition result.eligible_relative equals true
  definition result.registered_or_exempt_asset equals true
  definition result.retention_met equals true
  definition result.gratuitous_public_transfer equals false
  assertion (result.historical_heritage_reduction = $0.01)
  assertion (result.historical_heritage_reduction_exact = 0.0095)

#[test]
declaration scope Test_W8CT26_five_years_Oracle:
  result scope Isd_cataluna_donation_heritage.CataloniaIsdDonationHeritage

scope Test_W8CT26_five_years_Oracle:
  definition result.heritage_value equals $1,000.00
  definition result.eligible_relative equals true
  definition result.registered_or_exempt_asset equals true
  definition result.retention_met equals true
  definition result.gratuitous_public_transfer equals false
  assertion (result.historical_heritage_reduction = $950.00)
  assertion (result.historical_heritage_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT26_public_transfer_Oracle:
  result scope Isd_cataluna_donation_heritage.CataloniaIsdDonationHeritage

scope Test_W8CT26_public_transfer_Oracle:
  definition result.heritage_value equals $1,000.00
  definition result.eligible_relative equals true
  definition result.registered_or_exempt_asset equals true
  definition result.retention_met equals false
  definition result.gratuitous_public_transfer equals true
  assertion (result.historical_heritage_reduction = $950.00)
  assertion (result.historical_heritage_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT26_public_unqualified_Oracle:
  result scope Isd_cataluna_donation_heritage.CataloniaIsdDonationHeritage

scope Test_W8CT26_public_unqualified_Oracle:
  definition result.heritage_value equals $1,000.00
  definition result.eligible_relative equals true
  definition result.registered_or_exempt_asset equals false
  definition result.retention_met equals false
  definition result.gratuitous_public_transfer equals true
  assertion (result.historical_heritage_reduction = $0.00)
  assertion (result.historical_heritage_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT26_eligible_relative_fails_Oracle:
  result scope Isd_cataluna_donation_heritage.CataloniaIsdDonationHeritage

scope Test_W8CT26_eligible_relative_fails_Oracle:
  definition result.heritage_value equals $1,000.00
  definition result.eligible_relative equals false
  definition result.registered_or_exempt_asset equals true
  definition result.retention_met equals true
  definition result.gratuitous_public_transfer equals false
  assertion (result.historical_heritage_reduction = $0.00)
  assertion (result.historical_heritage_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT26_registered_or_exempt_asset_fails_Oracle:
  result scope Isd_cataluna_donation_heritage.CataloniaIsdDonationHeritage

scope Test_W8CT26_registered_or_exempt_asset_fails_Oracle:
  definition result.heritage_value equals $1,000.00
  definition result.eligible_relative equals true
  definition result.registered_or_exempt_asset equals false
  definition result.retention_met equals true
  definition result.gratuitous_public_transfer equals false
  assertion (result.historical_heritage_reduction = $0.00)
  assertion (result.historical_heritage_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT26_retention_met_fails_Oracle:
  result scope Isd_cataluna_donation_heritage.CataloniaIsdDonationHeritage

scope Test_W8CT26_retention_met_fails_Oracle:
  definition result.heritage_value equals $1,000.00
  definition result.eligible_relative equals true
  definition result.registered_or_exempt_asset equals true
  definition result.retention_met equals false
  definition result.gratuitous_public_transfer equals false
  assertion (result.historical_heritage_reduction = $0.00)
  assertion (result.historical_heritage_reduction_exact = 0.0)
```
