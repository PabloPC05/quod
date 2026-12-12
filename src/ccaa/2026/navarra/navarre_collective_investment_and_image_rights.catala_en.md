> Module Navarre_collective_investment_and_image_rights

# W2-NA-23 — Instituciones de inversión colectiva y derechos de imagen (arts. 52 y 52 bis)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/navarra.json`, ticket `W2-NA-23`; artículos: CCAA_NAVARRA 52, CCAA_NAVARRA 52 bis). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `bb4f4069f3c90ab52351efb0d14be6c207818f95983dfea68d19ca199d696eb8`) al implementar el bloque `catala`.

```catala-metadata
declaration scope NavarreCollectiveInvestmentTaxation:
  # Art. 52.1: transmisión o reembolso de participaciones, con diferimiento por reinversión.
  input redemption_or_transfer_amount content money
  input acquisition_value content money
  input reinvestment_in_eligible_institution content boolean
  # Art. 52.1.a).2.º: número de socios superior a 500 y participación no superior al 5 por 100
  # en los doce meses anteriores.
  input number_of_shareholders content integer
  input prior_ownership_percentage content decimal
  # Art. 52.4: imputación de la diferencia con el valor liquidativo al cierre.
  input net_asset_value_at_year_end content money
  input entity_resident_in_tax_haven content boolean
  internal imputed_difference content decimal
  output collective_investment_gain content money
  output imputed_income_in_general_base content money

declaration scope NavarreImageRightsImputation:
  # Art. 52 bis.1 y 2: contraprestación por la cesión de derechos de imagen, salvo que los
  # rendimientos del trabajo no sean inferiores al 85 por 100 de la suma.
  input employment_income content money
  input image_rights_consideration content money
  input amount_obtained_by_taxpayer_for_first_assignment content money
  input withholding_on_imputation content money
  internal imputation_ratio content decimal
  output image_rights_imputed_income content money
  output image_rights_deduction_limit content money
```
