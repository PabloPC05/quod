> Using Tax_bases_integration_2025

# Tests de frontera — `Tax_bases_integration_2025` (W1-13, arts. 44 a 49 LIRPF)

Cubre el reparto del exceso de capitales propios cedidos a una entidad vinculada (art. 46.a, párrafos segundo a cuarto), la base imponible general (arts. 45, 47.2.a y 48) y la base imponible del ahorro (arts. 46, 47.2.b y 49).

Umbrales tomados del texto legal (los del backlog son orientativos) y cuatro puntos por umbral (`0`, `u - 0,01`, `u` y `u + 0,01`):

| Umbral `u` | Precepto | Puntos probados |
| :--- | :--- | :--- |
| `$0` | arts. 48.b) y 49.1: saldo negativo frente a saldo cero o positivo | `-$0.01`, `$0`, `$0.01` |
| `25%` | arts. 48.b), 49.1.a) y 49.1.b): límite de la compensación cruzada | límite `$0`, `u - $0.01`, `u`, `u + $0.01` |
| `$0` | art. 46.a), párrafos segundo y tercero: el exceso empieza en el céntimo siguiente al triple de los fondos propios | capital cedido en `3 × fondos propios × participación - $0.01`, en el umbral y en `+ $0.01` |

- El 25 por ciento del art. 46.a), párrafo cuarto, no es un umbral de frontera sino el porcentaje de participación supletorio cuando la vinculación no se define por la relación socios o partícipes-entidad; se prueba en el apartado 1.
- El punto `0` del umbral del 25 por ciento es el caso en que el límite vale `$0` porque la otra letra no tiene saldo positivo (arts. 48.b y 49.1: el límite se calcula sobre un «saldo positivo»).
- El límite del 25 por ciento se calcula en `money`, de modo que se redondea a céntimos antes de compararlo con el saldo negativo. Los casos de frontera usan bases de `$1,000`, cuyo 25 por ciento son `$250.00` exactos.

## 1. `RelatedEntityCapitalIncomeSplit` — exceso de capitales propios cedidos (art. 46.a)

Fondos propios de `$100` y participación del `50 por ciento`: el triple es `$150`.

```catala
#[test]
declaration scope Test_RelatedEntity_Excess_Threshold_Zero_Capital_Ceded_2025:
  output result scope Tax_bases_integration_2025.RelatedEntityCapitalIncomeSplit2025

scope Test_RelatedEntity_Excess_Threshold_Zero_Capital_Ceded_2025:
  # Sin capitales cedidos no hay exceso: todo el rendimiento del art. 25.2 es renta del ahorro.
  definition result.related_party_capital_ceded equals $0
  definition result.related_party_equity_value equals $100
  definition result.shareholding_relationship equals true
  definition result.participation_percentage equals 50%
  definition result.related_party_movable_capital_income equals $150.01
  assertion result.excess_related_party_income = $0
```

```catala
#[test]
declaration scope Test_RelatedEntity_Excess_Threshold_Minus_One_Cent_2025:
  output result scope Tax_bases_integration_2025.RelatedEntityCapitalIncomeSplit2025

scope Test_RelatedEntity_Excess_Threshold_Minus_One_Cent_2025:
  # Un céntimo por debajo del triple no hay exceso (art. 46.a, párrafos segundo y tercero).
  definition result.related_party_capital_ceded equals $149.99
  definition result.related_party_equity_value equals $100
  definition result.shareholding_relationship equals true
  definition result.participation_percentage equals 50%
  definition result.related_party_movable_capital_income equals $149.99
  assertion result.excess_related_party_income = $0
```

```catala
#[test]
declaration scope Test_RelatedEntity_Excess_Threshold_2025:
  output result scope Tax_bases_integration_2025.RelatedEntityCapitalIncomeSplit2025

scope Test_RelatedEntity_Excess_Threshold_2025:
  # Capital cedido igual al triple de los fondos propios: no hay exceso.
  definition result.related_party_capital_ceded equals $150
  definition result.related_party_equity_value equals $100
  definition result.shareholding_relationship equals true
  definition result.participation_percentage equals 50%
  definition result.related_party_movable_capital_income equals $150
  assertion result.excess_related_party_income = $0
```

```catala
#[test]
declaration scope Test_RelatedEntity_Excess_Threshold_Plus_One_Cent_2025:
  output result scope Tax_bases_integration_2025.RelatedEntityCapitalIncomeSplit2025

scope Test_RelatedEntity_Excess_Threshold_Plus_One_Cent_2025:
  # Un céntimo por encima del triple, el rendimiento correspondiente al exceso pasa a la renta general.
  definition result.related_party_capital_ceded equals $150.01
  definition result.related_party_equity_value equals $100
  definition result.shareholding_relationship equals true
  definition result.participation_percentage equals 50%
  definition result.related_party_movable_capital_income equals $150.01
  assertion result.excess_related_party_income = $0.01
```

```catala
#[test]
declaration scope Test_RelatedEntity_Excess_Proportional_Share_2025:
  output result scope Tax_bases_integration_2025.RelatedEntityCapitalIncomeSplit2025

scope Test_RelatedEntity_Excess_Proportional_Share_2025:
  # Exceso de $50 sobre $200 de capital cedido: la cuarta parte del rendimiento es renta general.
  definition result.related_party_capital_ceded equals $200
  definition result.related_party_equity_value equals $100
  definition result.shareholding_relationship equals true
  definition result.participation_percentage equals 50%
  definition result.related_party_movable_capital_income equals $1,000
  assertion result.excess_related_party_income = $250
```

```catala
#[test]
declaration scope Test_RelatedEntity_Participation_Default_Twentyfive_Percent_2025:
  output result scope Tax_bases_integration_2025.RelatedEntityCapitalIncomeSplit2025

scope Test_RelatedEntity_Participation_Default_Twentyfive_Percent_2025:
  # Vinculación no definida por la relación socios o partícipes-entidad: el porcentaje es el 25 por ciento (art. 46.a, párrafo cuarto), de modo que el triple es $75 y el exceso $25.
  definition result.related_party_capital_ceded equals $100
  definition result.related_party_equity_value equals $100
  definition result.shareholding_relationship equals false
  definition result.participation_percentage equals 50%
  definition result.related_party_movable_capital_income equals $1,000
  assertion result.excess_related_party_income = $250
```

