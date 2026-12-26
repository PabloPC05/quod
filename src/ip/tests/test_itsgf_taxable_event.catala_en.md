> Using Itsgf_taxable_event
> Using Ip_taxpayer

# Tests (Coder) — W5-IP-21

```catala
#[test]
declaration scope Test_Itsgf_Threshold_At_Zero:
  output result scope Itsgf_taxable_event.ItsgfTaxableEvent
scope Test_Itsgf_Threshold_At_Zero:
  definition result.subject_is_natural_person equals true
  definition result.net_wealth equals $0.00
  definition result.ip_obligation_type equals Personal
  definition result.prior_accrual_assets_value equals $0.00
  definition result.transmission_or_loss_proven equals false
  assertion result.meets_wealth_threshold = false
  assertion result.subject_to_itsgf = false
  assertion result.presumed_assets_value = $0.00
  assertion result.taxable_net_wealth = $0.00

#[test]
declaration scope Test_Itsgf_Negative_Zero_Boundary:
  output result scope Itsgf_taxable_event.ItsgfTaxableEvent
scope Test_Itsgf_Negative_Zero_Boundary:
  definition result.subject_is_natural_person equals true
  definition result.net_wealth equals -$0.01
  definition result.ip_obligation_type equals Personal
  definition result.prior_accrual_assets_value equals -$0.01
  definition result.transmission_or_loss_proven equals false
  assertion result.meets_wealth_threshold = false
  assertion result.subject_to_itsgf = false
  assertion result.presumed_assets_value = $0.00
  assertion result.taxable_net_wealth = -$0.01

#[test]
declaration scope Test_Itsgf_One_Cent_Above_Zero:
  output result scope Itsgf_taxable_event.ItsgfTaxableEvent
scope Test_Itsgf_One_Cent_Above_Zero:
  definition result.subject_is_natural_person equals true
  definition result.net_wealth equals $0.01
  definition result.ip_obligation_type equals Personal
  definition result.prior_accrual_assets_value equals $0.01
  definition result.transmission_or_loss_proven equals false
  assertion result.meets_wealth_threshold = false
  assertion result.subject_to_itsgf = false
  assertion result.presumed_assets_value = $0.01
  assertion result.taxable_net_wealth = $0.01

#[test]
declaration scope Test_Itsgf_Threshold_Below:
  output result scope Itsgf_taxable_event.ItsgfTaxableEvent
scope Test_Itsgf_Threshold_Below:
  definition result.subject_is_natural_person equals true
  definition result.net_wealth equals $2,999,999.99
  definition result.ip_obligation_type equals Real
  definition result.prior_accrual_assets_value equals $2,999,999.99
  definition result.transmission_or_loss_proven equals false
  assertion result.meets_wealth_threshold = false
  assertion result.subject_to_itsgf = false
  assertion result.presumed_assets_value = $2,999,999.99

#[test]
declaration scope Test_Itsgf_Threshold_At:
  output result scope Itsgf_taxable_event.ItsgfTaxableEvent
scope Test_Itsgf_Threshold_At:
  definition result.subject_is_natural_person equals true
  definition result.net_wealth equals $3,000,000.00
  definition result.ip_obligation_type equals Personal
  definition result.prior_accrual_assets_value equals $3,000,000.00
  definition result.transmission_or_loss_proven equals false
  assertion result.meets_wealth_threshold = false
  assertion result.subject_to_itsgf = false
  assertion result.presumed_assets_value = $3,000,000.00

#[test]
declaration scope Test_Itsgf_Threshold_Above:
  output result scope Itsgf_taxable_event.ItsgfTaxableEvent
scope Test_Itsgf_Threshold_Above:
  definition result.subject_is_natural_person equals true
  definition result.net_wealth equals $3,000,000.01
  definition result.ip_obligation_type equals Personal
  definition result.prior_accrual_assets_value equals $3,000,000.00
  definition result.transmission_or_loss_proven equals false
  assertion result.meets_wealth_threshold = true
  assertion result.subject_to_itsgf = true
  assertion result.presumed_assets_value = $3,000,000.00

#[test]
declaration scope Test_Itsgf_NoObligation:
  output result scope Itsgf_taxable_event.ItsgfTaxableEvent
scope Test_Itsgf_NoObligation:
  definition result.subject_is_natural_person equals true
  definition result.net_wealth equals $3,100,000.00
  definition result.ip_obligation_type equals NoObligation
  definition result.prior_accrual_assets_value equals -$5.00
  definition result.transmission_or_loss_proven equals false
  assertion result.meets_wealth_threshold = true
  assertion result.subject_to_itsgf = false
  assertion result.presumed_assets_value = $0.00

#[test]
declaration scope Test_Itsgf_Transmission_Proven:
  output result scope Itsgf_taxable_event.ItsgfTaxableEvent
scope Test_Itsgf_Transmission_Proven:
  definition result.subject_is_natural_person equals true
  definition result.net_wealth equals $3,100,000.00
  definition result.ip_obligation_type equals Real
  definition result.prior_accrual_assets_value equals $1,000.00
  definition result.transmission_or_loss_proven equals true
  assertion result.meets_wealth_threshold = true
  assertion result.subject_to_itsgf = true
  assertion result.presumed_assets_value = $0.00

#[test]
declaration scope Test_Itsgf_Non_Natural_Person:
  output result scope Itsgf_taxable_event.ItsgfTaxableEvent
scope Test_Itsgf_Non_Natural_Person:
  definition result.subject_is_natural_person equals false
  definition result.net_wealth equals $3,100,000.00
  definition result.ip_obligation_type equals Personal
  definition result.prior_accrual_assets_value equals $0.00
  definition result.transmission_or_loss_proven equals false
  assertion result.meets_wealth_threshold = true
  assertion result.subject_to_itsgf = false

#[test]
declaration scope Test_Itsgf_Exempt_Assets_Remission:
  output result scope Itsgf_taxable_event.ItsgfExemptAssets
scope Test_Itsgf_Exempt_Assets_Remission:
  definition result.ip_exempt_assets_value equals $250,000.00
  assertion result.exempt_assets_value = $250,000.00
```
