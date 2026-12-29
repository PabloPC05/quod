> Using Isd_cataluna_donation_heritage

# W8-CT-26 — Pruebas del Coder

```catala
#[test]
declaration scope Ct26Value0Below:
  output result scope Isd_cataluna_donation_heritage.CataloniaIsdDonationHeritage

scope Ct26Value0Below:
  definition result.heritage_value equals -$0.01
  definition result.eligible_relative equals true
  definition result.registered_or_exempt_asset equals true
  definition result.retention_met equals true
  definition result.gratuitous_public_transfer equals false
  assertion result.historical_heritage_reduction = $0.00
  assertion result.historical_heritage_reduction_exact = 0.00

#[test]
declaration scope Ct26Value0At:
  output result scope Isd_cataluna_donation_heritage.CataloniaIsdDonationHeritage

scope Ct26Value0At:
  definition result.heritage_value equals $0.00
  definition result.eligible_relative equals true
  definition result.registered_or_exempt_asset equals true
  definition result.retention_met equals true
  definition result.gratuitous_public_transfer equals false
  assertion result.historical_heritage_reduction = $0.00
  assertion result.historical_heritage_reduction_exact = 0.00

#[test]
declaration scope Ct26Value0Above:
  output result scope Isd_cataluna_donation_heritage.CataloniaIsdDonationHeritage

scope Ct26Value0Above:
  definition result.heritage_value equals $0.01
  definition result.eligible_relative equals true
  definition result.registered_or_exempt_asset equals true
  definition result.retention_met equals true
  definition result.gratuitous_public_transfer equals false
  assertion result.historical_heritage_reduction = $0.01
  assertion result.historical_heritage_reduction_exact = 0.0095

#[test]
declaration scope Ct26Registered:
  output result scope Isd_cataluna_donation_heritage.CataloniaIsdDonationHeritage

scope Ct26Registered:
  definition result.heritage_value equals $100.00
  definition result.eligible_relative equals true
  definition result.registered_or_exempt_asset equals true
  definition result.retention_met equals true
  definition result.gratuitous_public_transfer equals false
  assertion result.historical_heritage_reduction = $95.00
  assertion result.historical_heritage_reduction_exact = 95.0

#[test]
declaration scope Ct26NoRegistration:
  output result scope Isd_cataluna_donation_heritage.CataloniaIsdDonationHeritage

scope Ct26NoRegistration:
  definition result.heritage_value equals $100.00
  definition result.eligible_relative equals true
  definition result.registered_or_exempt_asset equals false
  definition result.retention_met equals true
  definition result.gratuitous_public_transfer equals false
  assertion result.historical_heritage_reduction = $0.00
  assertion result.historical_heritage_reduction_exact = 0.0

#[test]
declaration scope Ct26NoFamily:
  output result scope Isd_cataluna_donation_heritage.CataloniaIsdDonationHeritage

scope Ct26NoFamily:
  definition result.heritage_value equals $100.00
  definition result.eligible_relative equals false
  definition result.registered_or_exempt_asset equals true
  definition result.retention_met equals true
  definition result.gratuitous_public_transfer equals false
  assertion result.historical_heritage_reduction = $0.00
  assertion result.historical_heritage_reduction_exact = 0.0

#[test]
declaration scope Ct26Retention:
  output result scope Isd_cataluna_donation_heritage.CataloniaIsdDonationHeritage

scope Ct26Retention:
  definition result.heritage_value equals $100.00
  definition result.eligible_relative equals true
  definition result.registered_or_exempt_asset equals true
  definition result.retention_met equals false
  definition result.gratuitous_public_transfer equals false
  assertion result.historical_heritage_reduction = $0.00
  assertion result.historical_heritage_reduction_exact = 0.0

#[test]
declaration scope Ct26PublicTransfer:
  output result scope Isd_cataluna_donation_heritage.CataloniaIsdDonationHeritage

scope Ct26PublicTransfer:
  definition result.heritage_value equals $100.00
  definition result.eligible_relative equals true
  definition result.registered_or_exempt_asset equals true
  definition result.retention_met equals false
  definition result.gratuitous_public_transfer equals true
  assertion result.historical_heritage_reduction = $95.00
  assertion result.historical_heritage_reduction_exact = 95.0

#[test]
declaration scope Ct26HalfCent:
  output result scope Isd_cataluna_donation_heritage.CataloniaIsdDonationHeritage

scope Ct26HalfCent:
  definition result.heritage_value equals $0.10
  definition result.eligible_relative equals true
  definition result.registered_or_exempt_asset equals true
  definition result.retention_met equals true
  definition result.gratuitous_public_transfer equals false
  assertion result.historical_heritage_reduction = $0.10
  assertion result.historical_heritage_reduction_exact = 0.095
```