```catala
#[test]
declaration scope Test_RelatedEntity_Equity_Above_Capital_Ceded_2025:
  output result scope Tax_bases_integration_2025.RelatedEntityCapitalIncomeSplit2025

scope Test_RelatedEntity_Equity_Above_Capital_Ceded_2025:
  # Fondos propios muy superiores al capital cedido: no hay exceso.
  definition result.related_party_capital_ceded equals $100
  definition result.related_party_equity_value equals $1,000
  definition result.shareholding_relationship equals true
  definition result.participation_percentage equals 50%
  definition result.related_party_movable_capital_income equals $1,000
  assertion result.excess_related_party_income = $0
```

## 2. `GeneralTaxBase` — base imponible general (arts. 45, 47.2.a y 48)

Saldo del párrafo a) de `$1,000` (rendimientos del trabajo) salvo en los casos en que se indica.

```catala
#[test]
declaration scope Test_GeneralTaxBase_Capital_Balance_Zero_2025:
  output result scope Tax_bases_integration_2025.GeneralTaxBase2025

scope Test_GeneralTaxBase_Capital_Balance_Zero_2025:
  # Saldo de ganancias y pérdidas igual a cero: no es negativo y se suma tal cual (art. 48.b).
  definition result.net_employment_income equals $1,000
  definition result.net_real_estate_income equals $0
  definition result.net_general_movable_capital_income equals $0
  definition result.business_net_income_after_reductions equals $0
  definition result.imputed_real_estate_income equals $0
  definition result.cfc_imputed_income equals $0
  definition result.image_rights_imputed_income equals $0
  definition result.tax_haven_iic_imputed_income equals $0
  definition result.corporate_transparency_imputed_income equals $0
  definition result.excess_related_party_income equals $0
  definition result.general_capital_gain_or_loss equals $0
  definition result.pending_capital_losses_from_prior_years equals $0
  assertion result.general_tax_base = $1,000
  assertion result.pending_capital_loss_carried_forward = $0
```

```catala
#[test]
declaration scope Test_GeneralTaxBase_Capital_Balance_Minus_One_Cent_2025:
  output result scope Tax_bases_integration_2025.GeneralTaxBase2025

scope Test_GeneralTaxBase_Capital_Balance_Minus_One_Cent_2025:
  # Saldo negativo de un céntimo: cabe entero en el límite del 25 por ciento (art. 48.b, párrafo segundo).
  definition result.net_employment_income equals $1,000
  definition result.net_real_estate_income equals $0
  definition result.net_general_movable_capital_income equals $0
  definition result.business_net_income_after_reductions equals $0
  definition result.imputed_real_estate_income equals $0
  definition result.cfc_imputed_income equals $0
  definition result.image_rights_imputed_income equals $0
  definition result.tax_haven_iic_imputed_income equals $0
  definition result.corporate_transparency_imputed_income equals $0
  definition result.excess_related_party_income equals $0
  definition result.general_capital_gain_or_loss equals -$0.01
  definition result.pending_capital_losses_from_prior_years equals $0
  assertion result.general_tax_base = $999.99
  assertion result.pending_capital_loss_carried_forward = $0
```

```catala
#[test]
declaration scope Test_GeneralTaxBase_Capital_Balance_Plus_One_Cent_2025:
  output result scope Tax_bases_integration_2025.GeneralTaxBase2025

scope Test_GeneralTaxBase_Capital_Balance_Plus_One_Cent_2025:
  # Saldo positivo: se suma al del párrafo a) (art. 48.b).
  definition result.net_employment_income equals $1,000
  definition result.net_real_estate_income equals $0
  definition result.net_general_movable_capital_income equals $0
  definition result.business_net_income_after_reductions equals $0
  definition result.imputed_real_estate_income equals $0
  definition result.cfc_imputed_income equals $0
  definition result.image_rights_imputed_income equals $0
  definition result.tax_haven_iic_imputed_income equals $0
  definition result.corporate_transparency_imputed_income equals $0
  definition result.excess_related_party_income equals $0
  definition result.general_capital_gain_or_loss equals $0.01
  definition result.pending_capital_losses_from_prior_years equals $0
  assertion result.general_tax_base = $1,000.01
  assertion result.pending_capital_loss_carried_forward = $0
```

```catala
#[test]
declaration scope Test_GeneralTaxBase_Twentyfive_Percent_Limit_Zero_Point_2025:
  output result scope Tax_bases_integration_2025.GeneralTaxBase2025

scope Test_GeneralTaxBase_Twentyfive_Percent_Limit_Zero_Point_2025:
  # Punto cero del umbral del 25 por ciento: sin saldo positivo en el párrafo a) el límite es $0 y el saldo negativo se arrastra íntegro (art. 48.b, párrafos segundo y tercero).
  definition result.net_employment_income equals $0
  definition result.net_real_estate_income equals $0
  definition result.net_general_movable_capital_income equals $0
  definition result.business_net_income_after_reductions equals $0
  definition result.imputed_real_estate_income equals $0
  definition result.cfc_imputed_income equals $0
  definition result.image_rights_imputed_income equals $0
  definition result.tax_haven_iic_imputed_income equals $0
  definition result.corporate_transparency_imputed_income equals $0
  definition result.excess_related_party_income equals $0
  definition result.general_capital_gain_or_loss equals -$100
  definition result.pending_capital_losses_from_prior_years equals $0
  assertion result.general_tax_base = $0
  assertion result.pending_capital_loss_carried_forward = $100
```

