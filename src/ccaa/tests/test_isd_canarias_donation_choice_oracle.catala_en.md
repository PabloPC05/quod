> Using Isd_canarias_donation_choice

# W8-CA-14 · Oracle · Donaciones · opción estatal y exclusión por bien

BOC-j-2009-90008, arts. 25. ADR 083, §§ 1, 2 y 7.

Cuando se elige la mejora empresarial sólo se comunica como sustituida la reducción estatal de la misma porción. La reducción propia y la conservación del patrimonio histórico estatal se prueban por separado. En empate se respeta la preferencia acreditada.

## Mejora, beneficio propio y alternativa estatal

```catala
#[test]
declaration scope Test_W8_CA_14_Improvement_Oracle:
  output result scope Isd_canarias_donation_choice.IsdCanariasDonationChoice
scope Test_W8_CA_14_Improvement_Oracle:
  definition result.regional_amount equals $950.00
  definition result.state_business_reduction equals $900.00
  definition result.state_heritage_reduction equals $0.00
  definition result.regional_improvement equals true
  definition result.state_preferred_on_tie equals false
  definition result.other_nature_benefit_claimed equals false
  assertion result.selected_reduction = $950.00
  assertion result.replaced_state_reduction_amount = $900.00
  assertion result.regional_selected = true

#[test]
declaration scope Test_W8_CA_14_StateWins_Oracle:
  output result scope Isd_canarias_donation_choice.IsdCanariasDonationChoice
scope Test_W8_CA_14_StateWins_Oracle:
  definition result.regional_amount equals $899.99
  definition result.state_business_reduction equals $900.00
  definition result.state_heritage_reduction equals $0.00
  definition result.regional_improvement equals true
  definition result.state_preferred_on_tie equals false
  definition result.other_nature_benefit_claimed equals false
  assertion result.selected_reduction = $900.00
  assertion result.replaced_state_reduction_amount = $0.00
  assertion result.regional_selected = false

#[test]
declaration scope Test_W8_CA_14_StateTie_Oracle:
  output result scope Isd_canarias_donation_choice.IsdCanariasDonationChoice
scope Test_W8_CA_14_StateTie_Oracle:
  definition result.regional_amount equals $900.00
  definition result.state_business_reduction equals $900.00
  definition result.state_heritage_reduction equals $0.00
  definition result.regional_improvement equals true
  definition result.state_preferred_on_tie equals true
  definition result.other_nature_benefit_claimed equals false
  assertion result.selected_reduction = $900.00
  assertion result.replaced_state_reduction_amount = $0.00
  assertion result.regional_selected = false

#[test]
declaration scope Test_W8_CA_14_RegionalTie_Oracle:
  output result scope Isd_canarias_donation_choice.IsdCanariasDonationChoice
scope Test_W8_CA_14_RegionalTie_Oracle:
  definition result.regional_amount equals $900.00
  definition result.state_business_reduction equals $900.00
  definition result.state_heritage_reduction equals $0.00
  definition result.regional_improvement equals true
  definition result.state_preferred_on_tie equals false
  definition result.other_nature_benefit_claimed equals false
  assertion result.selected_reduction = $900.00
  assertion result.replaced_state_reduction_amount = $900.00
  assertion result.regional_selected = true

#[test]
declaration scope Test_W8_CA_14_StateOnly_Oracle:
  output result scope Isd_canarias_donation_choice.IsdCanariasDonationChoice
scope Test_W8_CA_14_StateOnly_Oracle:
  definition result.regional_amount equals $0.00
  definition result.state_business_reduction equals $900.00
  definition result.state_heritage_reduction equals $0.00
  definition result.regional_improvement equals true
  definition result.state_preferred_on_tie equals false
  definition result.other_nature_benefit_claimed equals false
  assertion result.selected_reduction = $900.00
  assertion result.replaced_state_reduction_amount = $0.00
  assertion result.regional_selected = false

#[test]
declaration scope Test_W8_CA_14_Incompatible_Oracle:
  output result scope Isd_canarias_donation_choice.IsdCanariasDonationChoice
scope Test_W8_CA_14_Incompatible_Oracle:
  definition result.regional_amount equals $950.00
  definition result.state_business_reduction equals $900.00
  definition result.state_heritage_reduction equals $0.00
  definition result.regional_improvement equals true
  definition result.state_preferred_on_tie equals false
  definition result.other_nature_benefit_claimed equals true
  assertion result.selected_reduction = $0.00
  assertion result.replaced_state_reduction_amount = $0.00
  assertion result.regional_selected = false
```

