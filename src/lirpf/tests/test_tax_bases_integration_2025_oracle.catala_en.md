> Module Test_tax_bases_integration_2025_oracle
> Using Tax_bases_integration_2025

```catala
#[test]
declaration scope Test_TaxBasesIntegration_Oracle_2025:
  output general_zero content Tax_bases_integration_2025.GeneralTaxBase2025
  output general_below content Tax_bases_integration_2025.GeneralTaxBase2025
  output general_at content Tax_bases_integration_2025.GeneralTaxBase2025
  output general_above content Tax_bases_integration_2025.GeneralTaxBase2025
  output general_pending_floor content Tax_bases_integration_2025.GeneralTaxBase2025
  output savings_income_loss content Tax_bases_integration_2025.SavingsTaxBase2025
  output savings_gain_loss content Tax_bases_integration_2025.SavingsTaxBase2025
  output savings_loss_zero content Tax_bases_integration_2025.SavingsTaxBase2025
  output savings_loss_below content Tax_bases_integration_2025.SavingsTaxBase2025
  output savings_loss_at content Tax_bases_integration_2025.SavingsTaxBase2025
  output savings_loss_above content Tax_bases_integration_2025.SavingsTaxBase2025
  output savings_floor content Tax_bases_integration_2025.SavingsTaxBase2025

scope Test_TaxBasesIntegration_Oracle_2025:
  definition general_zero equals output of Tax_bases_integration_2025.GeneralTaxBase2025 with {
    -- net_employment_income: $100
    -- net_real_estate_income: $0
    -- net_general_movable_capital_income: $0
    -- business_net_income_after_reductions: $0
    -- imputed_real_estate_income: $0
    -- cfc_imputed_income: $0
    -- image_rights_imputed_income: $0
    -- tax_haven_iic_imputed_income: $0
    -- corporate_transparency_imputed_income: $0
    -- excess_related_party_income: $0
    -- general_capital_gain_or_loss: $0
    -- pending_capital_losses_from_prior_years: $0
  }
  assertion general_zero.general_tax_base = $100

  definition general_below equals output of Tax_bases_integration_2025.GeneralTaxBase2025 with {
    -- net_employment_income: $100
    -- net_real_estate_income: $0
    -- net_general_movable_capital_income: $0
    -- business_net_income_after_reductions: $0
    -- imputed_real_estate_income: $0
    -- cfc_imputed_income: $0
    -- image_rights_imputed_income: $0
    -- tax_haven_iic_imputed_income: $0
    -- corporate_transparency_imputed_income: $0
    -- excess_related_party_income: $0
    -- general_capital_gain_or_loss: -$24.99
    -- pending_capital_losses_from_prior_years: $0
  }
  assertion general_below.general_tax_base = $75.01
  assertion general_below.pending_capital_loss_carried_forward = $0

  definition general_at equals output of Tax_bases_integration_2025.GeneralTaxBase2025 with {
    -- net_employment_income: $100
    -- net_real_estate_income: $0
    -- net_general_movable_capital_income: $0
    -- business_net_income_after_reductions: $0
    -- imputed_real_estate_income: $0
    -- cfc_imputed_income: $0
    -- image_rights_imputed_income: $0
    -- tax_haven_iic_imputed_income: $0
    -- corporate_transparency_imputed_income: $0
    -- excess_related_party_income: $0
    -- general_capital_gain_or_loss: -$25
    -- pending_capital_losses_from_prior_years: $0
  }
  assertion general_at.general_tax_base = $75
  assertion general_at.pending_capital_loss_carried_forward = $0

  definition general_above equals output of Tax_bases_integration_2025.GeneralTaxBase2025 with {
    -- net_employment_income: $100
    -- net_real_estate_income: $0
    -- net_general_movable_capital_income: $0
    -- business_net_income_after_reductions: $0
    -- imputed_real_estate_income: $0
    -- cfc_imputed_income: $0
    -- image_rights_imputed_income: $0
    -- tax_haven_iic_imputed_income: $0
    -- corporate_transparency_imputed_income: $0
    -- excess_related_party_income: $0
    -- general_capital_gain_or_loss: -$25.01
    -- pending_capital_losses_from_prior_years: $0
  }
  assertion general_above.general_tax_base = $75
  assertion general_above.pending_capital_loss_carried_forward = $0.01

  definition general_pending_floor equals output of Tax_bases_integration_2025.GeneralTaxBase2025 with {
    -- net_employment_income: $0
    -- net_real_estate_income: $0
    -- net_general_movable_capital_income: $0
    -- business_net_income_after_reductions: $0
    -- imputed_real_estate_income: $0
    -- cfc_imputed_income: $0
    -- image_rights_imputed_income: $0
    -- tax_haven_iic_imputed_income: $0
    -- corporate_transparency_imputed_income: $0
    -- excess_related_party_income: $0
    -- general_capital_gain_or_loss: -$40
    -- pending_capital_losses_from_prior_years: $5
  }
  assertion general_pending_floor.general_tax_base = $0
  assertion general_pending_floor.pending_capital_loss_carried_forward = $45

  definition savings_income_loss equals output of Tax_bases_integration_2025.SavingsTaxBase2025 with {
    -- net_movable_capital_income: -$40
    -- excess_related_party_income: $0
    -- savings_capital_gain_or_loss: $100
    -- pending_movable_capital_income_loss_from_prior_years: $0
    -- pending_savings_capital_loss_from_prior_years: $0
  }
  assertion savings_income_loss.savings_tax_base = $75
  assertion savings_income_loss.pending_movable_capital_income_loss_carried_forward = $15

  definition savings_gain_loss equals output of Tax_bases_integration_2025.SavingsTaxBase2025 with {
    -- net_movable_capital_income: $100
    -- excess_related_party_income: $0
    -- savings_capital_gain_or_loss: -$40
    -- pending_movable_capital_income_loss_from_prior_years: $0
    -- pending_savings_capital_loss_from_prior_years: $0
  }
  assertion savings_gain_loss.savings_tax_base = $75
  assertion savings_gain_loss.pending_savings_capital_loss_carried_forward = $15

  definition savings_loss_zero equals output of Tax_bases_integration_2025.SavingsTaxBase2025 with {
    -- net_movable_capital_income: $100
    -- excess_related_party_income: $0
    -- savings_capital_gain_or_loss: $0
    -- pending_movable_capital_income_loss_from_prior_years: $0
    -- pending_savings_capital_loss_from_prior_years: $0
  }
  assertion savings_loss_zero.savings_tax_base = $100

  definition savings_loss_below equals output of Tax_bases_integration_2025.SavingsTaxBase2025 with {
    -- net_movable_capital_income: $100
    -- excess_related_party_income: $0
    -- savings_capital_gain_or_loss: -$24.99
    -- pending_movable_capital_income_loss_from_prior_years: $0
    -- pending_savings_capital_loss_from_prior_years: $0
  }
  assertion savings_loss_below.savings_tax_base = $75.01
  assertion savings_loss_below.pending_savings_capital_loss_carried_forward = $0

  definition savings_loss_at equals output of Tax_bases_integration_2025.SavingsTaxBase2025 with {
    -- net_movable_capital_income: $100
    -- excess_related_party_income: $0
    -- savings_capital_gain_or_loss: -$25
    -- pending_movable_capital_income_loss_from_prior_years: $0
    -- pending_savings_capital_loss_from_prior_years: $0
  }
  assertion savings_loss_at.savings_tax_base = $75
  assertion savings_loss_at.pending_savings_capital_loss_carried_forward = $0

  definition savings_loss_above equals output of Tax_bases_integration_2025.SavingsTaxBase2025 with {
    -- net_movable_capital_income: $100
    -- excess_related_party_income: $0
    -- savings_capital_gain_or_loss: -$25.01
    -- pending_movable_capital_income_loss_from_prior_years: $0
    -- pending_savings_capital_loss_from_prior_years: $0
  }
  assertion savings_loss_above.savings_tax_base = $75
  assertion savings_loss_above.pending_savings_capital_loss_carried_forward = $0.01

  definition savings_floor equals output of Tax_bases_integration_2025.SavingsTaxBase2025 with {
    -- net_movable_capital_income: -$40
    -- excess_related_party_income: $0
    -- savings_capital_gain_or_loss: $0
    -- pending_movable_capital_income_loss_from_prior_years: $10
    -- pending_savings_capital_loss_from_prior_years: $10
  }
  assertion savings_floor.savings_tax_base = $0
  assertion savings_floor.pending_movable_capital_income_loss_carried_forward = $50
  assertion savings_floor.pending_savings_capital_loss_carried_forward = $10
```