```catala
#[test]
declaration scope Test_GeneralTaxBase_Twentyfive_Percent_Limit_Minus_One_Cent_2025:
  output result scope Tax_bases_integration_2025.GeneralTaxBase2025

scope Test_GeneralTaxBase_Twentyfive_Percent_Limit_Minus_One_Cent_2025:
  # Saldo negativo por debajo del límite de $250: se compensa íntegro.
  definition result.net_employment_income equals $1,000
  definition result.net_real_estate_income equals $0
  definition result.net_general_movable_capital_income equals $0
  definition result.business_net_income_after_reductions equals $0
  definition result.imputed_real_estate_income equals $0
  definition result.cfc_imputed_income equals $0
  definition result.image_rights_imputed_income equals $0
  definition result.tax_haven_iic_imputed_income equals $0
  definition result.corporate_transparency_imputed_income equals $0
  definition result.excess_related_party_income equals $0
  definition result.general_capital_gain_or_loss equals -$249.99
  definition result.pending_capital_losses_from_prior_years equals $0
  assertion result.general_tax_base = $750.01
  assertion result.pending_capital_loss_carried_forward = $0
```

```catala
#[test]
declaration scope Test_GeneralTaxBase_Twentyfive_Percent_Limit_2025:
  output result scope Tax_bases_integration_2025.GeneralTaxBase2025

scope Test_GeneralTaxBase_Twentyfive_Percent_Limit_2025:
  # Saldo negativo exactamente igual al 25 por ciento de $1,000: se compensa íntegro.
  definition result.net_employment_income equals $1,000
  definition result.net_real_estate_income equals $0
  definition result.net_general_movable_capital_income equals $0
  definition result.business_net_income_after_reductions equals $0
  definition result.imputed_real_estate_income equals $0
  definition result.cfc_imputed_income equals $0
  definition result.image_rights_imputed_income equals $0
  definition result.tax_haven_iic_imputed_income equals $0
  definition result.corporate_transparency_imputed_income equals $0
  definition result.excess_related_party_income equals $0
  definition result.general_capital_gain_or_loss equals -$250
  definition result.pending_capital_losses_from_prior_years equals $0
  assertion result.general_tax_base = $750
  assertion result.pending_capital_loss_carried_forward = $0
```

```catala
#[test]
declaration scope Test_GeneralTaxBase_Twentyfive_Percent_Limit_Plus_One_Cent_2025:
  output result scope Tax_bases_integration_2025.GeneralTaxBase2025

scope Test_GeneralTaxBase_Twentyfive_Percent_Limit_Plus_One_Cent_2025:
  # Saldo negativo que supera el límite: se compensan $250 y el céntimo restante queda pendiente (art. 48.b, párrafo tercero).
  definition result.net_employment_income equals $1,000
  definition result.net_real_estate_income equals $0
  definition result.net_general_movable_capital_income equals $0
  definition result.business_net_income_after_reductions equals $0
  definition result.imputed_real_estate_income equals $0
  definition result.cfc_imputed_income equals $0
  definition result.image_rights_imputed_income equals $0
  definition result.tax_haven_iic_imputed_income equals $0
  definition result.corporate_transparency_imputed_income equals $0
  definition result.excess_related_party_income equals $0
  definition result.general_capital_gain_or_loss equals -$250.01
  definition result.pending_capital_losses_from_prior_years equals $0
  assertion result.general_tax_base = $750
  assertion result.pending_capital_loss_carried_forward = $0.01
```

```catala
#[test]
declaration scope Test_GeneralTaxBase_All_Income_Balances_Added_Without_Limit_2025:
  output result scope Tax_bases_integration_2025.GeneralTaxBase2025

scope Test_GeneralTaxBase_All_Income_Balances_Added_Without_Limit_2025:
  # Rendimientos e imputaciones de renta del art. 45: se integran y compensan entre sí sin limitación alguna (art. 48.a).
  definition result.net_employment_income equals $3,000
  definition result.net_real_estate_income equals $1,000
  definition result.net_general_movable_capital_income equals $500
  definition result.business_net_income_after_reductions equals $2,000
  definition result.imputed_real_estate_income equals $100
  definition result.cfc_imputed_income equals $200
  definition result.image_rights_imputed_income equals $300
  definition result.tax_haven_iic_imputed_income equals $50
  definition result.corporate_transparency_imputed_income equals $150
  definition result.excess_related_party_income equals $700
  definition result.general_capital_gain_or_loss equals $0
  definition result.pending_capital_losses_from_prior_years equals $0
  assertion result.general_tax_base = $8,000
  assertion result.pending_capital_loss_carried_forward = $0
```

```catala
#[test]
declaration scope Test_GeneralTaxBase_Negative_Income_Balance_No_Compensation_2025:
  output result scope Tax_bases_integration_2025.GeneralTaxBase2025

scope Test_GeneralTaxBase_Negative_Income_Balance_No_Compensation_2025:
  # Sin saldo positivo en el párrafo a) el límite del 25 por ciento es cero: el saldo negativo de las ganancias y pérdidas se arrastra íntegro (art. 48.b).
  definition result.net_employment_income equals -$500
  definition result.net_real_estate_income equals $0
  definition result.net_general_movable_capital_income equals $0
  definition result.business_net_income_after_reductions equals $0
  definition result.imputed_real_estate_income equals $0
  definition result.cfc_imputed_income equals $0
  definition result.image_rights_imputed_income equals $0
  definition result.tax_haven_iic_imputed_income equals $0
  definition result.corporate_transparency_imputed_income equals $0
  definition result.excess_related_party_income equals $0
  definition result.general_capital_gain_or_loss equals -$1,000
  definition result.pending_capital_losses_from_prior_years equals $0
  assertion result.general_tax_base = -$500
  assertion result.pending_capital_loss_carried_forward = $1,000
```

