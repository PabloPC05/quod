> Module CastileLaMancha_housing_deductions
> Using Fiscal_types

# W2-CM-09 — Deducciones por intereses de la primera vivienda, adquisición o rehabilitación en zonas rurales y ahorro-inversión para la primera vivienda (arts. 12, 12 ter y 12 octies)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/castilla_la_mancha.json`, ticket `W2-CM-09`; artículos: Castilla-La Mancha 12, Castilla-La Mancha 12 ter, Castilla-La Mancha 12 octies). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `c30e13fcfc9cd259512ae677697432965ea18a5fd81af1ec2c526be73e679b81`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CastileLaManchaFirstHomeInterestDeduction:
  # Art. 12: «las cantidades satisfechas durante el período impositivo en concepto de intereses
  # por la financiación ajena concertada para la adquisición de la primera vivienda habitual»
  # (el Manual de Renta 2025 concreta la cuantía en el 100 por 100 de esas cantidades).
  input mortgage_interest_amounts_paid content money
  # Art. 12, párrafo primero: «contribuyentes menores de 40 años» a la fecha de devengo, con la
  # edad calculada por el llamador con `Fiscal_types.CompletedAge` (art. 61.3.ª LIRPF).
  input taxpayer_age content integer
  # Art. 12: «siempre que el préstamo o crédito sea a interés variable».
  input variable_interest_loan content boolean
  # Art. 12.a) y b): límites de 150 y 100 euros según la suma de la base imponible general y la
  # del ahorro (12.500 y 27.000 euros en individual; 25.000 y 36.000 en conjunta).
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal combined_tax_base content money
  internal income_limit_met content boolean
  internal age_requirement_met content boolean
  internal maximum_deduction content money
  output first_home_interest_deduction content money

declaration scope CastileLaManchaRuralHomeAcquisitionDeduction:
  # Art. 12 ter.1: el 15 por 100 de las cantidades satisfechas por la adquisición o
  # rehabilitación de la vivienda habitual en un municipio de las zonas del art. 12 de la
  # Ley 2/2021 con población inferior a 5.000 habitantes.
  input housing_investment_amounts_paid content money
  input municipality_population content integer
  input municipality_in_article_12_zone content boolean
  # Art. 12 ter.2: la base máxima total es de 180.000 euros, «referida a la vivienda», y se
  # distribuye entre los adquirentes en proporción a su porcentaje de titularidad; la base
  # máxima anual es de 12.000 euros.
  input ownership_share content decimal
  # Art. 12 ter.3: minoración por las cantidades invertidas en viviendas anteriores que ya
  # hubieran sido objeto de deducción y por la ganancia exenta por reinversión.
  input previous_deducted_investment_amounts content money
  # Art. 12 ter.2: minoración por las subvenciones de la Junta para la adquisición o
  # rehabilitación de la vivienda.
  input regional_subsidies_received content money
  # Art. 12 ter.5: el patrimonio comprobado al final del período debe exceder del inicial al
  # menos en la cuantía de las inversiones realizadas.
  input patrimony_increase_met content boolean
  internal maximum_total_base content money
  internal maximum_annual_base content money
  internal deduction_base content money
  internal deduction_coefficient content decimal
  output rural_home_acquisition_deduction content money

declaration scope CastileLaManchaHomeSavingsAccountDeduction:
  # Art. 12 octies.1: el 15 por 100 de las cantidades depositadas en cuentas de entidades de
  # crédito destinadas, antes de 6 años desde la apertura, a la adquisición o construcción de la
  # primera vivienda habitual en Castilla-La Mancha, por contribuyentes menores de 36 años.
  input account_deposits_amounts content money
  input taxpayer_age content integer
  # Art. 12 octies.3.c): el saldo de la cuenta a la fecha de devengo debe superar al del devengo
  # anterior al menos en el importe que dio derecho a la deducción.
  input account_balance_increase_met content boolean
  # Art. 12 octies.5: la base imponible (general más ahorro) no puede superar 27.000 euros en
  # tributación individual ni 36.000 en conjunta.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 12 octies.3.b): en tributación conjunta el importe se prorratea en función de la
  # aportación de cada contribuyente; el scope recibe la aportación propia ya separada.
  internal combined_tax_base content money
  internal income_limit_met content boolean
  internal age_requirement_met content boolean
  internal maximum_deduction content money
  internal deduction_coefficient content decimal
  output home_savings_deduction content money
```
