> Using Bizkaia_capital_gains_exemptions
> Using Fiscal_types

# Tests (Oracle) — W2-BI-10 Ganancias patrimoniales exentas

Casos calculados desde los arts. 42, 48 y 49 de la Norma Foral 13/2013 fijada en `sources/ccaa/2026/bizkaia/NF-13-2013.md`. Se ejecutan contra la interfaz congelada del ticket; no se ha consultado implementación alguna.

```catala
#[test]
declaration scope Test_Bizkaia_W2BI10_PrimaryResidenceOver65_Gain_0_00:
  output result scope Bizkaia_capital_gains_exemptions.BizkaiaCapitalGainsExemption

scope Test_Bizkaia_W2BI10_PrimaryResidenceOver65_Gain_0_00:
  # Art. 42.c): la exención alcanza como máximo los primeros 400.000 euros de ganancia.
  definition result.exemption_ground equals PrimaryResidenceOver65
  definition result.capital_gain_or_loss equals $0.00
  definition result.taxpayer_age equals 70
  definition result.legally_dependent_severe_or_great_dependency equals false
  definition result.amount_destined_to_life_annuity equals $0.00
  definition result.total_proceeds equals $0.00
  definition result.reinvested_amount equals $0.00
  assertion result.exempt_capital_gain = $0.00
  assertion result.taxable_capital_gain = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI10_PrimaryResidenceOver65_Gain_399999_99:
  output result scope Bizkaia_capital_gains_exemptions.BizkaiaCapitalGainsExemption

scope Test_Bizkaia_W2BI10_PrimaryResidenceOver65_Gain_399999_99:
  # Art. 42.c): la exención alcanza como máximo los primeros 400.000 euros de ganancia.
  definition result.exemption_ground equals PrimaryResidenceOver65
  definition result.capital_gain_or_loss equals $399,999.99
  definition result.taxpayer_age equals 70
  definition result.legally_dependent_severe_or_great_dependency equals false
  definition result.amount_destined_to_life_annuity equals $0.00
  definition result.total_proceeds equals $0.00
  definition result.reinvested_amount equals $0.00
  assertion result.exempt_capital_gain = $399,999.99
  assertion result.taxable_capital_gain = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI10_PrimaryResidenceOver65_Gain_400000_00:
  output result scope Bizkaia_capital_gains_exemptions.BizkaiaCapitalGainsExemption

scope Test_Bizkaia_W2BI10_PrimaryResidenceOver65_Gain_400000_00:
  # Art. 42.c): la exención alcanza como máximo los primeros 400.000 euros de ganancia.
  definition result.exemption_ground equals PrimaryResidenceOver65
  definition result.capital_gain_or_loss equals $400,000.00
  definition result.taxpayer_age equals 70
  definition result.legally_dependent_severe_or_great_dependency equals false
  definition result.amount_destined_to_life_annuity equals $0.00
  definition result.total_proceeds equals $0.00
  definition result.reinvested_amount equals $0.00
  assertion result.exempt_capital_gain = $400,000.00
  assertion result.taxable_capital_gain = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI10_PrimaryResidenceOver65_Gain_400000_01:
  output result scope Bizkaia_capital_gains_exemptions.BizkaiaCapitalGainsExemption

scope Test_Bizkaia_W2BI10_PrimaryResidenceOver65_Gain_400000_01:
  # Art. 42.c): la exención alcanza como máximo los primeros 400.000 euros de ganancia.
  definition result.exemption_ground equals PrimaryResidenceOver65
  definition result.capital_gain_or_loss equals $400,000.01
  definition result.taxpayer_age equals 70
  definition result.legally_dependent_severe_or_great_dependency equals false
  definition result.amount_destined_to_life_annuity equals $0.00
  definition result.total_proceeds equals $0.00
  definition result.reinvested_amount equals $0.00
  assertion result.exempt_capital_gain = $400,000.00
  assertion result.taxable_capital_gain = $0.01

#[test]
declaration scope Test_Bizkaia_W2BI10_LifeAnnuity_Amount_0_00:
  output result scope Bizkaia_capital_gains_exemptions.BizkaiaCapitalGainsExemption

scope Test_Bizkaia_W2BI10_LifeAnnuity_Amount_0_00:
  # Art. 42.f): destino máximo de 240.000 euros; el porcentaje se calcula sobre el total percibido.
  definition result.exemption_ground equals LifeAnnuityOver65
  definition result.capital_gain_or_loss equals $300,000.00
  definition result.taxpayer_age equals 66
  definition result.legally_dependent_severe_or_great_dependency equals false
  definition result.amount_destined_to_life_annuity equals $0.00
  definition result.total_proceeds equals $300,000.00
  definition result.reinvested_amount equals $0.00
  assertion result.exempt_capital_gain = $0.00
  assertion result.taxable_capital_gain = $300,000.00

#[test]
declaration scope Test_Bizkaia_W2BI10_LifeAnnuity_Amount_239999_99:
  output result scope Bizkaia_capital_gains_exemptions.BizkaiaCapitalGainsExemption

scope Test_Bizkaia_W2BI10_LifeAnnuity_Amount_239999_99:
  # Art. 42.f): destino máximo de 240.000 euros; el porcentaje se calcula sobre el total percibido.
  definition result.exemption_ground equals LifeAnnuityOver65
  definition result.capital_gain_or_loss equals $300,000.00
  definition result.taxpayer_age equals 66
  definition result.legally_dependent_severe_or_great_dependency equals false
  definition result.amount_destined_to_life_annuity equals $239,999.99
  definition result.total_proceeds equals $300,000.00
  definition result.reinvested_amount equals $0.00
  assertion result.exempt_capital_gain = $239,999.99
  assertion result.taxable_capital_gain = $60,000.01

#[test]
declaration scope Test_Bizkaia_W2BI10_LifeAnnuity_Amount_240000_00:
  output result scope Bizkaia_capital_gains_exemptions.BizkaiaCapitalGainsExemption

scope Test_Bizkaia_W2BI10_LifeAnnuity_Amount_240000_00:
  # Art. 42.f): destino máximo de 240.000 euros; el porcentaje se calcula sobre el total percibido.
  definition result.exemption_ground equals LifeAnnuityOver65
  definition result.capital_gain_or_loss equals $300,000.00
  definition result.taxpayer_age equals 66
  definition result.legally_dependent_severe_or_great_dependency equals false
  definition result.amount_destined_to_life_annuity equals $240,000.00
  definition result.total_proceeds equals $300,000.00
  definition result.reinvested_amount equals $0.00
  assertion result.exempt_capital_gain = $240,000.00
  assertion result.taxable_capital_gain = $60,000.00

#[test]
declaration scope Test_Bizkaia_W2BI10_LifeAnnuity_Amount_240000_01:
  output result scope Bizkaia_capital_gains_exemptions.BizkaiaCapitalGainsExemption

scope Test_Bizkaia_W2BI10_LifeAnnuity_Amount_240000_01:
  # Art. 42.f): destino máximo de 240.000 euros; el porcentaje se calcula sobre el total percibido.
  definition result.exemption_ground equals LifeAnnuityOver65
  definition result.capital_gain_or_loss equals $300,000.00
  definition result.taxpayer_age equals 66
  definition result.legally_dependent_severe_or_great_dependency equals false
  definition result.amount_destined_to_life_annuity equals $240,000.01
  definition result.total_proceeds equals $300,000.00
  definition result.reinvested_amount equals $0.00
  assertion result.exempt_capital_gain = $240,000.00
  assertion result.taxable_capital_gain = $60,000.00

#[test]
declaration scope Test_Bizkaia_W2BI10_LifeAnnuity_Half_Proceeds:
  output result scope Bizkaia_capital_gains_exemptions.BizkaiaCapitalGainsExemption

scope Test_Bizkaia_W2BI10_LifeAnnuity_Half_Proceeds:
  # Art. 42.f): reinversión proporcional; total_proceeds cero no se divide.
  definition result.exemption_ground equals LifeAnnuityOver65
  definition result.capital_gain_or_loss equals $80,000.00
  definition result.taxpayer_age equals 70
  definition result.legally_dependent_severe_or_great_dependency equals false
  definition result.amount_destined_to_life_annuity equals $50,000.00
  definition result.total_proceeds equals $100,000.00
  definition result.reinvested_amount equals $0.00
  assertion result.exempt_capital_gain = $40,000.00
  assertion result.taxable_capital_gain = $40,000.00

#[test]
declaration scope Test_Bizkaia_W2BI10_LifeAnnuity_ZeroProceeds:
  output result scope Bizkaia_capital_gains_exemptions.BizkaiaCapitalGainsExemption

scope Test_Bizkaia_W2BI10_LifeAnnuity_ZeroProceeds:
  # Art. 42.f): reinversión proporcional; total_proceeds cero no se divide.
  definition result.exemption_ground equals LifeAnnuityOver65
  definition result.capital_gain_or_loss equals $80,000.00
  definition result.taxpayer_age equals 70
  definition result.legally_dependent_severe_or_great_dependency equals false
  definition result.amount_destined_to_life_annuity equals $1.00
  definition result.total_proceeds equals $0.00
  definition result.reinvested_amount equals $0.00
  assertion result.exempt_capital_gain = $0.00
  assertion result.taxable_capital_gain = $80,000.00

#[test]
declaration scope Test_Bizkaia_W2BI10_LifeAnnuity_NegativeAmount:
  output result scope Bizkaia_capital_gains_exemptions.BizkaiaCapitalGainsExemption

scope Test_Bizkaia_W2BI10_LifeAnnuity_NegativeAmount:
  # Art. 42.f): reinversión proporcional; total_proceeds cero no se divide.
  definition result.exemption_ground equals LifeAnnuityOver65
  definition result.capital_gain_or_loss equals $80,000.00
  definition result.taxpayer_age equals 70
  definition result.legally_dependent_severe_or_great_dependency equals false
  definition result.amount_destined_to_life_annuity equals -$1.00
  definition result.total_proceeds equals $100,000.00
  definition result.reinvested_amount equals $0.00
  assertion result.exempt_capital_gain = $0.00
  assertion result.taxable_capital_gain = $80,000.00

#[test]
declaration scope Test_Bizkaia_W2BI10_Shares_No_Reinvestment:
  output result scope Bizkaia_capital_gains_exemptions.BizkaiaCapitalGainsExemption

scope Test_Bizkaia_W2BI10_Shares_No_Reinvestment:
  # Arts. 42.g), 48 y 49: 50 % inicial o exención proporcional al reinvertir.
  definition result.exemption_ground equals BusinessSharesReinvestment
  definition result.capital_gain_or_loss equals $100,000.00
  definition result.taxpayer_age equals 40
  definition result.legally_dependent_severe_or_great_dependency equals false
  definition result.amount_destined_to_life_annuity equals $0.00
  definition result.total_proceeds equals $0.00
  definition result.reinvested_amount equals $0.00
  assertion result.exempt_capital_gain = $50,000.00
  assertion result.taxable_capital_gain = $50,000.00

#[test]
declaration scope Test_Bizkaia_W2BI10_Shares_Full_Reinvestment:
  output result scope Bizkaia_capital_gains_exemptions.BizkaiaCapitalGainsExemption

scope Test_Bizkaia_W2BI10_Shares_Full_Reinvestment:
  # Arts. 42.g), 48 y 49: 50 % inicial o exención proporcional al reinvertir.
  definition result.exemption_ground equals BusinessSharesReinvestment
  definition result.capital_gain_or_loss equals $100,000.00
  definition result.taxpayer_age equals 40
  definition result.legally_dependent_severe_or_great_dependency equals false
  definition result.amount_destined_to_life_annuity equals $0.00
  definition result.total_proceeds equals $100,000.00
  definition result.reinvested_amount equals $100,000.00
  assertion result.exempt_capital_gain = $100,000.00
  assertion result.taxable_capital_gain = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI10_Shares_Half_Reinvestment:
  output result scope Bizkaia_capital_gains_exemptions.BizkaiaCapitalGainsExemption

scope Test_Bizkaia_W2BI10_Shares_Half_Reinvestment:
  # Arts. 42.g), 48 y 49: 50 % inicial o exención proporcional al reinvertir.
  definition result.exemption_ground equals BusinessSharesReinvestment
  definition result.capital_gain_or_loss equals $100,000.00
  definition result.taxpayer_age equals 40
  definition result.legally_dependent_severe_or_great_dependency equals false
  definition result.amount_destined_to_life_annuity equals $0.00
  definition result.total_proceeds equals $100,000.00
  definition result.reinvested_amount equals $50,000.00
  assertion result.exempt_capital_gain = $75,000.00
  assertion result.taxable_capital_gain = $25,000.00

#[test]
declaration scope Test_Bizkaia_W2BI10_Collective_Full_Reinvestment:
  output result scope Bizkaia_capital_gains_exemptions.BizkaiaCapitalGainsExemption

scope Test_Bizkaia_W2BI10_Collective_Full_Reinvestment:
  # Arts. 42.g), 48 y 49: 50 % inicial o exención proporcional al reinvertir.
  definition result.exemption_ground equals CollectiveInvestmentReinvestment
  definition result.capital_gain_or_loss equals $100,000.00
  definition result.taxpayer_age equals 40
  definition result.legally_dependent_severe_or_great_dependency equals false
  definition result.amount_destined_to_life_annuity equals $0.00
  definition result.total_proceeds equals $100,000.00
  definition result.reinvested_amount equals $100,000.00
  assertion result.exempt_capital_gain = $100,000.00
  assertion result.taxable_capital_gain = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI10_Collective_Half_Reinvestment:
  output result scope Bizkaia_capital_gains_exemptions.BizkaiaCapitalGainsExemption

scope Test_Bizkaia_W2BI10_Collective_Half_Reinvestment:
  # Arts. 42.g), 48 y 49: 50 % inicial o exención proporcional al reinvertir.
  definition result.exemption_ground equals CollectiveInvestmentReinvestment
  definition result.capital_gain_or_loss equals $100,000.00
  definition result.taxpayer_age equals 40
  definition result.legally_dependent_severe_or_great_dependency equals false
  definition result.amount_destined_to_life_annuity equals $0.00
  definition result.total_proceeds equals $100,000.00
  definition result.reinvested_amount equals $50,000.00
  assertion result.exempt_capital_gain = $50,000.00
  assertion result.taxable_capital_gain = $50,000.00

#[test]
declaration scope Test_Bizkaia_W2BI10_Residence_Half_Reinvestment:
  output result scope Bizkaia_capital_gains_exemptions.BizkaiaCapitalGainsExemption

scope Test_Bizkaia_W2BI10_Residence_Half_Reinvestment:
  # Arts. 42.g), 48 y 49: 50 % inicial o exención proporcional al reinvertir.
  definition result.exemption_ground equals PrimaryResidenceReinvestment
  definition result.capital_gain_or_loss equals $100,000.00
  definition result.taxpayer_age equals 40
  definition result.legally_dependent_severe_or_great_dependency equals false
  definition result.amount_destined_to_life_annuity equals $0.00
  definition result.total_proceeds equals $100,000.00
  definition result.reinvested_amount equals $50,000.00
  assertion result.exempt_capital_gain = $50,000.00
  assertion result.taxable_capital_gain = $50,000.00

#[test]
declaration scope Test_Bizkaia_W2BI10_DependentResidence_Exempt:
  output result scope Bizkaia_capital_gains_exemptions.BizkaiaCapitalGainsExemption

scope Test_Bizkaia_W2BI10_DependentResidence_Exempt:
  # Art. 42.b): exención por dependencia severa o gran dependencia.
  definition result.exemption_ground equals PrimaryResidenceDependent
  definition result.capital_gain_or_loss equals $80,000.00
  definition result.taxpayer_age equals 50
  definition result.legally_dependent_severe_or_great_dependency equals true
  definition result.amount_destined_to_life_annuity equals $0.00
  definition result.total_proceeds equals $0.00
  definition result.reinvested_amount equals $0.00
  assertion result.exempt_capital_gain = $80,000.00
  assertion result.taxable_capital_gain = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI10_MortgageDebtCancellation:
  output result scope Bizkaia_capital_gains_exemptions.BizkaiaCapitalGainsExemption

scope Test_Bizkaia_W2BI10_MortgageDebtCancellation:
  # Art. 42.e): dación en pago de vivienda habitual.
  definition result.exemption_ground equals MortgageDebtCancellation
  definition result.capital_gain_or_loss equals $80,000.00
  definition result.taxpayer_age equals 50
  definition result.legally_dependent_severe_or_great_dependency equals false
  definition result.amount_destined_to_life_annuity equals $0.00
  definition result.total_proceeds equals $0.00
  definition result.reinvested_amount equals $0.00
  assertion result.exempt_capital_gain = $80,000.00
  assertion result.taxable_capital_gain = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI10_NegativeCapitalLoss:
  output result scope Bizkaia_capital_gains_exemptions.BizkaiaCapitalGainsExemption

scope Test_Bizkaia_W2BI10_NegativeCapitalLoss:
  # La exención recae sobre ganancias y no convierte una pérdida en ganancia exenta.
  definition result.exemption_ground equals PrimaryResidenceOver65
  definition result.capital_gain_or_loss equals -$1.00
  definition result.taxpayer_age equals 70
  definition result.legally_dependent_severe_or_great_dependency equals false
  definition result.amount_destined_to_life_annuity equals $0.00
  definition result.total_proceeds equals $0.00
  definition result.reinvested_amount equals $0.00
  assertion result.exempt_capital_gain = $0.00
  assertion result.taxable_capital_gain = -$1.00
```