```catala
#[test]
declaration scope Test_GeneralTaxBase_Pending_Loss_From_Prior_Years_2025:
  output result scope Tax_bases_integration_2025.GeneralTaxBase2025

scope Test_GeneralTaxBase_Pending_Loss_From_Prior_Years_2025:
  # El saldo negativo de ejercicios anteriores se compensa primero con las ganancias y pérdidas del período (art. 48.b, párrafo tercero, y párrafo final).
  definition result.net_employment_income equals $1,000
  definition result.net_real_estate_income equals $0
  definition result.net_general_movable_capital_income equals $0
  definition result.business_net_income_after_reductions equals $0
  definition result.imputed_real_estate_income equals $0
  definition result.cfc_imputed_income equals $0
  definition result.image_rights_imputed_income equals $0
  definition result.tax_haven_iic_imputed_income equals $0
  definition result.corporate_transparency_imputed_income equals $0
  definition result.excess_related_party_income equals $0
  definition result.general_capital_gain_or_loss equals $30
  definition result.pending_capital_losses_from_prior_years equals $50
  assertion result.general_tax_base = $980
  assertion result.pending_capital_loss_carried_forward = $0
```

```catala
#[test]
declaration scope Test_GeneralTaxBase_Pending_Loss_From_Prior_Years_Split_2025:
  output result scope Tax_bases_integration_2025.GeneralTaxBase2025

scope Test_GeneralTaxBase_Pending_Loss_From_Prior_Years_Split_2025:
  # Compensado el saldo del período, los $300 negativos restantes se compensan con el límite de $250 y quedan $50 pendientes.
  definition result.net_employment_income equals $1,000
  definition result.net_real_estate_income equals $0
  definition result.net_general_movable_capital_income equals $0
  definition result.business_net_income_after_reductions equals $0
  definition result.imputed_real_estate_income equals $0
  definition result.cfc_imputed_income equals $0
  definition result.image_rights_imputed_income equals $0
  definition result.tax_haven_iic_imputed_income equals $0
  definition result.corporate_transparency_imputed_income equals $0
  definition result.excess_related_party_income equals $0
  definition result.general_capital_gain_or_loss equals $100
  definition result.pending_capital_losses_from_prior_years equals $400
  assertion result.general_tax_base = $750
  assertion result.pending_capital_loss_carried_forward = $50
```

## 3. `SavingsTaxBase` — base imponible del ahorro (arts. 46, 47.2.b y 49)

```catala
#[test]
declaration scope Test_SavingsTaxBase_Both_Balances_Positive_2025:
  output result scope Tax_bases_integration_2025.SavingsTaxBase2025

scope Test_SavingsTaxBase_Both_Balances_Positive_2025:
  # Los dos saldos son positivos: la base es su suma (art. 49.1).
  definition result.net_movable_capital_income equals $1,000
  definition result.excess_related_party_income equals $0
  definition result.savings_capital_gain_or_loss equals $500
  definition result.pending_movable_capital_income_loss_from_prior_years equals $0
  definition result.pending_savings_capital_loss_from_prior_years equals $0
  assertion result.savings_tax_base = $1,500
  assertion result.pending_movable_capital_income_loss_carried_forward = $0
  assertion result.pending_savings_capital_loss_carried_forward = $0
```

```catala
#[test]
declaration scope Test_SavingsTaxBase_Capital_Balance_Zero_2025:
  output result scope Tax_bases_integration_2025.SavingsTaxBase2025

scope Test_SavingsTaxBase_Capital_Balance_Zero_2025:
  # Saldo de ganancias y pérdidas igual a cero: no hay compensación.
  definition result.net_movable_capital_income equals $1,000
  definition result.excess_related_party_income equals $0
  definition result.savings_capital_gain_or_loss equals $0
  definition result.pending_movable_capital_income_loss_from_prior_years equals $0
  definition result.pending_savings_capital_loss_from_prior_years equals $0
  assertion result.savings_tax_base = $1,000
  assertion result.pending_movable_capital_income_loss_carried_forward = $0
  assertion result.pending_savings_capital_loss_carried_forward = $0
```

```catala
#[test]
declaration scope Test_SavingsTaxBase_Capital_Balance_Minus_One_Cent_2025:
  output result scope Tax_bases_integration_2025.SavingsTaxBase2025

scope Test_SavingsTaxBase_Capital_Balance_Minus_One_Cent_2025:
  # Saldo negativo de un céntimo en la letra b): cabe en el límite del 25 por ciento (art. 49.1.b, párrafo segundo).
  definition result.net_movable_capital_income equals $1,000
  definition result.excess_related_party_income equals $0
  definition result.savings_capital_gain_or_loss equals -$0.01
  definition result.pending_movable_capital_income_loss_from_prior_years equals $0
  definition result.pending_savings_capital_loss_from_prior_years equals $0
  assertion result.savings_tax_base = $999.99
  assertion result.pending_movable_capital_income_loss_carried_forward = $0
  assertion result.pending_savings_capital_loss_carried_forward = $0
```

```catala
#[test]
declaration scope Test_SavingsTaxBase_Movable_Balance_Minus_One_Cent_2025:
  output result scope Tax_bases_integration_2025.SavingsTaxBase2025

scope Test_SavingsTaxBase_Movable_Balance_Minus_One_Cent_2025:
  # Simétrico del anterior por la letra a) (art. 49.1.a, párrafo segundo).
  definition result.net_movable_capital_income equals -$0.01
  definition result.excess_related_party_income equals $0
  definition result.savings_capital_gain_or_loss equals $1,000
  definition result.pending_movable_capital_income_loss_from_prior_years equals $0
  definition result.pending_savings_capital_loss_from_prior_years equals $0
  assertion result.savings_tax_base = $999.99
  assertion result.pending_movable_capital_income_loss_carried_forward = $0
  assertion result.pending_savings_capital_loss_carried_forward = $0
```

