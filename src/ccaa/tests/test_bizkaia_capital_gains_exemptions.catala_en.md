> Using Bizkaia_capital_gains_exemptions

# Fronteras W2-BI-10 — arts. 42, 48 y 49

Se ejercitan los umbrales monetarios de `$400,000.00` y `$240,000.00`, los porcentajes del 50 % y 100 %, pérdida negativa y divisor cero.

```catala
#[test]
declaration scope Test_BI10_Over65_400k:
  output result scope Bizkaia_capital_gains_exemptions.BizkaiaCapitalGainsExemption
scope Test_BI10_Over65_400k:
  definition result.exemption_ground equals PrimaryResidenceOver65
  definition result.capital_gain_or_loss equals $400,000.00
  definition result.taxpayer_age equals 66
  definition result.legally_dependent_severe_or_great_dependency equals false
  definition result.amount_destined_to_life_annuity equals $0
  definition result.total_proceeds equals $0
  definition result.reinvested_amount equals $0
  assertion result.exempt_capital_gain = $400,000.00
  assertion result.taxable_capital_gain = $0

#[test]
declaration scope Test_BI10_Over65_39999999:
  output result scope Bizkaia_capital_gains_exemptions.BizkaiaCapitalGainsExemption
scope Test_BI10_Over65_39999999:
  definition result.exemption_ground equals PrimaryResidenceOver65
  definition result.capital_gain_or_loss equals $399,999.99
  definition result.taxpayer_age equals 66
  definition result.legally_dependent_severe_or_great_dependency equals false
  definition result.amount_destined_to_life_annuity equals $0
  definition result.total_proceeds equals $0
  definition result.reinvested_amount equals $0
  assertion result.exempt_capital_gain = $399,999.99

#[test]
declaration scope Test_BI10_Over65_400001:
  output result scope Bizkaia_capital_gains_exemptions.BizkaiaCapitalGainsExemption
scope Test_BI10_Over65_400001:
  definition result.exemption_ground equals PrimaryResidenceOver65
  definition result.capital_gain_or_loss equals $400,000.01
  definition result.taxpayer_age equals 66
  definition result.legally_dependent_severe_or_great_dependency equals false
  definition result.amount_destined_to_life_annuity equals $0
  definition result.total_proceeds equals $0
  definition result.reinvested_amount equals $0
  assertion result.exempt_capital_gain = $400,000.00

#[test]
declaration scope Test_BI10_LifeAnnuity_240k:
  output result scope Bizkaia_capital_gains_exemptions.BizkaiaCapitalGainsExemption
scope Test_BI10_LifeAnnuity_240k:
  definition result.exemption_ground equals LifeAnnuityOver65
  definition result.capital_gain_or_loss equals $300,000.00
  definition result.taxpayer_age equals 66
  definition result.legally_dependent_severe_or_great_dependency equals false
  definition result.amount_destined_to_life_annuity equals $240,000.00
  definition result.total_proceeds equals $300,000.00
  definition result.reinvested_amount equals $0
  assertion result.exempt_capital_gain = $240,000.00

#[test]
declaration scope Test_BI10_LifeAnnuity_23999999:
  output result scope Bizkaia_capital_gains_exemptions.BizkaiaCapitalGainsExemption
scope Test_BI10_LifeAnnuity_23999999:
  definition result.exemption_ground equals LifeAnnuityOver65
  definition result.capital_gain_or_loss equals $300,000.00
  definition result.taxpayer_age equals 66
  definition result.legally_dependent_severe_or_great_dependency equals false
  definition result.amount_destined_to_life_annuity equals $239,999.99
  definition result.total_proceeds equals $300,000.00
  definition result.reinvested_amount equals $0
  assertion result.exempt_capital_gain = $239,999.99

#[test]
declaration scope Test_BI10_LifeAnnuity_240k01:
  output result scope Bizkaia_capital_gains_exemptions.BizkaiaCapitalGainsExemption
scope Test_BI10_LifeAnnuity_240k01:
  definition result.exemption_ground equals LifeAnnuityOver65
  definition result.capital_gain_or_loss equals $300,000.00
  definition result.taxpayer_age equals 66
  definition result.legally_dependent_severe_or_great_dependency equals false
  definition result.amount_destined_to_life_annuity equals $240,000.01
  definition result.total_proceeds equals $300,000.00
  definition result.reinvested_amount equals $0
  assertion result.exempt_capital_gain = $240,000.00

#[test]
declaration scope Test_BI10_Reinvestment_Half:
  output result scope Bizkaia_capital_gains_exemptions.BizkaiaCapitalGainsExemption
scope Test_BI10_Reinvestment_Half:
  definition result.exemption_ground equals PrimaryResidenceReinvestment
  definition result.capital_gain_or_loss equals $100,000.00
  definition result.taxpayer_age equals 40
  definition result.legally_dependent_severe_or_great_dependency equals false
  definition result.amount_destined_to_life_annuity equals $0
  definition result.total_proceeds equals $200,000.00
  definition result.reinvested_amount equals $100,000.00
  assertion result.exempt_capital_gain = $50,000.00

#[test]
declaration scope Test_BI10_Reinvestment_Full:
  output result scope Bizkaia_capital_gains_exemptions.BizkaiaCapitalGainsExemption
scope Test_BI10_Reinvestment_Full:
  definition result.exemption_ground equals PrimaryResidenceReinvestment
  definition result.capital_gain_or_loss equals $100,000.00
  definition result.taxpayer_age equals 40
  definition result.legally_dependent_severe_or_great_dependency equals false
  definition result.amount_destined_to_life_annuity equals $0
  definition result.total_proceeds equals $100,000.00
  definition result.reinvested_amount equals $100,000.00
  assertion result.exempt_capital_gain = $100,000.00

#[test]
declaration scope Test_BI10_NegativeGain:
  output result scope Bizkaia_capital_gains_exemptions.BizkaiaCapitalGainsExemption
scope Test_BI10_NegativeGain:
  definition result.exemption_ground equals PrimaryResidenceReinvestment
  definition result.capital_gain_or_loss equals $0 - $1.00
  definition result.taxpayer_age equals 40
  definition result.legally_dependent_severe_or_great_dependency equals false
  definition result.amount_destined_to_life_annuity equals $0
  definition result.total_proceeds equals $0
  definition result.reinvested_amount equals $0
  assertion result.exempt_capital_gain = $0
  assertion result.taxable_capital_gain = $0 - $1.00
```
