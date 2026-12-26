> Using Ip_taxable_event

# Oracle — W5-IP-01 (arts. 1 y 3 LIP)

```catala
#[test]
declaration scope IpTaxableEvent_zero_net_wealth_Oracle:
  output result scope Ip_taxable_event.IpTaxableEvent

scope IpTaxableEvent_zero_net_wealth_Oracle:
  definition result.subject_is_natural_person equals true
  definition result.net_wealth equals $0.00
  definition result.prior_accrual_assets_value equals $0.00
  definition result.transmission_or_loss_proven equals false
  assertion result.taxable_net_wealth = $0.00
  assertion result.subject_to_ip = true

#[test]
declaration scope IpTaxableEvent_negative_net_wealth_Oracle:
  output result scope Ip_taxable_event.IpTaxableEvent

scope IpTaxableEvent_negative_net_wealth_Oracle:
  definition result.subject_is_natural_person equals true
  definition result.net_wealth equals -$0.01
  definition result.prior_accrual_assets_value equals $0.00
  definition result.transmission_or_loss_proven equals false
  assertion result.taxable_net_wealth = -$0.01
  assertion result.subject_to_ip = true

#[test]
declaration scope IpTaxableEvent_presumption_applies_Oracle:
  output result scope Ip_taxable_event.IpTaxableEvent

scope IpTaxableEvent_presumption_applies_Oracle:
  definition result.subject_is_natural_person equals true
  definition result.net_wealth equals $100.00
  definition result.prior_accrual_assets_value equals $25.00
  definition result.transmission_or_loss_proven equals false
  assertion result.presumption_of_continuity = true
  assertion result.presumed_assets_value = $25.00
  assertion result.taxable_net_wealth = $125.00

#[test]
declaration scope IpTaxableEvent_proven_loss_excludes_prior_assets_Oracle:
  output result scope Ip_taxable_event.IpTaxableEvent

scope IpTaxableEvent_proven_loss_excludes_prior_assets_Oracle:
  definition result.subject_is_natural_person equals true
  definition result.net_wealth equals $100.00
  definition result.prior_accrual_assets_value equals $25.00
  definition result.transmission_or_loss_proven equals true
  assertion result.presumption_of_continuity = false
  assertion result.presumed_assets_value = $0.00
  assertion result.taxable_net_wealth = $100.00

#[test]
declaration scope IpTaxableEvent_positive_cent_Oracle:
  output result scope Ip_taxable_event.IpTaxableEvent

scope IpTaxableEvent_positive_cent_Oracle:
  definition result.subject_is_natural_person equals true
  definition result.net_wealth equals $0.01
  definition result.prior_accrual_assets_value equals $0.00
  definition result.transmission_or_loss_proven equals false
  assertion result.taxable_net_wealth = $0.01
  assertion result.subject_to_ip = true
```