```catala
#[test]
declaration scope Test_SavingsTaxBase_Capital_Limit_Twentyfive_Percent_Zero_Point_2025:
  output result scope Tax_bases_integration_2025.SavingsTaxBase2025

scope Test_SavingsTaxBase_Capital_Limit_Twentyfive_Percent_Zero_Point_2025:
  # Punto cero del umbral del 25 por ciento en la letra b): sin saldo positivo en la letra a) el límite es $0 y el saldo negativo se arrastra íntegro (art. 49.1.b, párrafos segundo y tercero).
  definition result.net_movable_capital_income equals $0
  definition result.excess_related_party_income equals $0
  definition result.savings_capital_gain_or_loss equals -$100
  definition result.pending_movable_capital_income_loss_from_prior_years equals $0
  definition result.pending_savings_capital_loss_from_prior_years equals $0
  assertion result.savings_tax_base = $0
  assertion result.pending_movable_capital_income_loss_carried_forward = $0
  assertion result.pending_savings_capital_loss_carried_forward = $100
```

```catala
#[test]
declaration scope Test_SavingsTaxBase_Capital_Limit_Twentyfive_Percent_Minus_One_Cent_2025:
  output result scope Tax_bases_integration_2025.SavingsTaxBase2025

scope Test_SavingsTaxBase_Capital_Limit_Twentyfive_Percent_Minus_One_Cent_2025:
  # Saldo negativo por debajo del límite de $250 sobre la letra a): se compensa íntegro.
  definition result.net_movable_capital_income equals $1,000
  definition result.excess_related_party_income equals $0
  definition result.savings_capital_gain_or_loss equals -$249.99
  definition result.pending_movable_capital_income_loss_from_prior_years equals $0
  definition result.pending_savings_capital_loss_from_prior_years equals $0
  assertion result.savings_tax_base = $750.01
  assertion result.pending_movable_capital_income_loss_carried_forward = $0
  assertion result.pending_savings_capital_loss_carried_forward = $0
```

```catala
#[test]
declaration scope Test_SavingsTaxBase_Capital_Limit_Twentyfive_Percent_2025:
  output result scope Tax_bases_integration_2025.SavingsTaxBase2025

scope Test_SavingsTaxBase_Capital_Limit_Twentyfive_Percent_2025:
  # Saldo negativo exactamente igual al 25 por ciento de la letra a): se compensa íntegro.
  definition result.net_movable_capital_income equals $1,000
  definition result.excess_related_party_income equals $0
  definition result.savings_capital_gain_or_loss equals -$250
  definition result.pending_movable_capital_income_loss_from_prior_years equals $0
  definition result.pending_savings_capital_loss_from_prior_years equals $0
  assertion result.savings_tax_base = $750
  assertion result.pending_movable_capital_income_loss_carried_forward = $0
  assertion result.pending_savings_capital_loss_carried_forward = $0
```

```catala
#[test]
declaration scope Test_SavingsTaxBase_Capital_Limit_Twentyfive_Percent_Plus_One_Cent_2025:
  output result scope Tax_bases_integration_2025.SavingsTaxBase2025

scope Test_SavingsTaxBase_Capital_Limit_Twentyfive_Percent_Plus_One_Cent_2025:
  # Saldo negativo que supera el límite: se compensan $250 y queda un céntimo pendiente (art. 49.1.b, párrafo tercero).
  definition result.net_movable_capital_income equals $1,000
  definition result.excess_related_party_income equals $0
  definition result.savings_capital_gain_or_loss equals -$250.01
  definition result.pending_movable_capital_income_loss_from_prior_years equals $0
  definition result.pending_savings_capital_loss_from_prior_years equals $0
  assertion result.savings_tax_base = $750
  assertion result.pending_movable_capital_income_loss_carried_forward = $0
  assertion result.pending_savings_capital_loss_carried_forward = $0.01
```

```catala
#[test]
declaration scope Test_SavingsTaxBase_Movable_Limit_Twentyfive_Percent_Minus_One_Cent_2025:
  output result scope Tax_bases_integration_2025.SavingsTaxBase2025

scope Test_SavingsTaxBase_Movable_Limit_Twentyfive_Percent_Minus_One_Cent_2025:
  # Límite del 25 por ciento sobre la letra b), saldo negativo por debajo del límite.
  definition result.net_movable_capital_income equals -$249.99
  definition result.excess_related_party_income equals $0
  definition result.savings_capital_gain_or_loss equals $1,000
  definition result.pending_movable_capital_income_loss_from_prior_years equals $0
  definition result.pending_savings_capital_loss_from_prior_years equals $0
  assertion result.savings_tax_base = $750.01
  assertion result.pending_movable_capital_income_loss_carried_forward = $0
  assertion result.pending_savings_capital_loss_carried_forward = $0
```

```catala
#[test]
declaration scope Test_SavingsTaxBase_Movable_Limit_Twentyfive_Percent_2025:
  output result scope Tax_bases_integration_2025.SavingsTaxBase2025

scope Test_SavingsTaxBase_Movable_Limit_Twentyfive_Percent_2025:
  # Límite del 25 por ciento sobre la letra b), saldo negativo exactamente en el límite.
  definition result.net_movable_capital_income equals -$250
  definition result.excess_related_party_income equals $0
  definition result.savings_capital_gain_or_loss equals $1,000
  definition result.pending_movable_capital_income_loss_from_prior_years equals $0
  definition result.pending_savings_capital_loss_from_prior_years equals $0
  assertion result.savings_tax_base = $750
  assertion result.pending_movable_capital_income_loss_carried_forward = $0
  assertion result.pending_savings_capital_loss_carried_forward = $0
```

```catala
#[test]
declaration scope Test_SavingsTaxBase_Movable_Limit_Twentyfive_Percent_Plus_One_Cent_2025:
  output result scope Tax_bases_integration_2025.SavingsTaxBase2025

scope Test_SavingsTaxBase_Movable_Limit_Twentyfive_Percent_Plus_One_Cent_2025:
  # Límite del 25 por ciento sobre la letra b), saldo negativo que supera el límite.
  definition result.net_movable_capital_income equals -$250.01
  definition result.excess_related_party_income equals $0
  definition result.savings_capital_gain_or_loss equals $1,000
  definition result.pending_movable_capital_income_loss_from_prior_years equals $0
  definition result.pending_savings_capital_loss_from_prior_years equals $0
  assertion result.savings_tax_base = $750
  assertion result.pending_movable_capital_income_loss_carried_forward = $0.01
  assertion result.pending_savings_capital_loss_carried_forward = $0
```

