> Module Test_Ip_taxable_event
> Using Ip_taxable_event

# Tests (Coder) — W5-IP-01 Naturaleza y hecho imponible del Impuesto sobre el Patrimonio: patrimonio neto y presunción de continuidad

```catala
#[test]
declaration scope Test_W5IP01_Net_Wealth_0:
  output result scope Ip_taxable_event.IpTaxableEvent

scope Test_W5IP01_Net_Wealth_0:
  definition result.subject_is_natural_person equals true
  definition result.net_wealth equals -$0.01
  definition result.prior_accrual_assets_value equals $0.00
  definition result.transmission_or_loss_proven equals false
  assertion result.presumption_of_continuity = true
  assertion result.presumed_assets_value = $0.00
  assertion result.taxable_net_wealth = -$0.01
  assertion result.subject_to_ip = true

#[test]
declaration scope Test_W5IP01_Net_Wealth_1:
  output result scope Ip_taxable_event.IpTaxableEvent

scope Test_W5IP01_Net_Wealth_1:
  definition result.subject_is_natural_person equals true
  definition result.net_wealth equals $0.00
  definition result.prior_accrual_assets_value equals $0.00
  definition result.transmission_or_loss_proven equals false
  assertion result.presumption_of_continuity = true
  assertion result.presumed_assets_value = $0.00
  assertion result.taxable_net_wealth = $0.00
  assertion result.subject_to_ip = true

#[test]
declaration scope Test_W5IP01_Net_Wealth_2:
  output result scope Ip_taxable_event.IpTaxableEvent

scope Test_W5IP01_Net_Wealth_2:
  definition result.subject_is_natural_person equals true
  definition result.net_wealth equals $0.01
  definition result.prior_accrual_assets_value equals $0.00
  definition result.transmission_or_loss_proven equals false
  assertion result.presumption_of_continuity = true
  assertion result.presumed_assets_value = $0.00
  assertion result.taxable_net_wealth = $0.01
  assertion result.subject_to_ip = true

#[test]
declaration scope Test_W5IP01_Transmission_Proven:
  output result scope Ip_taxable_event.IpTaxableEvent

scope Test_W5IP01_Transmission_Proven:
  definition result.subject_is_natural_person equals true
  definition result.net_wealth equals $1.00
  definition result.prior_accrual_assets_value equals $50.00
  definition result.transmission_or_loss_proven equals true
  assertion result.presumption_of_continuity = false
  assertion result.presumed_assets_value = $0.00
  assertion result.taxable_net_wealth = $1.00
#[test]
declaration scope Test_W5IP01_Net_Wealth_Above_By_Two_Cents:
  output result scope Ip_taxable_event.IpTaxableEvent

scope Test_W5IP01_Net_Wealth_Above_By_Two_Cents:
  definition result.subject_is_natural_person equals true
  definition result.net_wealth equals $0.02
  definition result.prior_accrual_assets_value equals $0.00
  definition result.transmission_or_loss_proven equals false
  assertion result.taxable_net_wealth = $0.02
```
