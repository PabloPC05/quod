> Using Itsgf_taxable_base

# Tests (Coder) — W5-IP-22 Base imponible del ITSGF

```catala
#[test]
declaration scope Test_ItsgfNetTaxableBase_AttributedHalf:
  output result scope Itsgf_taxable_base.ItsgfNetTaxableBase

scope Test_ItsgfNetTaxableBase_AttributedHalf:
  definition result.assets_and_rights_value equals $1,000,000.00
  definition result.real_charges_value equals $100,000.00
  definition result.deductible_debts_value equals $100,000.00
  definition result.attributed_share equals 50%
  assertion result.net_wealth = $800,000.00
  assertion result.taxable_base = $400,000.00

#[test]
declaration scope Test_ItsgfNetTaxableBase_FloorsNegativeBaseAtZero:
  output result scope Itsgf_taxable_base.ItsgfNetTaxableBase

scope Test_ItsgfNetTaxableBase_FloorsNegativeBaseAtZero:
  definition result.assets_and_rights_value equals $10,000.00
  definition result.real_charges_value equals $2,000.00
  definition result.deductible_debts_value equals $20,000.00
  definition result.attributed_share equals 100%
  assertion result.net_wealth = -$12,000.00
  assertion result.taxable_base = $0.00

#[test]
declaration scope Test_ItsgfNetTaxableBase_FloorsBaseAtZero:
  output result scope Itsgf_taxable_base.ItsgfNetTaxableBase

scope Test_ItsgfNetTaxableBase_FloorsBaseAtZero:
  definition result.assets_and_rights_value equals $10,000.00
  definition result.real_charges_value equals $2,000.00
  definition result.deductible_debts_value equals $8,000.00
  definition result.attributed_share equals 100%
  assertion result.net_wealth = $0.00
  assertion result.taxable_base = $0.00
```