```catala
#[test]
declaration scope Test_SavingsTaxBase_Both_Balances_Negative_2025:
  output result scope Tax_bases_integration_2025.SavingsTaxBase2025

scope Test_SavingsTaxBase_Both_Balances_Negative_2025:
  # Sin saldo positivo en ninguna de las dos letras no hay compensación cruzada: la base es cero y los dos saldos quedan pendientes (art. 49.1 y 49.2).
  definition result.net_movable_capital_income equals -$100
  definition result.excess_related_party_income equals $0
  definition result.savings_capital_gain_or_loss equals -$200
  definition result.pending_movable_capital_income_loss_from_prior_years equals $0
  definition result.pending_savings_capital_loss_from_prior_years equals $0
  assertion result.savings_tax_base = $0
  assertion result.pending_movable_capital_income_loss_carried_forward = $100
  assertion result.pending_savings_capital_loss_carried_forward = $200
```

```catala
#[test]
declaration scope Test_SavingsTaxBase_Excess_Related_Party_Income_Leaves_Savings_Base_2025:
  output result scope Tax_bases_integration_2025.SavingsTaxBase2025

scope Test_SavingsTaxBase_Excess_Related_Party_Income_Leaves_Savings_Base_2025:
  # La parte del art. 25.2 que el art. 46.a), párrafo segundo, traslada a la renta general se excluye de la base del ahorro.
  definition result.net_movable_capital_income equals $1,000
  definition result.excess_related_party_income equals $250
  definition result.savings_capital_gain_or_loss equals $0
  definition result.pending_movable_capital_income_loss_from_prior_years equals $0
  definition result.pending_savings_capital_loss_from_prior_years equals $0
  assertion result.savings_tax_base = $750
  assertion result.pending_movable_capital_income_loss_carried_forward = $0
  assertion result.pending_savings_capital_loss_carried_forward = $0
```

```catala
#[test]
declaration scope Test_SavingsTaxBase_Pending_Movable_Loss_From_Prior_Years_2025:
  output result scope Tax_bases_integration_2025.SavingsTaxBase2025

scope Test_SavingsTaxBase_Pending_Movable_Loss_From_Prior_Years_2025:
  # El saldo negativo de la letra a) pendiente de ejercicios anteriores se compensa dentro de su propia letra (art. 49.1.a, párrafo tercero).
  definition result.net_movable_capital_income equals $1,000
  definition result.excess_related_party_income equals $0
  definition result.savings_capital_gain_or_loss equals $0
  definition result.pending_movable_capital_income_loss_from_prior_years equals $100
  definition result.pending_savings_capital_loss_from_prior_years equals $0
  assertion result.savings_tax_base = $900
  assertion result.pending_movable_capital_income_loss_carried_forward = $0
  assertion result.pending_savings_capital_loss_carried_forward = $0
```

```catala
#[test]
declaration scope Test_SavingsTaxBase_Pending_Capital_Loss_From_Prior_Years_2025:
  output result scope Tax_bases_integration_2025.SavingsTaxBase2025

scope Test_SavingsTaxBase_Pending_Capital_Loss_From_Prior_Years_2025:
  # El saldo negativo pendiente de la letra b) se compensa primero dentro de su letra y el resto, si lo hay, con el límite del 25 por ciento de la letra a).
  definition result.net_movable_capital_income equals $1,000
  definition result.excess_related_party_income equals $0
  definition result.savings_capital_gain_or_loss equals $30
  definition result.pending_movable_capital_income_loss_from_prior_years equals $0
  definition result.pending_savings_capital_loss_from_prior_years equals $50
  assertion result.savings_tax_base = $980
  assertion result.pending_movable_capital_income_loss_carried_forward = $0
  assertion result.pending_savings_capital_loss_carried_forward = $0
```

```catala
#[test]
declaration scope Test_SavingsTaxBase_Pending_Capital_Loss_Subject_To_Limit_2025:
  output result scope Tax_bases_integration_2025.SavingsTaxBase2025

scope Test_SavingsTaxBase_Pending_Capital_Loss_Subject_To_Limit_2025:
  # Compensado el saldo del período, los $400 negativos restantes se compensan con el límite de $100 (25 por ciento de $400) y quedan $300 pendientes.
  definition result.net_movable_capital_income equals $400
  definition result.excess_related_party_income equals $0
  definition result.savings_capital_gain_or_loss equals $100
  definition result.pending_movable_capital_income_loss_from_prior_years equals $0
  definition result.pending_savings_capital_loss_from_prior_years equals $500
  assertion result.savings_tax_base = $300
  assertion result.pending_movable_capital_income_loss_carried_forward = $0
  assertion result.pending_savings_capital_loss_carried_forward = $300
```
## 4. Orden de compensación con pérdidas pendientes (ADR 087)

Casos que fijan el orden del art. 49.1 conforme al Manual práctico de Renta 2025 de la AEAT, capítulo 12, caso práctico «Saldos de 2025 y pérdidas pendientes de 2021 y 2022» (<https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025/c12-integracion-compensacion-rentas/caso-practico.html>): el límite del 25 por ciento se calcula sobre el saldo positivo **del período** de la letra de destino, antes de compensar nada, y es **conjunto** entre la compensación cruzada del período y la de las pendientes; cada pendiente se absorbe primero dentro de su propia letra, sin límite, y el resto cruza a la otra letra con el remanente del límite y el saldo positivo que le queda. Valores recalculados a mano desde el texto legal y el Manual; ninguna aserción de los apartados 1 a 3 cambia de valor.