## Importes sin sustitución empresarial

```catala
#[test]
declaration scope Test_W8_CA_14_Zero_Oracle:
  output result scope Isd_canarias_donation_choice.IsdCanariasDonationChoice
scope Test_W8_CA_14_Zero_Oracle:
  definition result.regional_amount equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.state_heritage_reduction equals $0.00
  definition result.regional_improvement equals false
  definition result.state_preferred_on_tie equals false
  definition result.other_nature_benefit_claimed equals false
  assertion result.selected_reduction = $0.00
  assertion result.replaced_state_reduction_amount = $0.00
  assertion result.regional_selected = false

#[test]
declaration scope Test_W8_CA_14_Cent_Oracle:
  output result scope Isd_canarias_donation_choice.IsdCanariasDonationChoice
scope Test_W8_CA_14_Cent_Oracle:
  definition result.regional_amount equals $0.01
  definition result.state_business_reduction equals $0.00
  definition result.state_heritage_reduction equals $0.00
  definition result.regional_improvement equals false
  definition result.state_preferred_on_tie equals false
  definition result.other_nature_benefit_claimed equals false
  assertion result.selected_reduction = $0.01
  assertion result.replaced_state_reduction_amount = $0.00
  assertion result.regional_selected = true

#[test]
declaration scope Test_W8_CA_14_Own_Oracle:
  output result scope Isd_canarias_donation_choice.IsdCanariasDonationChoice
scope Test_W8_CA_14_Own_Oracle:
  definition result.regional_amount equals $850.00
  definition result.state_business_reduction equals $0.00
  definition result.state_heritage_reduction equals $0.00
  definition result.regional_improvement equals false
  definition result.state_preferred_on_tie equals false
  definition result.other_nature_benefit_claimed equals false
  assertion result.selected_reduction = $850.00
  assertion result.replaced_state_reduction_amount = $0.00
  assertion result.regional_selected = true

#[test]
declaration scope Test_W8_CA_14_Heritage_Oracle:
  output result scope Isd_canarias_donation_choice.IsdCanariasDonationChoice
scope Test_W8_CA_14_Heritage_Oracle:
  definition result.regional_amount equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.state_heritage_reduction equals $950.00
  definition result.regional_improvement equals false
  definition result.state_preferred_on_tie equals false
  definition result.other_nature_benefit_claimed equals false
  assertion result.selected_reduction = $950.00
  assertion result.replaced_state_reduction_amount = $0.00
  assertion result.regional_selected = false

# Una rectificación de −0,01 € ajusta la reducción estatal subsistente.
#[test]
declaration scope Test_W8_CA_14_CorrectedHeritage_Oracle:
  output result scope Isd_canarias_donation_choice.IsdCanariasDonationChoice
scope Test_W8_CA_14_CorrectedHeritage_Oracle:
  definition result.regional_amount equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.state_heritage_reduction equals ($950.00 + (-$0.01))
  definition result.regional_improvement equals false
  definition result.state_preferred_on_tie equals false
  definition result.other_nature_benefit_claimed equals false
  assertion result.selected_reduction = $949.99
  assertion result.replaced_state_reduction_amount = $0.00
  assertion result.regional_selected = false
```
