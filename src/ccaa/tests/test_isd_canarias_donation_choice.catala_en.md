> Using Isd_canarias_donation_choice

# W8-CA-14 · Coder · ADR 083 · ISD 2026 · Canarias · Donaciones · opción estatal y exclusión por bien

```catala
# Debe fallar una aserción del contrato al ejecutar con -s Reject_CA14_Negative.
declaration scope Reject_CA14_Negative:
  output result scope Isd_canarias_donation_choice.IsdCanariasDonationChoice

scope Reject_CA14_Negative:
  definition result.regional_amount equals -$0.01
  definition result.state_business_reduction equals $95.00
  definition result.state_heritage_reduction equals $0.00
  definition result.regional_improvement equals true
  definition result.state_preferred_on_tie equals false
  definition result.other_nature_benefit_claimed equals false

#[test]
declaration scope Test_CA14_Zero:
  output result scope Isd_canarias_donation_choice.IsdCanariasDonationChoice

scope Test_CA14_Zero:
  definition result.regional_amount equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.state_heritage_reduction equals $0.00
  definition result.regional_improvement equals true
  definition result.state_preferred_on_tie equals false
  definition result.other_nature_benefit_claimed equals false
  assertion result.selected_reduction = $0.00
  assertion result.replaced_state_reduction_amount = $0.00
  assertion result.regional_selected = false

#[test]
declaration scope Test_CA14_Cent:
  output result scope Isd_canarias_donation_choice.IsdCanariasDonationChoice

scope Test_CA14_Cent:
  definition result.regional_amount equals $0.01
  definition result.state_business_reduction equals $0.00
  definition result.state_heritage_reduction equals $0.00
  definition result.regional_improvement equals true
  definition result.state_preferred_on_tie equals false
  definition result.other_nature_benefit_claimed equals false
  assertion result.selected_reduction = $0.01
  assertion result.replaced_state_reduction_amount = $0.00
  assertion result.regional_selected = true

#[test]
declaration scope Test_CA14_Improvement:
  output result scope Isd_canarias_donation_choice.IsdCanariasDonationChoice

scope Test_CA14_Improvement:
  definition result.regional_amount equals $100.00
  definition result.state_business_reduction equals $95.00
  definition result.state_heritage_reduction equals $0.00
  definition result.regional_improvement equals true
  definition result.state_preferred_on_tie equals false
  definition result.other_nature_benefit_claimed equals false
  assertion result.selected_reduction = $100.00
  assertion result.replaced_state_reduction_amount = $95.00
  assertion result.regional_selected = true

#[test]
declaration scope Test_CA14_StateBusiness:
  output result scope Isd_canarias_donation_choice.IsdCanariasDonationChoice

scope Test_CA14_StateBusiness:
  definition result.regional_amount equals $85.00
  definition result.state_business_reduction equals $95.00
  definition result.state_heritage_reduction equals $0.00
  definition result.regional_improvement equals true
  definition result.state_preferred_on_tie equals false
  definition result.other_nature_benefit_claimed equals false
  assertion result.selected_reduction = $95.00
  assertion result.replaced_state_reduction_amount = $0.00
  assertion result.regional_selected = false

#[test]
declaration scope Test_CA14_Heritage:
  output result scope Isd_canarias_donation_choice.IsdCanariasDonationChoice

scope Test_CA14_Heritage:
  definition result.regional_amount equals $100.00
  definition result.state_business_reduction equals $95.00
  definition result.state_heritage_reduction equals $120.00
  definition result.regional_improvement equals true
  definition result.state_preferred_on_tie equals false
  definition result.other_nature_benefit_claimed equals false
  assertion result.selected_reduction = $120.00
  assertion result.replaced_state_reduction_amount = $0.00
  assertion result.regional_selected = false

#[test]
declaration scope Test_CA14_TieRegional:
  output result scope Isd_canarias_donation_choice.IsdCanariasDonationChoice

scope Test_CA14_TieRegional:
  definition result.regional_amount equals $95.00
  definition result.state_business_reduction equals $95.00
  definition result.state_heritage_reduction equals $0.00
  definition result.regional_improvement equals true
  definition result.state_preferred_on_tie equals false
  definition result.other_nature_benefit_claimed equals false
  assertion result.selected_reduction = $95.00
  assertion result.replaced_state_reduction_amount = $95.00
  assertion result.regional_selected = true

#[test]
declaration scope Test_CA14_TieState:
  output result scope Isd_canarias_donation_choice.IsdCanariasDonationChoice

scope Test_CA14_TieState:
  definition result.regional_amount equals $95.00
  definition result.state_business_reduction equals $95.00
  definition result.state_heritage_reduction equals $0.00
  definition result.regional_improvement equals true
  definition result.state_preferred_on_tie equals true
  definition result.other_nature_benefit_claimed equals false
  assertion result.selected_reduction = $95.00
  assertion result.replaced_state_reduction_amount = $0.00
  assertion result.regional_selected = false

#[test]
declaration scope Test_CA14_Own:
  output result scope Isd_canarias_donation_choice.IsdCanariasDonationChoice

scope Test_CA14_Own:
  definition result.regional_amount equals $100.00
  definition result.state_business_reduction equals $95.00
  definition result.state_heritage_reduction equals $0.00
  definition result.regional_improvement equals false
  definition result.state_preferred_on_tie equals false
  definition result.other_nature_benefit_claimed equals false
  assertion result.selected_reduction = $100.00
  assertion result.replaced_state_reduction_amount = $0.00
  assertion result.regional_selected = true

#[test]
declaration scope Test_CA14_Overlap:
  output result scope Isd_canarias_donation_choice.IsdCanariasDonationChoice

scope Test_CA14_Overlap:
  definition result.regional_amount equals $100.00
  definition result.state_business_reduction equals $95.00
  definition result.state_heritage_reduction equals $0.00
  definition result.regional_improvement equals true
  definition result.state_preferred_on_tie equals false
  definition result.other_nature_benefit_claimed equals true
  assertion result.selected_reduction = $0.00
  assertion result.replaced_state_reduction_amount = $0.00
  assertion result.regional_selected = false
```