```catala
#[test]
declaration scope Test_SavingsTaxBase_Aeat_Manual_Compensacion_2025:
  output result scope Tax_bases_integration_2025.SavingsTaxBase2025

scope Test_SavingsTaxBase_Aeat_Manual_Compensacion_2025:
  # Caso «compensacion» del Manual AEAT 2025, cap. 12 (ADR 087): −$800 de capital
  # mobiliario del período, +$4,000 de ganancias patrimoniales del período, $500
  # pendientes de capital mobiliario y $2,800 pendientes de pérdidas patrimoniales.
  # Límite conjunto 25 % s/$4,000 = $1,000: se compensan $800 del período, $2,800
  # dentro de su letra y $200 de los $500 pendientes; base $200 y $300 pendientes.
  definition result.net_movable_capital_income equals -$800
  definition result.excess_related_party_income equals $0
  definition result.savings_capital_gain_or_loss equals $4,000
  definition result.pending_movable_capital_income_loss_from_prior_years equals $500
  definition result.pending_savings_capital_loss_from_prior_years equals $2,800
  assertion result.savings_tax_base = $200
  assertion result.pending_movable_capital_income_loss_carried_forward = $300
  assertion result.pending_savings_capital_loss_carried_forward = $0
```

```catala
#[test]
declaration scope Test_SavingsTaxBase_Aeat_Manual_Compensacion_Symmetric_2025:
  output result scope Tax_bases_integration_2025.SavingsTaxBase2025

scope Test_SavingsTaxBase_Aeat_Manual_Compensacion_Symmetric_2025:
  # Simétrico del caso «compensacion» con las letras intercambiadas (ADR 087):
  # +$4,000 de capital mobiliario del período, −$800 de ganancias patrimoniales
  # del período, $2,800 pendientes de capital mobiliario y $500 pendientes de
  # pérdidas patrimoniales. Límite conjunto 25 % s/$4,000 = $1,000 sobre la letra
  # a): se compensan $800 del período, $2,800 dentro de su letra y $200 de los
  # $500 pendientes; base $200 y $300 pendientes de la letra b).
  definition result.net_movable_capital_income equals $4,000
  definition result.excess_related_party_income equals $0
  definition result.savings_capital_gain_or_loss equals -$800
  definition result.pending_movable_capital_income_loss_from_prior_years equals $2,800
  definition result.pending_savings_capital_loss_from_prior_years equals $500
  assertion result.savings_tax_base = $200
  assertion result.pending_movable_capital_income_loss_carried_forward = $0
  assertion result.pending_savings_capital_loss_carried_forward = $300
```

```catala
#[test]
declaration scope Test_SavingsTaxBase_Shared_Limit_Minus_One_Cent_2025:
  output result scope Tax_bases_integration_2025.SavingsTaxBase2025

scope Test_SavingsTaxBase_Shared_Limit_Minus_One_Cent_2025:
  # Frontera del límite conjunto en la dirección a)→b) (ADR 087): saldo del
  # período de la letra b) $1,000 (límite 25 % = $250) con $400 pendientes propios,
  # que se absorben dentro de su letra; pérdida del período de la letra a) de
  # $249.99, un céntimo por debajo del límite: se compensa íntegro.
  definition result.net_movable_capital_income equals -$249.99
  definition result.excess_related_party_income equals $0
  definition result.savings_capital_gain_or_loss equals $1,000
  definition result.pending_movable_capital_income_loss_from_prior_years equals $0
  definition result.pending_savings_capital_loss_from_prior_years equals $400
  assertion result.savings_tax_base = $350.01
  assertion result.pending_movable_capital_income_loss_carried_forward = $0
  assertion result.pending_savings_capital_loss_carried_forward = $0
```

```catala
#[test]
declaration scope Test_SavingsTaxBase_Shared_Limit_2025:
  output result scope Tax_bases_integration_2025.SavingsTaxBase2025

scope Test_SavingsTaxBase_Shared_Limit_2025:
  # Frontera del límite conjunto en la dirección a)→b) (ADR 087): pérdida del
  # período de la letra a) exactamente en el límite de $250 (25 % de $1,000): se
  # compensa íntegra y los $400 pendientes de la letra b) se absorben dentro de
  # su letra contra los $750 que quedan.
  definition result.net_movable_capital_income equals -$250
  definition result.excess_related_party_income equals $0
  definition result.savings_capital_gain_or_loss equals $1,000
  definition result.pending_movable_capital_income_loss_from_prior_years equals $0
  definition result.pending_savings_capital_loss_from_prior_years equals $400
  assertion result.savings_tax_base = $350
  assertion result.pending_movable_capital_income_loss_carried_forward = $0
  assertion result.pending_savings_capital_loss_carried_forward = $0
```

```catala
#[test]
declaration scope Test_SavingsTaxBase_Shared_Limit_Plus_One_Cent_2025:
  output result scope Tax_bases_integration_2025.SavingsTaxBase2025

scope Test_SavingsTaxBase_Shared_Limit_Plus_One_Cent_2025:
  # Frontera del límite conjunto en la dirección a)→b) (ADR 087): pérdida del
  # período de la letra a) de $250.01, un céntimo por encima del límite de $250:
  # se compensan $250 y el céntimo queda pendiente; el límite se calcula sobre
  # los $1,000 del período de la letra b), no sobre los $600 que quedan tras
  # absorber sus $400 pendientes.
  definition result.net_movable_capital_income equals -$250.01
  definition result.excess_related_party_income equals $0
  definition result.savings_capital_gain_or_loss equals $1,000
  definition result.pending_movable_capital_income_loss_from_prior_years equals $0
  definition result.pending_savings_capital_loss_from_prior_years equals $400
  assertion result.savings_tax_base = $350
  assertion result.pending_movable_capital_income_loss_carried_forward = $0.01
  assertion result.pending_savings_capital_loss_carried_forward = $0
```

```catala
#[test]
declaration scope Test_SavingsTaxBase_Shared_Limit_Symmetric_Minus_One_Cent_2025:
  output result scope Tax_bases_integration_2025.SavingsTaxBase2025

scope Test_SavingsTaxBase_Shared_Limit_Symmetric_Minus_One_Cent_2025:
  # Frontera del límite conjunto en la dirección b)→a) (ADR 087), simétrica de la
  # anterior: saldo del período de la letra a) $1,000 (límite 25 % = $250) con
  # $400 pendientes propios; pérdida del período de la letra b) de $249.99.
  definition result.net_movable_capital_income equals $1,000
  definition result.excess_related_party_income equals $0
  definition result.savings_capital_gain_or_loss equals -$249.99
  definition result.pending_movable_capital_income_loss_from_prior_years equals $400
  definition result.pending_savings_capital_loss_from_prior_years equals $0
  assertion result.savings_tax_base = $350.01
  assertion result.pending_movable_capital_income_loss_carried_forward = $0
  assertion result.pending_savings_capital_loss_carried_forward = $0
```

```catala
#[test]
declaration scope Test_SavingsTaxBase_Shared_Limit_Symmetric_2025:
  output result scope Tax_bases_integration_2025.SavingsTaxBase2025

scope Test_SavingsTaxBase_Shared_Limit_Symmetric_2025:
  # Frontera del límite conjunto en la dirección b)→a) (ADR 087): pérdida del
  # período de la letra b) exactamente en el límite de $250 (25 % de $1,000).
  definition result.net_movable_capital_income equals $1,000
  definition result.excess_related_party_income equals $0
  definition result.savings_capital_gain_or_loss equals -$250
  definition result.pending_movable_capital_income_loss_from_prior_years equals $400
  definition result.pending_savings_capital_loss_from_prior_years equals $0
  assertion result.savings_tax_base = $350
  assertion result.pending_movable_capital_income_loss_carried_forward = $0
  assertion result.pending_savings_capital_loss_carried_forward = $0
```

```catala
#[test]
declaration scope Test_SavingsTaxBase_Shared_Limit_Symmetric_Plus_One_Cent_2025:
  output result scope Tax_bases_integration_2025.SavingsTaxBase2025

scope Test_SavingsTaxBase_Shared_Limit_Symmetric_Plus_One_Cent_2025:
  # Frontera del límite conjunto en la dirección b)→a) (ADR 087): pérdida del
  # período de la letra b) de $250.01, un céntimo por encima del límite de $250:
  # se compensan $250 y el céntimo queda pendiente de la letra b).
  definition result.net_movable_capital_income equals $1,000
  definition result.excess_related_party_income equals $0
  definition result.savings_capital_gain_or_loss equals -$250.01
  definition result.pending_movable_capital_income_loss_from_prior_years equals $400
  definition result.pending_savings_capital_loss_from_prior_years equals $0
  assertion result.savings_tax_base = $350
  assertion result.pending_movable_capital_income_loss_carried_forward = $0
  assertion result.pending_savings_capital_loss_carried_forward = $0.01
```

```catala
#[test]
declaration scope Test_SavingsTaxBase_Without_Pending_Losses_Unchanged_2025:
  output result scope Tax_bases_integration_2025.SavingsTaxBase2025

scope Test_SavingsTaxBase_Without_Pending_Losses_Unchanged_2025:
  # Sin pérdidas pendientes el resultado no cambia con la corrección del ADR 087:
  # −$300 de capital mobiliario del período contra $1,000 de ganancias del
  # período; límite 25 % s/$1,000 = $250, se compensan $250 y quedan $50
  # pendientes (mismo valor que con el orden anterior).
  definition result.net_movable_capital_income equals -$300
  definition result.excess_related_party_income equals $0
  definition result.savings_capital_gain_or_loss equals $1,000
  definition result.pending_movable_capital_income_loss_from_prior_years equals $0
  definition result.pending_savings_capital_loss_from_prior_years equals $0
  assertion result.savings_tax_base = $750
  assertion result.pending_movable_capital_income_loss_carried_forward = $50
  assertion result.pending_savings_capital_loss_carried_forward = $0
```

```catala
#[test]
declaration scope Test_SavingsTaxBase_Only_Pending_Losses_2025:
  output result scope Tax_bases_integration_2025.SavingsTaxBase2025

scope Test_SavingsTaxBase_Only_Pending_Losses_2025:
  # Solo pendientes, sin saldos del período en la letra a) (ADR 087): $300
  # pendientes de capital mobiliario y $400 pendientes de pérdidas patrimoniales
  # contra $1,000 del período de la letra b). Los $400 se absorben dentro de su
  # letra (quedan $600) y de los $300 cruzan $250, el límite conjunto 25 %
  # s/$1,000; base $350 y $50 pendientes.
  definition result.net_movable_capital_income equals $0
  definition result.excess_related_party_income equals $0
  definition result.savings_capital_gain_or_loss equals $1,000
  definition result.pending_movable_capital_income_loss_from_prior_years equals $300
  definition result.pending_savings_capital_loss_from_prior_years equals $400
  assertion result.savings_tax_base = $350
  assertion result.pending_movable_capital_income_loss_carried_forward = $50
  assertion result.pending_savings_capital_loss_carried_forward = $0
```

```catala
#[test]
declaration scope Test_SavingsTaxBase_Both_Balances_Negative_With_Pendings_2025:
  output result scope Tax_bases_integration_2025.SavingsTaxBase2025

scope Test_SavingsTaxBase_Both_Balances_Negative_With_Pendings_2025:
  # Ambos saldos del período negativos, con pendientes (ADR 087): no hay saldo
  # positivo con el que compensar, la base es cero y se arrastran el saldo del
  # período más lo pendiente de cada letra: $100 + $50 y $200 + $60.
  definition result.net_movable_capital_income equals -$100
  definition result.excess_related_party_income equals $0
  definition result.savings_capital_gain_or_loss equals -$200
  definition result.pending_movable_capital_income_loss_from_prior_years equals $50
  definition result.pending_savings_capital_loss_from_prior_years equals $60
  assertion result.savings_tax_base = $0
  assertion result.pending_movable_capital_income_loss_carried_forward = $150
  assertion result.pending_savings_capital_loss_carried_forward = $260
```
